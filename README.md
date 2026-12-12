# Pakistan Law: Procedure for Lawyers and Judges

Created by **Muhammad Shafique Baloch**, Advocate High Court, Baloch Law Firm, Lahore · [bestlawyerlahore.com](https://bestlawyerlahore.com)

A Claude plugin for Pakistani legal practice, organised by procedure. It helps lawyers find the right forum, compute limitation, draft pleadings and assemble filing bundles across every major branch of law, and gives judges neutral structure and checklists for case management, orders, judgments and evidence.

> **Not legal advice.** This plugin is a drafting and research aid for qualified professionals. Pakistani statutes change often (Finance Acts every June; the 26th and 27th Constitutional Amendments in 2024–25). Items marked **[verify]** were not confirmed against a current official text. Check every section, period and citation before relying on it.

## Skills

### Lawyers
| Skill | Covers |
|---|---|
| `pk-legal-core` | Start here: accuracy rules, router, court hierarchy after the 27th Amendment, consolidated limitation table, verification log |
| `pk-civil-procedure` | CPC suits, written statements, O.VII r.11, O.XXXIX, O.IX r.13, s.12(2), execution, appeals, revision, review |
| `pk-criminal-procedure` | FIR, 22-A/22-B, bail (497/498), cancellation, 561-A, 249-A/265-K, trial, appeals, revision, transfer, special criminal courts |
| `pk-family-law` | Khula, dissolution, dower, dowry, maintenance, custody, guardianship, habeas for minors (Punjab 2015 amendments) |
| `pk-constitutional-writs` | Art. 199 writs, intra-court appeals, Federal Constitutional Court (Arts. 175B–175L), Supreme Court (Art. 185), Art. 212 |
| `pk-banking-recovery` | FIO 2001 suits, leave to defend, interim decrees, s.15 sale, execution, appeals |
| `pk-tax-customs` | Income tax, sales tax, federal excise, provincial sales tax on services, Customs Act Chapter XIX |
| `pk-corporate-commercial` | Companies Act 2017, SECP, arbitration, partnership, cheques (s.489-F PPC, O.XXXVII) |
| `pk-service-labour` | Service Tribunals, disciplinary proceedings, Labour Courts |
| `pk-rent-property-revenue` | Rent (Punjab 2009 Act and others), property suits, pre-emption, land revenue and mutation |
| `pk-special-forums` | Consumer courts, PECA/NCCIA cyber crime, FIA immigration and offloading, NAB, anti-corruption, ombudsmen |
| `pk-filing-bundle` | INDEX, CMs, affidavit pattern, verification, certificate, counsel block, wakalatnama, vigilance checklist |
| `pk-urdu-drafting` | Urdu affidavits of evidence, FIR applications, 22-A petitions, departmental applications |
| `pk-limitation-calculator` | Limitation rules plus a standard-library Python calculator (`scripts/limitation.py`) |
| `pk-citation-verification` | How to verify Pakistani case-law and statutory citations before use |

### Judges (structure and checklists only — never outcomes)
| Skill | Covers |
|---|---|
| `pk-judge-case-management` | Stage checklists, framing issues and charges, adjournment logs |
| `pk-judge-orders-judgments` | Structures for civil, appellate, criminal, bail, injunction and family judgments and orders |
| `pk-judge-checklists` | Neutral considerations for bail, injunctions, stays, suspension of sentence, leave to defend |
| `pk-judge-evidence-recording` | QSO 1984, O.XVIII CPC, Cr.P.C. recording, exhibits, objections |

The judges' skills carry a neutrality rule: they never suggest findings, weigh evidence or indicate a result.

## Coverage

Civil, criminal, family, constitutional (High Court, FCC, Supreme Court), banking, income tax, sales tax and excise, customs, corporate and SECP, arbitration, commercial and cheques, service, labour, rent, property and pre-emption, land revenue, consumer, cyber crime, immigration (FIA), accountability, anti-corruption — 19 skills across about 20 areas. Punjab practice is the default, with notes where Sindh, KP, Balochistan and Islamabad differ.

## Install and test

```bash
# try it locally without installing
claude --plugin-dir ./pakistan-law-plugin

# check the structure
claude plugin validate ./pakistan-law-plugin
```

The limitation calculator needs only Python 3:

```bash
python3 skills/pk-limitation-calculator/scripts/limitation.py --list
```

## Example prompts

1. "My client's post-arrest bail was dismissed by the Additional Sessions Judge on 2 March 2026. What is the next forum, and draft the skeleton of a bail petition under section 497 Cr.P.C. for the Lahore High Court."
2. "A criminal appeal to the High Court against conviction: the judgment was announced on 2 March 2026, copy applied 3 March and ready 20 March. Compute the last day to file."
3. "I am a civil judge. Give me a framing-of-issues checklist for a suit for specific performance of an agreement to sell, without suggesting any outcome."
4. "Which forum hears a recovery suit by a bank under the Financial Institutions (Recovery of Finances) Ordinance 2001, and what are the leave-to-defend and appeal periods?"

## What the plugin runs and sends

- The skills are plain Markdown instructions and reference tables that Claude reads.
- `skills/pk-limitation-calculator/scripts/limitation.py` is a small, readable Python 3 script that uses only the standard library. It runs on your own computer when Claude calls it to count limitation days, and it reads only the dates you give it.
- The plugin makes no network requests, connects to no outside service, collects no data, and stores nothing. It contains no hooks and no MCP servers.

## Use with care

Everything the plugin helps produce is AI-generated. A qualified lawyer must check every draft, period and citation before it is filed or relied on, and a judge must decide every matter on the record alone. Statutes and periods marked **[verify]** are listed in `skills/pk-legal-core/references/verification-log.md`.

## Troubleshooting

- If a skill does not trigger, name it in your request, for example "use pk-limitation-calculator".
- If the limitation script does not run, check that Python 3 is installed with `python3 --version`.
- Run `claude plugin validate ./pakistan-law-plugin` to check the folder after any change.

## Support

Report problems or suggest corrections through this repository's Issues tab on GitHub. Contributions must not include any client, case or personal data.

## Author

Muhammad Shafique Baloch, Advocate High Court, Baloch Law Firm, Lahore · [bestlawyerlahore.com](https://bestlawyerlahore.com)
