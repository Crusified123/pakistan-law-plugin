---
name: pk-limitation-calculator
description: Work out the last date for filing a suit, appeal, revision, review or application in Pakistan under the Limitation Act 1908 and special laws — applies exclusion of the starting day and certified-copy time (s.12), good-faith time (s.14), and court-closed days (s.4), using a bundled calculator script. Use whenever someone asks "when is the last date", "is this time-barred", or needs a limitation computation for a Pakistani court or tribunal.
---

# Limitation calculator

Read `pk-legal-core/references/limitation-table.md` to pick the right period, then compute the date.

## Steps

1. **Identify the period.** Special laws override the Limitation Act (s.29(2)). Check the forum's own statute first (FIO 2001, Customs Act, Rented Premises Act, Service Tribunals Act, Consumer Protection Act, Family Courts Act, Income Tax Ordinance etc.).
2. **Identify the starting point.** Date of judgment/order, date of service or communication (tax and customs appeals run from communication/service), date of first service of summons (banking leave to defend), date of first appearance (Punjab rent leave to contest), date of the cause of action (suits).
3. **Exclusions.**
   - s.12(1): the day from which the period runs is excluded.
   - s.12(2)–(3): time "requisite" for obtaining a certified copy of the decree/order (and judgment) is excluded, from the date of application to the date the copy was ready for delivery. Copy applied for after the period expired gives no benefit. Courts differ on counting the end days; the script counts both ends inclusive — state this when it matters.
   - s.14: time spent in good faith before a court without jurisdiction.
   - s.15: time during which proceedings were stayed by injunction.
4. **Closed day (s.4):** if the last day falls on a day the court is closed, the filing is in time on the next day the court reopens. Sundays are treated as closed by default; pass gazetted holidays and court vacations with `--closed`.
5. **Condonation (s.5):** available for appeals and most applications, not suits, and not where a special law excludes it (e.g. s.115 CPC revision). Each day of delay must be explained.

## The script

`scripts/limitation.py` uses only the Python standard library.

```bash
# list built-in periods (unverified ones are marked [verify])
python3 scripts/limitation.py --list

# criminal appeal to High Court, judgment 2 March, copy applied 3 March, ready 20 March
python3 scripts/limitation.py --matter crl_appeal_hc --from 2026-03-02 \
    --copy-applied 2026-03-03 --copy-ready 2026-03-20

# any period: --days / --months / --years, with holidays
python3 scripts/limitation.py --days 45 --from 2026-05-10 --closed 2026-06-24 2026-06-25
```

Month and year periods end on the same date of the later month; where that date does not exist (e.g. 31st), the last day of the month is used.

## Output to the user

State: the period and its source; the start date; each exclusion with dates; the computed last day; any shift for a closed day; and the final date. Then warn about anything that could change it (special-law period, unverified period, disputed date of service or communication, s.5 not available). If the matter is already late, say so plainly and outline the condonation application (see `pk-filing-bundle` §3).
