# Variables and expressions: Rule editor

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Rule editor
- Rule editor functions: Math, Text, Date
- Rule editor functions: Formatting
- Predicates (overview) and Number predicates
- Text predicates
- Date predicates
- Financial predicates
- Boolean, Object and Validation predicates
- Error codes in rules

## Rule editor
Text editor for rules, conditions, scripts or code, used in decisions, preconditions, branching rules, the Expression node, Script activity, Calculation rule action and more.
- Toolbar (only where functions/predicates are supported): arithmetic (+, -, *, /), comparison (<, >, =, >=, <=, <>, !=), logical (**AND**, **OR**, `&&`), Boolean (**TRUE**, **FALSE**).
- Right-click inserts: **Process variables**, **Server variables**, **Functions**, **Predicates**, **Error codes**. Availability depends on context: Calculation rule and Display rule actions offer form controls plus process/server variables but no predicates; Expression and Condition activities offer all of them.
- **Validate** checks syntax. Example condition: `Credit Approved?=true` in a Decision node.
- Function and predicate pickers: **Filter** box, **Show alphabetically** or **Show grouped**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_ruleditor.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionsinruleditor.html

## Rule editor functions: Math, Text, Date
Function groups: Date, Math, Text, Formatting Functions.
| Math | Returns | Notes |
|---|---|---|
| `Integer(number)` | Number | Truncates decimals |
| `RandomBetween(number, number)` | Number | |
| `RoundDown(number)` | Number | Description: rounds down to the nearest integer. The page's own example (13.5 gives 14) contradicts this; see Gaps and oddities |
| `RoundUp(number)` | Number | |
| `Pow(number, number)` | Number | |
| `Round(number, number)` | Number | Examples: (13.25,1) gives 13.2, (13.256,1) gives 13.3, (13.225,2) gives 13.22, (13.335,2) gives 13.34 |
| `Abs(number)` | Number | |

| Text | Returns | Notes |
|---|---|---|
| `Contains(string, string)` | Bool | Docs example puts the search word first: Contains("profit", "<text>") |
| `Find(string, string)` | Number | 0-based position; -1 if not found |
| `Left(string, length)`, `Right(string, length)` | String | |
| `LeftTrim(string)`, `RightTrim(string)`, `Trim(string)` | String | |
| `Length(string)` | Number | |
| `LowerCase(string)`, `UpperCase(string)` | String | |
| `Mid(string, start)`, `Mid(string, start, length)` | String | |
| `PadLeft(string, length, character)`, `PadRight(string, length, character)` | String | |
| `Replace(string, find, replacewith)` | String | |
| `ToString(value)` | String | Nestable, e.g. `Left(ToString(Now()),8)` |
| `UrlEncode(string)` | String | |

| Date | Returns |
|---|---|
| `AddDays(Date, interval)`, `AddHours(Date, interval)`, `AddMinutes(Date, interval)`, `AddSeconds(Date, interval)`, `AddMonths(Date, interval)`, `AddYears(Date, interval)` | Date |
| `SubtractDays(Date, interval)`, `SubtractHours(Date, interval)`, `SubtractMinutes(Date, interval)`, `SubtractSeconds(Date, interval)`, `SubtractMonths(Date, interval)`, `SubtractYears(Date, interval)` | Date |
| `ToISODateString(date)`, `WeekdayName(date)`, `MonthName(date)` | String |
| `Day(date)`, `Hour(date)`, `Minute(date)`, `Month(date)`, `Second(date)`, `Year(date)`, `Weekday(date)` | Number |
| `Now()`, `Yesterday()`, `Tomorrow()`, `FromDateString (string)` | Date |
| `DaysDifference(date,date)`, `MinutesDifference(date, date)` | Number |
| `IsLeapYear(date)` | Bool |
**Gotchas:** Huge interval values can throw "Out of range" even when valid Double/Long; the interval is converted at runtime to the function's input type and may lose data when narrowed. The page refers to an "Input type for the interval" column that the table does not contain.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionsmath.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionstext.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionsdate.html

## Rule editor functions: Formatting
| Group | Functions (input example -> output) |
|---|---|
| Case | `ToTitleCase(text)`, `ToCamelCase(text)` ("hello world" -> "helloWorld"), `ToPascalCase(text)`, `Capitalize(text)` (first letter only) |
| Whitespace | `RemoveWhitespace(text)`, `NormalizeWhitespace(text)` |
| Padding | `Center(text, length, char)` |
| Truncation | `Truncate(text, length)` |
| Replace/remove | `ReplaceSubString(value, oldSubstring, newSubstring)`, `RemoveChars(chars, value)` (chars first), `ReplaceFirst(text, oldValue, newValue)`, `ReplaceLast(text, oldValue, newValue)`, `Remove(text, substring)` (all occurrences), `RemoveSpecialCharacters(text)`, `RemoveDigits(text)`, `RemoveLetters(text)`, `Replace(text, oldValue, newValue)` |
| Encoding | `UrlDecode(text)`, `HtmlEncode(text)`, `HtmlDecode(text)`, `Base64Encode(text)`, `Base64Decode(text)`, `EscapeQuotes(text)`, `UnescapeQuotes(text)` |
| Masking | `MaskEmail(text)` ("u***@example.com"), `MaskPhone(text)` (keeps last 4), `MaskCreditCard(text)`, `MaskSSN(text)` (keeps last 4), `Redact(text, pattern)` (pattern, e.g. `\d+`; the pattern syntax is Not stated in the docs) |
| Number/currency | `FormatCurrency(amount, code)` (1234.56, "USD" -> "$1,234.56"), `FormatNumber(value, decimals)`, `FormatPercentage(value)` (0.85 -> "85%"), `FormatPhoneNumber(value, format)` (format "US"), `FormatSSN(value)` |
| Date/time | `FormatDate(date, format)` ("MM/DD/YYYY"), `FormatDateTime(datetime, format)` ("YYYY-MM-DD HH:mm"), `FormatTime(time, format)` ("HH:mm:ss"), `ToRelativeTime(date)` ("2 days ago") |
| Validation formatting | `NormalizeEmail(text)` (lowercases), `NormalizePhoneNumber(text)` (digits only), `StripHtml(text)`, `SanitizeFilename(text)` |
| Type conversion | `ToInt(value)` (true -> 1, 123.45 -> 123), `ToDouble(value)` ("45%" -> 0.45), `ToFloat(value)`, `ToBoolean(value)` ("yes" -> true), `ToChar(value)` (65 -> 'A'), `ToDecimal(value)`, `ToLong(value)`, `ToShort(value)`, `ToByte(value)` |
**Gotchas:** The FormatDate/FormatDateTime examples use "MM/DD/YYYY" and "YYYY-MM-DD HH:mm", while the `IsValidDateFormat(value, format)` predicate example uses "MM/dd/yyyy"; the full list of format tokens is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionsformatting.html

## Predicates (overview) and Number predicates
Predicates are Boolean checks used in decisions, validation and routing. All return true/false, never change input, and auto-convert types: text is parsed first and a failed parse returns false (Number page: "unless explicitly noted"; `IsNotNumber` and `IsNaN` are defined to return true for unparsable input). Groups: Number, Text, Date, Financial, Boolean, Object, Validation. Not offered in Calculation rule / Display rule actions (see Rule editor).
Number predicates accept culture formats in strings: thousand separators (comma, period or space), decimal period or comma, currency symbols, percent sign, accounting negatives like (123.45).
| Predicate | True when | Notable examples |
|---|---|---|
| `IsNumber(value)` / `IsNotNumber(value)` | Parses to a finite number / does not | "€1.234,56" true; null is NotNumber |
| `IsNaN(value)` | NaN or unparsable | null is false |
| `IsFinite(value)` / `IsInfinite(value)` | | "-Infinity" is infinite |
| `IsInteger(value)` | Whole number | "€999" true, "50%" true |
| `IsDecimal(value)`, `IsFloat(value)`, `IsDouble(value)` | | "1.5e10" is float |
| `IsShort(value)` | -32,768 to 32,767 | |
| `IsLong(value)` | 64-bit signed | 123.45 false |
| `IsByte(value)` | 0 to 255 | |
| `IsWholeNumber(value)` | Non-negative integer | "(100)" false |
| `IsCurrency(value)` | Numeric with 0-4 decimals | "$99.99999" false, "$" false |
| `IsPercentage(value)` | Numeric, % optional | "-10" true |
| `IsPositive(value)`, `IsGreaterThanZero(value)` | > 0 | Infinity true |
| `IsNegative(value)` | < 0 | "($1,234.56)" true |
| `IsZero(value)` | = 0 | "0%" true, null false |
| `IsOdd(value)`, `IsEven(value)` | Odd/even integer | "$1,001" odd |
| `IsPrime(value)` | Prime > 1 | |
| `IsDivisibleBy(number, divisor)` | Remainder zero | (10.5, 2.5) true |
| `IsGreaterThan(number, threshold)`, `IsLessThan(number, threshold)`, `IsGreaterThanOrEqual(number, threshold)`, `IsLessThanOrEqual(number, threshold)` | Comparison | |
| `IsBetween(number, min, max)` | In range, inclusive by default | |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicatenumber.html

## Text predicates
String-only unless stated: non-strings (null, objects, arrays, dates) return false. Case-sensitive by default; Unicode supported.
| Predicate | True when / notes |
|---|---|
| `IsText(value)` | Is a string (" " true, 123 false) |
| `IsEmpty(value)` / `IsNotEmpty(value)` | Description: empty string (zero length) / not empty; " " is not empty. The example "null is true" for `IsEmpty` contradicts the non-string rule above (see Gaps and oddities) |
| `IsNull(value)`, `IsNotNull(value)` | `DBNull.Value` counts as null |
| `IsNullOrEmpty(value)` | " " is false |
| `IsNullOrWhiteSpace(value)` | Null, empty or whitespace only |
| `IsAlpha(value)`, `IsAlphanumeric(value)`, `IsNumericString(value)` | Character classes; "test_123" not alphanumeric; "123.45" and "-123" not numeric strings |
| `IsUpperCase(value)`, `IsLowerCase(value)`, `IsMixedCase(value)` | Letters only are checked ("ABC-123" upper) |
| `IsTrimmed(value)` | No leading/trailing whitespace |
| `ContainsLetters(value)`, `ContainsDigits(value)`, `ContainsWhitespace(value)`, `HasSpecialCharacters(value)` | Special = non-alphanumeric, non-whitespace |
| `IsMinimumLength(value, length)`, `IsMaximumLength(value, length)`, `IsExactLength(value, length)`, `IsLengthBetween(value, min, max)` | Length checks (minimum is >=, maximum is <=) |
| `MatchesPattern(value, pattern)`, `DoesNotMatchPattern(value, pattern)` | Regular expression, e.g. "^[a-z]+[0-9]+$" |
| `IsPalindrome(value)` | "race car" is false |
| `HasConsecutiveCharacters(value, count)` | Run of identical characters of given length |
| `Contains(substring, value)` | Signature lists substring first, but examples pass text first: Contains("hello world", "world") |
| `ContainsLetter(value, letter)`, `ContainsSpecialCharacter(value, character)` | |
| `StartsWith(value, substring)`, `StartsWithLetter(value, letter)`, `StartsWithNumber(value, number)` | |
| `EndsWith(value, substring)`, `EndsWithLetter(value, letter)`, `EndsWithNumber(value, number)` | EndsWith is case-sensitive |
| `IsEmail(value)`, `IsPhoneNumber(value)`, `IsUSPhoneNumber(value)` | US phone = 10 digits, "+1-" prefix allowed |
| `IsURL(value)` | Needs a scheme ("example.com" false; ftp allowed) |
| `IsIPAddress(value)`, `IsIPv4(value)`, `IsIPv6(value)` | |
| `IsUSZipCode(value)`, `IsUKPostcode(value)`, `IsSSN(value)` | ZIP 5 digits or ZIP+4; SSN XXX-XX-XXXX |
| `IsGUID(value)`, `IsHexColor(value)` (#RGB or #RRGGBB), `IsJSON(value)` (double quotes required), `ISBase64(value)` | Note upper-case `ISBase64` spelling |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicatetext.html

## Date predicates
Culture-aware (tenant or user locale), fall back to Invariant Culture (English); never throw, invalid input returns false; accept strings, timestamps, date objects. Comparisons are inclusive and use local system date/time unless stated. `IsMonthOfYear` and `IsDayOfWeek` accept month/day names in any supported culture (e.g. "janvier", "Montag").
| Predicate | Notes |
|---|---|
| `IsDate(value)`, `IsDateTime(value)` | "2024-03-15" is a date but not a date-time |
| `IsTime(value)`, `IsTime12Hour(value)`, `IsTime24Hour(value)` | |
| `IsTimestamp(value)` | Unix seconds or milliseconds |
| `IsISODate(value)`, `IsUSDate(value)` (MM/DD/YYYY), `IsUKDate(value)` (DD/MM/YYYY), `IsEuropeanDate(value)` (DD.MM.YYYY) | |
| `IsValidDateFormat(value, format)` | Format string, e.g. "MM/dd/yyyy" |
| `IsToday(value)`, `IsYesterday(value)`, `IsTomorrow(value)`, `IsThisWeek(value)`, `IsThisMonth(value)`, `IsThisYear(value)` | |
| `IsInPast(value)`, `IsInFuture(value)`, `IsOnOrAfterToday(value)`, `IsOnOrAfterTomorrow(value)` | |
| `IsAfter(date, referenceDate)`, `IsBefore(date, referenceDate)`, `IsOnOrAfter(date, referenceDate)`, `IsOnOrBefore(date, referenceDate)` | |
| `IsBetween(date, startDate, endDate)` | Inclusive |
| `IsWithinLastDays(date, days)`, `IsWithinNextDays(date, days)`, `IsOlderThanDays(date, days)`, `IsNewerThanDays(date, days)` | |
| `IsWeekday(value)`, `IsWeekend(value)`, `IsBusinessDay(value)` (weekday, not holiday), `IsHoliday(value)` (configured holiday) | Where holidays are configured: Not stated in the docs |
| `IsDayOfWeek(value, day)`, `IsStartOfMonth(value)`, `IsEndOfMonth(value)`, `IsMonthOfYear(value, month)`, `IsQuarter(value, quarter)`, `IsLeapYear(value)` | |
| `IsAgeGreaterThan(birthDate, years)`, `IsAgeLessThan(birthDate, years)`, `IsAgeBetween(birthDate, minYears, maxYears)` | Between is inclusive |
| `IsNull(value)`, `IsNotNull(value)` | null or undefined |
**Gotchas:** Several examples on this page are wrong (see Gaps and oddities); trust the descriptions, not the examples.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicatedate.html

## Financial predicates
Format and checksum checks only; no registry or bank lookup. Amount checks are culture-aware and reject NaN/Infinity.
| Predicate | Rule |
|---|---|
| `IsValidIBAN(value)` | 2-letter country + 2 check digits + up to 30 alphanumerics |
| `IsValidSWIFT(value)`, `IsValidBIC(value)` | 4-letter bank + 2-letter country + 2-char location + optional 3-char branch |
| `IsValidVAT(value)` | 2-letter country + 2-13 alphanumerics |
| `IsValidAccountNumber(value)` | 8 to 17 digits (example with underscores counts as valid) |
| `IsValidRoutingNumber(value)` | Exactly 9 digits plus checksum (3*(d0+d3+d6) + 7*(d1+d4+d7) + (d2+d5+d8)) mod 10 = 0 |
| `IsValidSortCode(value)` | 6 digits ("12 34 56" valid) |
| `IsCreditCardNumber(value)` | 13-19 digits (no Luhn check stated) |
| `IsCurrencyCode(value)` | ISO 4217 shape: exactly 3 upper-case letters |
| `IsAmountPositive(value)`, `IsAmountNegative(value)`, `IsAmountBetween(value, min, max)` | Between inclusive by default |
| `IsTaxCalculationValid(net, taxRate, gross)` | net + net*taxRate = gross |
| `IsLineItemTotalValid(itemPrice, quantity, totalPrice)` | price * quantity = total |
| `IsDiscountValid(originalPrice, discountAmount, finalPrice)` | original - discount = final |
Tolerance for rounding in the calculation checks: Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicatefinancial.html

## Boolean, Object and Validation predicates
**Boolean** (any input, case-insensitive true/false/yes/no/1/0):
| Predicate | Notes |
|---|---|
| `IsBoolean(value)` | "yes", "0", 1 parse; "hello", [], {} do not |
| `IsTrue(value)` | True after automatic conversion; examples: 1 and 100 are true, 0 is false (other numbers not stated) |
| `IsFalse(value)` | null, "" and 0 count as false |
| `IsNullOrTrue(value)`, `IsNullOrFalse(value)` | Null/undefined pass both |

**Object** (type-strict comparisons; ranges inclusive):
| Predicate | Notes |
|---|---|
| `IsDefined(value)`, `IsUndefined(value)` | IsUndefined also true for null |
| `IsNull(value)`, `IsNotNull(value)`, `IsNullOrUndefined(value)` | |
| `IsType(value, type)`, `IsType(value, typeName)` | Type object (typeof(int)) or type name string ("string", "Array") |
| `Equals(value1, value2)`, `NotEquals(value1, value2)` | Structural equality for objects ({a: 1}) |
| `IsOneOf(value, ...options)`, `IsOneOf(value, options)` | Options as arguments, or as a comma list / JSON array string ("red, green, blue", "[1,2,3]") |
| `IsNotOneOf(value, ...options)`, `IsNotOneOf(value, options)` | True when the value matches none of the options; one example contradicts this (see Gaps and oddities) |
| `IsBetween(value, min, max)` | Numbers or dates |

**Validation** (conditional rules for forms and workflow):
| Predicate | True when |
|---|---|
| `IsRequired(value)` | Present and not empty; 0 and false are present; "", " ", null, [] are not |
| `IsOptional(value)` | Absent, null, undefined or empty (" ", [], {} included) |
| `IsValidWhen(value, condition)` | Condition false, or condition true and value passes IsRequired |
| `IsInvalidWhen(value, condition)` | Condition false, or condition true and value empty/absent |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicateboolean.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicateobject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionspredicatevalidation.html

## Error codes in rules
Error codes are values a function returns to signal success or failure; you can create your own and use them in rules (right-click **Error codes** in the rule editor). Creation is covered under Manage error codes (not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_functionserrorcodes.html
