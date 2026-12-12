#!/usr/bin/env python3
"""Pakistani limitation calculator (standard library only).

Computes the last date for filing from a start date and a period, applying:
  * exclusion of the day from which the period runs (s.12(1) Limitation Act 1908),
  * exclusion of time taken to obtain certified copies (s.12(2)/(3)),
  * any other excluded days you give (e.g. s.14 good-faith proceedings),
  * s.4: if the last day falls on a day the court is closed, the next open day.

It does NOT decide which period applies, whether s.5 condonation is available,
or whether a special law overrides the Limitation Act. Confirm the period
against the current statute before relying on the result.

Examples:
  python3 limitation.py --list
  python3 limitation.py --matter crl_appeal_hc --from 2026-03-02 \
      --copy-applied 2026-03-03 --copy-ready 2026-03-20
  python3 limitation.py --days 45 --from 2026-05-10 --closed 2026-06-25
  python3 limitation.py --months 6 --from 2026-01-31
"""
import argparse
import calendar
import datetime as dt
import sys

# key: (amount, unit, description, source, verified?)
PERIODS = {
    "civil_appeal_dj": (30, "days", "Civil appeal to District Judge (s.96 / O.XLIII CPC)", "Art. 152", True),
    "civil_appeal_hc": (90, "days", "Civil appeal to High Court from subordinate court", "Art. 156", True),
    "hc_original_side_appeal": (20, "days", "Appeal from HC original-side decree (ICA period commonly taken the same: verify)", "Art. 151", True),
    "civil_revision": (90, "days", "Civil revision s.115 CPC (s.5 not available)", "s.115 CPC", True),
    "review": (90, "days", "Review (s.114 / O.XLVII CPC), court other than HC original side", "Art. 173", True),
    "restore_suit": (30, "days", "Restoration of suit dismissed in default (O.IX r.9)", "Art. 163", True),
    "set_aside_ex_parte": (30, "days", "Setting aside ex parte decree (O.IX r.13)", "Art. 164", True),
    "legal_reps": (90, "days", "Bringing legal representatives on record", "Arts. 176-177", True),
    "leave_to_defend_o37": (10, "days", "Leave to defend summary suit (O.XXXVII CPC)", "Art. 159", True),
    "award_objections": (30, "days", "Objections to arbitration award", "Art. 158", True),
    "possession_s9_sra": (6, "months", "Possession under s.9 Specific Relief Act", "Art. 3", True),
    "specific_performance": (3, "years", "Specific performance of contract", "Art. 113", True),
    "contract_unregistered": (3, "years", "Breach of unregistered contract", "Art. 115", True),
    "contract_registered": (6, "years", "Breach of registered contract", "Art. 116", True),
    "cancellation": (3, "years", "Cancellation of instrument", "Art. 91", True),
    "residuary_suit": (6, "years", "Suit not otherwise provided for", "Art. 120", True),
    "possession_dispossession": (12, "years", "Possession after dispossession", "Art. 142", True),
    "residuary_application": (3, "years", "Application not otherwise provided for", "Art. 181", True),
    "death_sentence_appeal": (7, "days", "Appeal from sentence of death", "Art. 150", True),
    "crl_appeal_sessions": (30, "days", "Criminal appeal to court other than HC (s.408)", "Art. 154", True),
    "crl_appeal_hc": (60, "days", "Criminal appeal to High Court (s.410)", "Art. 155", True),
    "acquittal_417_2a": (30, "days", "Appeal against acquittal by aggrieved person (s.417(2A))", "s.417(2A) Cr.P.C.", True),
    "acquittal_417_2": (60, "days", "Appeal against acquittal in complaint case (s.417(2))", "s.417(3) Cr.P.C.", True),
    "banking_leave_to_defend": (30, "days", "Leave to defend, FIO 2001 (from first service)", "s.10 FIO 2001", True),
    "banking_appeal": (30, "days", "Appeal to HC from Banking Court", "s.22 FIO 2001", True),
    "customs_appeal_collector": (30, "days", "Customs appeal to Collector (Appeals)", "s.193 Customs Act", True),
    "customs_appeal_tribunal": (45, "days", "Customs appeal to Appellate Tribunal", "s.194A Customs Act", True),
    "customs_reference_hc": (30, "days", "Customs reference to High Court", "s.196 Customs Act", True),
    "income_tax_cir_appeals": (30, "days", "Income tax appeal to Commissioner (Appeals)", "s.127 ITO 2001", False),
    "income_tax_atir": (60, "days", "Income tax appeal to ATIR", "s.131 ITO 2001", False),
    "income_tax_reference": (90, "days", "Income tax reference to High Court", "s.133 ITO 2001", False),
    "rent_leave_to_contest_pb": (10, "days", "Leave to contest eviction, Punjab (from first appearance)", "s.22 PRPA 2009", True),
    "rent_appeal_pb": (30, "days", "Rent appeal to District Judge, Punjab", "s.28 PRPA 2009", True),
    "service_tribunal_pb": (30, "days", "Appeal to Punjab Service Tribunal (from departmental order)", "s.4 PSTA 1974", True),
    "consumer_claim_pb": (30, "days", "Consumer claim, Punjab (from cause of action)", "s.28 PCPA 2005", True),
    "consumer_appeal_pb": (30, "days", "Consumer appeal to Lahore High Court", "s.33 PCPA 2005", True),
    "family_appeal": (30, "days", "Family Court appeal (s.14 Family Courts Act)", "s.14 FCA 1964", False),
    "secp_appellate_bench": (30, "days", "Appeal to SECP Appellate Bench", "s.33 SECP Act", True),
}


def parse_date(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        sys.exit(f"Bad date '{s}'. Use YYYY-MM-DD.")


def add_months(d, months):
    m = d.month - 1 + months
    y = d.year + m // 12
    m = m % 12 + 1
    day = min(d.day, calendar.monthrange(y, m)[1])
    return dt.date(y, m, day)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list", action="store_true", help="list built-in matters")
    p.add_argument("--matter", help="key from --list")
    p.add_argument("--days", type=int)
    p.add_argument("--months", type=int)
    p.add_argument("--years", type=int)
    p.add_argument("--from", dest="start", help="date the period runs from (judgment/order/service/cause), YYYY-MM-DD")
    p.add_argument("--copy-applied", help="date certified copy applied for")
    p.add_argument("--copy-ready", help="date certified copy was ready for delivery")
    p.add_argument("--exclude-days", type=int, default=0, help="other days to exclude (e.g. s.14)")
    p.add_argument("--closed", nargs="*", default=[], help="court-closed dates YYYY-MM-DD (holidays)")
    p.add_argument("--open-sundays", action="store_true", help="do not treat Sundays as closed")
    a = p.parse_args()

    if a.list:
        for k, (n, u, desc, src, ok) in PERIODS.items():
            flag = "" if ok else "  [verify]"
            print(f"{k:28} {n:>3} {u:6} {desc} — {src}{flag}")
        return

    if not a.start:
        p.error("--from is required")
    start = parse_date(a.start)

    note = ""
    if a.matter:
        if a.matter not in PERIODS:
            p.error(f"unknown matter '{a.matter}'; use --list")
        n, unit, desc, src, ok = PERIODS[a.matter]
        note = f"{desc} ({src}){'' if ok else ' — period NOT verified, check the statute'}"
    elif a.days is not None:
        n, unit = a.days, "days"
    elif a.months is not None:
        n, unit = a.months, "months"
    elif a.years is not None:
        n, unit = a.years, "years"
    else:
        p.error("give --matter, --days, --months or --years")

    # s.12(1): the day from which the period runs is excluded, so day 1 is start+1.
    if unit == "days":
        last = start + dt.timedelta(days=n)
    elif unit == "months":
        last = add_months(start, n)
    else:
        last = add_months(start, 12 * n)

    excluded = a.exclude_days
    copy_note = ""
    if a.copy_applied or a.copy_ready:
        if not (a.copy_applied and a.copy_ready):
            p.error("give both --copy-applied and --copy-ready")
        ca, cr = parse_date(a.copy_applied), parse_date(a.copy_ready)
        if cr < ca:
            p.error("--copy-ready is before --copy-applied")
        if ca < start:
            p.error("--copy-applied is before --from")
        # Time "requisite" for the copy: from the day of application to the day it was ready, both inclusive.
        copy_days = (cr - ca).days + 1
        excluded += copy_days
        copy_note = f"Copy time excluded (s.12): {copy_days} day(s), {ca} to {cr}."
        # Note: if the copy was applied for after the period expired, no exclusion helps.
        if ca > last:
            copy_note += " WARNING: copy applied for after the period had already expired."

    last = last + dt.timedelta(days=excluded)

    closed = {parse_date(x) for x in a.closed}
    shifted = last
    while (shifted.weekday() == 6 and not a.open_sundays) or shifted in closed:
        shifted += dt.timedelta(days=1)

    print(f"Period: {n} {unit} from {start}" + (f" — {note}" if note else ""))
    if copy_note:
        print(copy_note)
    if a.exclude_days:
        print(f"Other excluded days: {a.exclude_days}")
    print(f"Last day by computation: {last} ({last.strftime('%A')})")
    if shifted != last:
        print(f"Court closed on that day; file on next open day (s.4): {shifted} ({shifted.strftime('%A')})")
    print(f"LAST DATE FOR FILING: {shifted}")
    print("Check: special-law period, s.5 availability, court calendar, and the statute's current text.")


if __name__ == "__main__":
    main()
