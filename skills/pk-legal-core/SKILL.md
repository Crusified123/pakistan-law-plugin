---
name: pk-legal-core
description: Start here for any Pakistani legal task. Routes to the right procedure skill (civil, criminal, family, writ, banking, corporate, tax, customs, service, labour, rent, revenue, consumer, cyber, accountability), sets the drafting and accuracy rules every other skill follows, and holds the forum hierarchy and limitation tables. Use whenever the user asks about Pakistani law, a Pakistani court or tribunal, a pleading, limitation, or which forum to approach.
---

# Pakistani law: core rules and router

This plugin covers Pakistani law organised by procedure. Every branch skill answers the same questions in the same order: **forum and jurisdiction → governing statute and rules → limitation → what to file and its format → annexures and court fee → stages of the case → appeal, revision and review routes → common objections and weaknesses**.

## 1. Accuracy rules (apply to every answer and draft)

1. Apply Pakistani federal law and the law of the relevant province. Default to **Punjab** where the province is not stated, and say so. Flag where Sindh, Khyber Pakhtunkhwa, Balochistan or Islamabad Capital Territory (ICT) rules differ.
2. Cite statutes by full name, year, and exact section, order or rule (e.g. "s.497(2) Cr.P.C. 1898", "Order XXXIX rules 1 and 2 CPC 1908").
3. Check every statutory figure (limitation period, pecuniary limit, fee) against an official or reputable current source before relying on it: Pakistan Code (pakistancode.gov.pk), provincial code sites (e.g. punjabcode.punjab.gov.pk), court websites, FBR, SECP, SBP, provincial assemblies. Laws in Pakistan are amended often (e.g. the Twenty-seventh Constitutional Amendment of 13 November 2025, the Finance Acts every June). Items marked **[verify]** in this plugin were not confirmed against a current official text when written.
4. **Never invent case law.** Use `pk-citation-verification` before quoting any judgment. If a citation cannot be verified, leave it out or mark it "[citation to be verified]".
5. Point out the weaknesses in the user's case and the counter-arguments the other side or the court will raise.
6. When key facts are missing (court, case/FIR number, dates of impugned orders, sections, parties' particulars, earlier proceedings), ask briefly before drafting.
7. Keep drafts concise and court-ready. Formal English for superior and civil courts; Urdu where the forum or document calls for it (see `pk-urdu-drafting`).
8. Never put real client details in examples, templates, blogs or anything shared outside the matter.

## 2. Router

| Matter | Skill |
|---|---|
| Suits, plaints, written statements, injunctions, execution, civil appeals and revisions | `pk-civil-procedure` |
| FIR, 22-A/22-B, bail, quashment, trial, criminal appeals and revisions, transfer, special criminal courts | `pk-criminal-procedure` |
| Khula, dissolution, dower, dowry, maintenance, custody, guardianship, habeas for minors | `pk-family-law` |
| Article 199 writs, intra-court appeals, Federal Constitutional Court, Supreme Court | `pk-constitutional-writs` |
| Bank recovery suits, leave to defend, execution, mortgaged property sale | `pk-banking-recovery` |
| Income tax, sales tax, federal excise, provincial sales tax on services, customs | `pk-tax-customs` |
| Companies, SECP, oppression, winding up, arbitration, partnership, cheques | `pk-corporate-commercial` |
| Civil servants, service tribunals, public sector employees, labour courts | `pk-service-labour` |
| Rent, land revenue, mutation, pre-emption, specific performance, partition | `pk-rent-property-revenue` |
| Consumer courts, cyber crime (PECA/NCCIA), FIA immigration and offloading, NAB, anti-corruption | `pk-special-forums` |
| INDEX, CMs, affidavits, wakalatnama, certificate, counsel block | `pk-filing-bundle` |
| Urdu applications, affidavits of evidence, FIR applications | `pk-urdu-drafting` |
| Working out a filing deadline | `pk-limitation-calculator` |
| Checking any judgment before citing it | `pk-citation-verification` |
| Judges: case management, issues and charges, orders and judgments, interim relief and bail checklists, recording evidence | `pk-judge-case-management`, `pk-judge-orders-judgments`, `pk-judge-checklists`, `pk-judge-evidence-recording` |

## 3. Reference files

- `references/forums-and-hierarchy.md`: court and tribunal hierarchy after the 26th and 27th Amendments.
- `references/limitation-table.md`: consolidated limitation periods across branches, with source and verification status.
- `references/verification-log.md`: what was checked, against which source, and what is still flagged.

Read the relevant reference before answering a forum or limitation question.

## 4. Standard answer shape for "what do I file and where?"

1. Forum, with the provision that gives it jurisdiction (territorial and pecuniary).
2. Remedy and provision (e.g. "petition for pre-arrest bail under s.498 Cr.P.C.").
3. Limitation and how it is computed (exclusions under ss.4, 12 and 14 Limitation Act; condonation under s.5 where it applies).
4. Documents and annexures; court fee.
5. Next stages and the likely timeline.
6. Appeal, revision or review route from the decision.
7. Risks: maintainability, alternate remedy, limitation, jurisdiction, and what the other side will argue.
