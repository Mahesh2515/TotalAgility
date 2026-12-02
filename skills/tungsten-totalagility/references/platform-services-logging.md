# Platform services: Logging

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Appendix G: Logging - overview, Web/Application Server and tracing out calls
- Appendix G: Logging diagnostic information for the TotalAgility Transformation Server
- Appendix G: Configure error logging for the Data Layer and Capture Client
- Appendix G: Logging diagnostic information for the TotalAgility Reporting Server (and client-side reporting)
- Appendix G: Web Capture, network, License Server, KFXConverter and Message Connector logging
- Appendix G: Document Converter logging information

## Appendix G: Logging - overview, Web/Application Server and tracing out calls
Logging records critical errors (for example database failures). All errors go to the Windows Event log, including service errors and errors during SDK web service calls. TotalAgility uses the Unity logging framework; settings are present but commented out in config files. Unity logging can be enabled for: Web Server; Core Worker, Export Service, Streaming Service; Transformation Server; Reporting Server. Default output is the event log; a log file is also possible.
- Web and Application Server: enable in `Web.config`, `Agility.Server.Core.WorkerService.exe.config`, `Agility.Server.StreamingService.exe.config`, `Agility.Server.Core.ExportService.exe.config` via Enterprise Library `loggingConfiguration` (Event Log Listener, source "Total Agility", Text Formatter) and the exception policy "Agility Exception Policy" (logs all exceptions, eventId 100, severity Error, then rethrows).
- Tracing out calls: to write `Logger.Log()` / `Logger.LogMessage()` output to a text file add a `<trace autoflush="true">` listener of type `System.Diagnostics.TextWriterTraceListener` (example `c:\temp\Trace.txt`) to the relevant config (`Web.config` for web server calls). To trace every call through Unity dependency injection also add the `Agility.Server.Common.Logging.LogMethodRegistration` container extension.
**Gotchas:** the Export Service and Streaming Service are named only here, as loggable services; the guide does not describe what they do.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix G: Logging diagnostic information for the TotalAgility Transformation Server
Config file `Transformation.ServiceHost.exe.config`; log file goes to the temp folder by default.
- Move the log: stop the service, change `initializeData` of the `CPUServerLogTxt` listener (type `Kofax.CEBPM.CPUServer.Common.Diagnostics.DateTimeTaggedTraceListener`) to for example C:\logs\TS_Log\TransformationServerLog.log, restart and check.
- `TraceLevelSwitch` values: Off, Error, Warning, Information, Verbose, All; applied to trace sources `Kofax.CEBPM.CPUServer.ServiceHost`, `Kofax.CEBPM.CPUServer.Core`, `Kofax.CEBPM.CPUServer.Common` (and `Kofax.CEBPM.DataLayer` to an XML file `Kofax.CEBPM.DataLayer.log`). Listener filters set what each output receives (for example `EventLogListener` to the Application event log with filter Error, text file with All).
- Different switches per source are allowed (for example everything from Core, only errors from Common).
- `DateTimeTaggedTraceListener` `initializeData` = `<file name>;<format>`; default timestamp format `MM/dd/yyyy hh:mm:ss.fff tt`.
**Gotchas:** to diagnose a failing extraction/classification/PDF activity on-premise, raise TS trace level and read this log plus the event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix G: Configure error logging for the Data Layer and Capture Client
- Data Layer uses standard .NET logging in `Web.config`, `Agility.Server.Core.WorkerService.exe.config` and `Transformation.ServiceHost.exe.config`. Trace sources: `Kofax.CEBPM.DataLayer` (main), `Kofax.CEBPM.DataLayer.Nhibernate` (very verbose, use with care; the guide's example config spells the same source `Kofax.CEBPM.DataLayer.NHibernate`), `Kofax.CEBPM.DataLayer.Imaging` (image processing), `Kofax.CEBPM.DataLayer.PdfLibrary` (PDF operations). Example uses `switchValue="Warning"` and an `XmlWriterTraceListener` to `Kofax.CEBPM.DataLayer.log`.
- Capture Client uses .NET logging in `Web.config`: switch `DocumentServicesTraceLevelSwitch`, source `Kofax.CEBPM.ThinClient.DocumentServices`, event log listener (errors only by default) plus a text file (example `c:\temp\tc.log`). Attributes: `traceOutputOptions` (extra data such as DateTime, ThreadId), `type`, `initializeData` (path), filter `initializeData` (Off, Critical, Error, Warning, Information, Verbose, All).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix G: Logging diagnostic information for the TotalAgility Reporting Server (and client-side reporting)
Config in the System.Diagnostics section of `Kofax.CEBPM.Reporting.TAService.exe.config` and `Kofax.CEBPM.Reporting.AzureETL.exe.config`. Trace source name "Reporting"; default `TraceLevelSwitch` Warning. Listener `Kofax.Reporting.Common.Logging.TenantBasedTraceListener` splits logs by tenant (`{0}` placeholder in the file name, for example `ETLApp_{0}.log`) and does circular logging. Default folder `C:\ProgramData\Kofax\TotalAgility\Reporting\Log` (`WorkerRole.log` for the TA service).
- `TraceLevelSwitch`: Off, Critical, Error, Warning, Information, Verbose, All.
- `maxFilesAmount` default 10 (values below 2 fall back to 10); `maxFileSizeKB` 5120 in the examples. Files get an index suffix.
- Client-side reporting (components sending data to Reporting): add a "Reporting" source and `ReportingLogTxt` text listener (example `Kofax.Reporting.Integration.log`) to `Web.config`, `Agility.Server.Core.WorkerService.exe.config` and `Transformation.ServiceHost.exe.config`; use a distinct file name per config on the same machine (for example `Kofax.Reporting.Integration_web.log`).
**Gotchas:** the existence of an AzureETL config suggests a separate Reporting ETL for Azure, but the guide does not explain it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix G: Web Capture, network, License Server, KFXConverter and Message Connector logging
- Web Capture: in the browser console set `Atalasoft.TraceEnabled = true` for JavaScript logs. Service logs via `Kofax.WebCapture.Host.exe.log.config` and `Kofax.WebCapture.ScanWorker.exe.log.config`; log everything with `DisableLogging=false` and `Filter="%Severity% >= trace"`. Levels: trace, debug, info, warning, error, fatal.
- Network: Fiddler, Wireshark and browser developer tools to trace HTTP requests.
- License Server: add to win.ini in C:\Windows a [KDB] section with `File=On` and `filename=C:\licensedebug.log`.
- KFXConverter: `KFXConverter.log` in C:\ProgramData\Tungsten\KFXConverter, 5 MB then overwritten, `-logFile` to redirect. Standard PDF to PDF/A engine writes `StandardPDFAEngine_<GUID>.log`, deleted when conversion succeeds (so a remaining file marks a failed conversion).
- Message Connector: connection and failed-connection info in `C:\ProgramData\Tungsten\Import Connector\MC\Log`. Install logs: C:\ProgramData\temp\MC\<instance_number> (setup.exe) or C:\ProgramData\temp (.msi). Manage via Message Connector Configuration > **Advanced** > **Trace settings** (defaults Trace level 10, Message trace size 1).
**Gotchas:** the License Server is mentioned only for logging; licence types and consumption are not described in this guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix G: Document Converter logging information
Log `TungstenDocumentConverter_<randomnumericstring>.log` in `C:\ProgramData\Tungsten\DocumentConverter\Trace`: every task Document Converter performs plus conversion errors. Manage at Start > Tungsten > Document Converter Configuration > **Advanced** > **Trace settings**: default Trace level 10 / Message trace size 1; troubleshooting Trace level 40 / Message trace size 100000 (for reproducing errors in a controlled environment). **Save**, **Exit**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
