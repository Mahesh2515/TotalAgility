# API index: BusinessCalendarService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (37 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_business_calendar_service.html

| Returns | Method | Parameters |
|---|---|---|
| `TimeCategory` | `AddTimeCategory2` | string sessionId, TimeCategory timeCategory |
| `void` | `DeleteTimeCategory` | string sessionId, TimeCategoryIdentity timeCategoryIdentity |
| `string` | `ExportBusinessCalendarDataAsXml` | string sessionId |
| `string` | `GetBusinessCalendarDataAsXml` | string sessionId, short calendarYear |
| `string` | `GetBusinessCalendarDataAsXmlForResource` | string sessionId, ResourceIdentity resourceIdentity, short calendarYear |
| `CalendarAuditLogEntryCollection` | `GetCalendarAuditLog` | string sessionId, Agility.Sdk.Model.Resources.CalendarAuditLogFilter calendarAuditLogFilter |
| `string` | `GetFutureDateUsingWorkingDays2` | string sessionId, int days |
| `DateTime` | `GetFutureDateUsingWorkingHours` | string sessionId, DateTime fromDate, int hours |
| `DateTime` | `GetFutureDateUsingWorkingMinutes` | string sessionId, DateTime fromDate, int minutes |
| `DateTime` | `GetFutureDateUsingWorkingSeconds` | string sessionId, DateTime fromDate, int seconds |
| `DateTime` | `GetFutureDateUsingWorkingTime` | string sessionId, DateTime fromDate, int days, int hours, int minutes, int seconds |
| `TimePeriod` | `GetHoursBreakdown` | string sessionId, int hours |
| `TimePeriod` | `GetMinutesBreakdown` | string sessionId, int minutes |
| `DateTime` | `GetPastDateUsingWorkingDays` | string sessionId, DateTime fromDate, int days |
| `DateTime` | `GetPastDateUsingWorkingHours` | string sessionId, DateTime fromDate, int hours |
| `DateTime` | `GetPastDateUsingWorkingMinutes` | string sessionId, DateTime fromDate, int minutes |
| `DateTime` | `GetPastDateUsingWorkingSeconds` | string sessionId, DateTime fromDate, int seconds |
| `DateTime` | `GetPastDateUsingWorkingTime` | string sessionId, DateTime fromDate, int days, int hours, int minutes, int seconds |
| `TimePeriod` | `GetSecondsBreakdown` | string sessionId, int seconds |
| `TimeCategory` | `GetTimeCategory` | string sessionId, TimeCategoryIdentity timeCategoryIdentity |
| `bool` | `GetUseBusinessCalendar` | string sessionId |
| `int` | `GetWorkingDaysBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate |
| `int` | `GetWorkingHoursBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate |
| `TimePeriod` | `GetWorkingHoursBreakdown` | string sessionId, int hours |
| `int` | `GetWorkingMinutesBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate |
| `TimePeriod` | `GetWorkingMinutesBreakdown` | string sessionId, int minutes |
| `int` | `GetWorkingSecondsBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate |
| `TimePeriod` | `GetWorkingSecondsBreakdown` | string sessionId, int seconds |
| `TimePeriod` | `GetWorkingTimeBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate |
| `WorkPatternAuditLogEntryCollection` | `GetWorkPatternAuditLog` | string sessionId, WorkPatternAuditLogFilter workPatternAuditLogFilter |
| `WorkPatternIdentityCollection` | `GetWorkPatternsForResource` | string sessionId, ResourceIdentity resourceIdentity |
| `string` | `ImportBusinessCalendarDataFromXml` | string sessionId, string xml |
| `bool` | `IsWorkingDateTime` | string sessionId, DateTime dateToCheck |
| `bool` | `IsWorkingDay` | string sessionId, DateTime dateToCheck |
| `string` | `UpdateBusinessCalendarDataFromXml` | string sessionId, short calendarYear, string xml |
| `DateTime` | `UpdateBusinessCalendarDataFromXmlForResource` | string sessionId, ResourceIdentity resourceIdentity, short calendarYear, bool overwrite, DateTime lastModifiedDate, string xml |
| `void` | `UpdateTimeCategory` | string sessionId, TimeCategory timeCategory, bool overwrite |
