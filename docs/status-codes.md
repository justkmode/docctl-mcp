# Status codes, issue purposes and stages

A document has several separate "dimensions". DocCtl keeps them apart:

| Dimension | Question it answers | Example | Who sets it |
|---|---|---|---|
| Identity | Which document is it? | `NVN-JKR-ZZ-00-DR-A-0101` | file name |
| Revision | Which version? | `P02`, `C01` | file name |
| CDE state | Where is it? | WIP / SHARED / PUBLISHED | folder (or CDE export) |
| **Issue purpose** | What may it be used for? | IFR, IFA, IFC | document controller (`issue_purpose` column) |
| Stage | How mature is the design? | Basic Design, Detailed Design, Execution | project plan (milestone M1.2 / M2) |

> **Naming trap:** in this repo **IFC = Issued for construction**. It is *not* the `.ifc` model format (Industry Foundation Classes).

## Default vocabulary: issue purposes (industrial / EPC-style projects)

Used now because the current (German) project works with them. Defined in `src/docctl_mcp/rules.py`.

| Code | Meaning | Expected CDE state |
|---|---|---|
| FYI | For information | SHARED |
| IFR | Issued for review | SHARED |
| IFA | Issued for approval | SHARED |
| IFT | Issued for tender | SHARED |
| IFC | Issued for construction | SHARED or PUBLISHED (German project) |
| AFC | Approved for construction | PUBLISHED |
| ASB | As-built | PUBLISHED |

Rules DocCtl applies:

- **WIP:** no issue purpose expected. Naming problems are **info only** (nobody is asked to rename work in progress). Files that exist only in WIP are listed on the **WIP watchlist**.
- **SHARED / PUBLISHED:** missing purpose = info; unknown code = warning; a code in the wrong state (for example IFR in PUBLISHED) = warning.

## To revisit later: ISO 19650 status codes (UK National Annex)

| Code | Meaning | CDE state | Revision |
|---|---|---|---|
| S0 | Initial status / work in progress | WIP | preliminary |
| S1 | Suitable for coordination | SHARED | P |
| S2 | Suitable for information | SHARED | P |
| S3 | Suitable for review and comment | SHARED | P |
| S4 | Suitable for stage approval | SHARED | P |
| A1, A2, … | Authorised and accepted | PUBLISHED | C |
| B1, B2, … | Partial sign-off with comments | PUBLISHED | P |
| CR | As-constructed record | PUBLISHED | C |

In ISO 19650 the status and revision are **metadata** of the file in the CDE, not part of the file name. A drawing's title block usually shows the same values.

## Stages differ per country and project

| Country / type | Typical stages |
|---|---|
| Industrial / EPC (e.g. the German project) | Basic Design → Detailed Design → Execution, with 30 / 60 / 90 % review checkpoints |
| Denmark (YBL 18) | Idéoplæg, Byggeprogram → Dispositionsforslag, Projektforslag → Myndighedsprojekt, Udbudsprojekt, Udførelsesprojekt → Udførelse → Aflevering |
| France (loi MOP) | ESQ (esquisse) → APS / APD (avant-projet) → PRO (projet) → ACT → EXE (études d'exécution), VISA, DET, AOR |

That is why stages and vocabularies will live in a **project profile** (milestone M1.2), not in the code.
