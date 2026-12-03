"use strict";

const form = document.querySelector("#request-form");
const submitButton = document.querySelector("#submit");
const newButton = document.querySelector("#new-request");
const result = document.querySelector("#result");
const connectionText = document.querySelector("#connection-text");
const indicator = document.querySelector("#indicator");
const storageKey = "totalagility-request-draft";
let connected = false;
let busy = false;
let locked = false;
let draft;

function showResult(message, failed = false) {
  result.textContent = message;
  result.classList.toggle("error", failed);
  result.hidden = false;
}

function setFormState() {
  for (const control of form.elements) {
    control.disabled = busy || locked || (control === submitButton && !connected);
  }
}

function saveDraft() {
  // Only retry metadata is retained; never store the user's form values.
  sessionStorage.setItem(storageKey, JSON.stringify(draft));
}

function newDraft() {
  draft = { id: crypto.randomUUID(), phase: "draft" };
  saveDraft();
}

async function checkConnection() {
  connected = false;
  setFormState();
  connectionText.textContent = "Checking connection...";
  indicator.className = "indicator";
  try {
    const response = await fetch("/api/health", { cache: "no-store" });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Connection check failed.");
    connected = true;
    connectionText.textContent = "Connected to TotalAgility";
    indicator.classList.add("ready");
    document.querySelector("#workflow").textContent =
      `Workflow: ${data.processName} / version ${data.version} / storage: job note`;
  } catch (error) {
    connectionText.textContent = `Not ready: ${error.message}`;
    indicator.classList.add("failed");
  }
  setFormState();
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (busy || locked || !connected || !form.reportValidity()) return;
  const fields = Object.fromEntries(new FormData(form));
  for (const key of Object.keys(fields)) fields[key] = fields[key].trim();
  if (Object.values(fields).some((value) => !value)) {
    showResult("Complete every field; whitespace alone is not a valid value.", true);
    return;
  }
  draft.phase = "pending";
  try {
    saveDraft();
  } catch {
    showResult("Browser session storage is unavailable. Nothing was submitted.", true);
    return;
  }
  busy = true;
  setFormState();
  submitButton.textContent = "Submitting...";
  showResult("Creating your job and verifying its note. Please do not refresh this page.");
  try {
    const response = await fetch("/api/requests", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Idempotency-Key": draft.id,
        "X-Requested-With": "TotalAgilityRequestForm",
      },
      body: JSON.stringify(fields),
    });
    const data = await response.json();
    if (!response.ok) {
      locked = Boolean(data.outcomeUnknown || data.jobId);
      draft.phase = locked ? "review" : "draft";
      saveDraft();
      showResult(data.error + (data.jobId ? `\nJob ID: ${data.jobId}` : ""), true);
      return;
    }
    locked = true;
    draft.phase = "complete";
    draft.jobId = data.jobId;
    saveDraft();
    showResult(`Request submitted. Your input was saved and verified as a job note.\nJob ID: ${data.jobId}`);
    newButton.hidden = false;
  } catch (error) {
    locked = true;
    draft.phase = "review";
    showResult(
      "The submission outcome is uncertain. Do not submit again; inspect TotalAgility first. " +
      `Connection or browser error: ${error.message}` +
      (draft.jobId ? `\nJob ID: ${draft.jobId}` : ""), true,
    );
  } finally {
    busy = false;
    submitButton.textContent = "Submit request";
    setFormState();
  }
});

newButton.addEventListener("click", () => {
  try {
    newDraft();
  } catch {
    showResult("Cannot start another request because browser session storage is unavailable.", true);
    return;
  }
  form.reset();
  locked = false;
  result.hidden = true;
  newButton.hidden = true;
  document.querySelector("#character-count").textContent = "0 / 2000";
  setFormState();
  document.querySelector("#name").focus();
});

document.querySelector("#check-connection").addEventListener("click", checkConnection);
document.querySelector("#details").addEventListener("input", (event) => {
  document.querySelector("#character-count").textContent = `${event.target.value.length} / 2000`;
});

try {
  const previous = sessionStorage.getItem(storageKey);
  if (previous) {
    draft = JSON.parse(previous);
    if (!draft || typeof draft.id !== "string" || !["draft", "pending", "review", "complete"].includes(draft.phase)) {
      throw new Error("Invalid saved request state.");
    }
  } else {
    newDraft();
  }
  if (draft.phase === "complete") {
    locked = true;
    showResult(`Your previous request was submitted.\nJob ID: ${draft.jobId}`);
    newButton.hidden = false;
  } else if (draft.phase !== "draft") {
    locked = true;
    showResult("A previous submission is pending or needs review. Inspect TotalAgility before submitting again.", true);
  }
  checkConnection();
} catch (error) {
  locked = true;
  setFormState();
  showResult(`Cannot initialize safe submission tracking: ${error.message}`, true);
}
