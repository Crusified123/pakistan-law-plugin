---
name: pk-limitation-calculator
description: Work out the last date for filing a suit, appeal, revision, review or application in Pakistan under the Limitation Act 1908 and special laws, applying exclusion of the starting day and certified-copy time (s.12), good-faith time (s.14), and court-closed days (s.4), with a built-in table of common periods and a step-by-step date method. Use whenever someone asks "when is the last date", "is this time-barred", or needs a limitation computation for a Pakistani court or tribunal.
---

# Limitation calculator

Read `pk-legal-core/references/limitation-table.md` for the full table of periods, then compute the date with the method below. Count the dates carefully and show every step, so the user can check the arithmetic.

## Steps

1. **Identify the period.** Special laws override the Limitation Act (s.29(2)). Check the forum's own statute first (FIO 2001, Customs Act, Rented Premises Act, Service Tribunals Act, Consumer Protection Act, Family Courts Act, Income Tax Ordinance etc.).
2. **Identify the starting point.** Date of judgment/order, date of service or communication (tax and customs appeals run from communication/service), date of first service of summons (banking leave to defend), date of first appearance (Punjab rent leave to contest), date of the cause of action (suits).
3. **Exclusions.**
   - s.12(1): the day from which the period runs is excluded.
   - s.12(2)–(3): time "requisite" for obtaining a certified copy of the decree/order (and judgment) is excluded, from the date of application to the date the copy was ready for delivery. Copy applied for after the period expired gives no benefit. Courts differ on counting the end days; this method counts both ends inclusive. State this when it matters.
   - s.14: time spent in good faith before a court without jurisdiction.
   - s.15: time during which proceedings were stayed by injunction.
4. **Closed day (s.4):** if the last day falls on a day the court is closed, the filing is in time on the next day the court reopens. Treat Sundays as closed unless told otherwise, and ask about gazetted holidays and court vacations.
5. **Condonation (s.5):** available for appeals and most applications, not suits, and not where a special law excludes it (e.g. s.115 CPC revision). Each day of delay must be explained.

## Date method

1. **Base last day.**
   - Period in days: start date plus the number of days. Because the start day is excluded (s.12(1)), day 1 is the day after the start date, so the result is simply start + N days.
   - Period in months or years: the same date in the later month or year. If that date does not exist (for example 31 February), use the last day of that month.
2. **Copy time.** If a certified copy was applied for before the base last day, count the days from the application date to the ready date, both days included, and add them. If the copy was applied for after the base last day, add nothing and warn that the matter is already late.
3. **Other exclusions.** Add any s.14 or s.15 days.
4. **Closed day.** If the result is a Sunday or a holiday the user named, move it to the next open day.
5. **Check the weekday.** Name the weekday of the final date, and recount once before you answer.

### Worked example

Criminal appeal to the High Court (60 days, Art. 155). Judgment 2 March 2026. Copy applied 3 March, ready 20 March.

- Base last day: 2 March + 60 days = 1 May 2026.
- Copy time: 3 March to 20 March, both included = 18 days. 1 May + 18 days = 19 May 2026.
- 19 May 2026 is a Tuesday, so no shift is needed.
- **Last date for filing: 19 May 2026.**

## Common periods

Periods marked **[verify]** were not confirmed against a current official text.

| Matter | Period | Source |
|---|---|---|
| Civil appeal to District Judge (s.96 / O.XLIII CPC) | 30 days | Art. 152 |
| Civil appeal to High Court from subordinate court | 90 days | Art. 156 |
| Appeal from HC original-side decree (ICA period commonly taken the same: verify) | 20 days | Art. 151 |
| Civil revision s.115 CPC (s.5 not available) | 90 days | s.115 CPC |
| Review (s.114 / O.XLVII CPC), court other than HC original side | 90 days | Art. 173 |
| Restoration of suit dismissed in default (O.IX r.9) | 30 days | Art. 163 |
| Setting aside ex parte decree (O.IX r.13) | 30 days | Art. 164 |
| Bringing legal representatives on record | 90 days | Arts. 176-177 |
| Leave to defend summary suit (O.XXXVII CPC) | 10 days | Art. 159 |
| Objections to arbitration award | 30 days | Art. 158 |
| Possession under s.9 Specific Relief Act | 6 months | Art. 3 |
| Specific performance of contract | 3 years | Art. 113 |
| Breach of unregistered contract | 3 years | Art. 115 |
| Breach of registered contract | 6 years | Art. 116 |
| Cancellation of instrument | 3 years | Art. 91 |
| Suit not otherwise provided for | 6 years | Art. 120 |
| Possession after dispossession | 12 years | Art. 142 |
| Application not otherwise provided for | 3 years | Art. 181 |
| Appeal from sentence of death | 7 days | Art. 150 |
| Criminal appeal to court other than HC (s.408) | 30 days | Art. 154 |
| Criminal appeal to High Court (s.410) | 60 days | Art. 155 |
| Appeal against acquittal by aggrieved person (s.417(2A)) | 30 days | s.417(2A) Cr.P.C. |
| Appeal against acquittal in complaint case (s.417(2)) | 60 days | s.417(3) Cr.P.C. |
| Leave to defend, FIO 2001 (from first service) | 30 days | s.10 FIO 2001 |
| Appeal to HC from Banking Court | 30 days | s.22 FIO 2001 |
| Customs appeal to Collector (Appeals) | 30 days | s.193 Customs Act |
| Customs appeal to Appellate Tribunal | 45 days | s.194A Customs Act |
| Customs reference to High Court | 30 days | s.196 Customs Act |
| Income tax appeal to Commissioner (Appeals) | 30 days | s.127 ITO 2001 **[verify]** |
| Income tax appeal to ATIR | 60 days | s.131 ITO 2001 **[verify]** |
| Income tax reference to High Court | 90 days | s.133 ITO 2001 **[verify]** |
| Leave to contest eviction, Punjab (from first appearance) | 10 days | s.22 PRPA 2009 |
| Rent appeal to District Judge, Punjab | 30 days | s.28 PRPA 2009 |
| Appeal to Punjab Service Tribunal (from departmental order) | 30 days | s.4 PSTA 1974 |
| Consumer claim, Punjab (from cause of action) | 30 days | s.28 PCPA 2005 |
| Consumer appeal to Lahore High Court | 30 days | s.33 PCPA 2005 |
| Family Court appeal (s.14 Family Courts Act) | 30 days | s.14 FCA 1964 **[verify]** |
| Appeal to SECP Appellate Bench | 30 days | s.33 SECP Act |

## Output to the user

State: the period and its source; the start date; each exclusion with dates; the computed last day; any shift for a closed day; and the final date. Then warn about anything that could change it (special-law period, unverified period, disputed date of service or communication, s.5 not available). If the matter is already late, say so plainly and outline the condonation application (see `pk-filing-bundle` §3).
