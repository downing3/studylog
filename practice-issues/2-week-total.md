`studylog week` sometimes reports more time than I studied in the last 7 days.

**To reproduce**

1. Study 60 minutes on the same weekday two weeks running, such as Sunday and the Sunday before. Log both.
2. Run `studylog week` on the second Sunday.

**Expected:** `Last 7 days: 1h 0m`

**Actual:** `Last 7 days: 2h 0m`

**Done when**

- The total covers exactly 7 days: today and the 6 days before it
- A test fails without the fix and passes with it
