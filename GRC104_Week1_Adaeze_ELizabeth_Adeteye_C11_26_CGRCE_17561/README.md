# GRC104: The GlobalSync Inc. Compliance Crisis

**Course:** GRC104: Compliance, Audit and Legal Frameworks   
**Author:** Adaeze Elizabeth Adeteye   
**Student ID:** C11/26/CGRCE/17561   
**Role played:** Newly appointed Chief Compliance Officer, GlobalSync Inc.

## Case Study Overview

This repository contains my response to the GRC104 compliance case study on **GlobalSync Inc.**, a fast-growing US cloud collaboration company with major operations in the EU and Brazil. Its compliance programme did not keep pace with its growth. A whistleblower alerts the Board to four serious failures, six months before a major merger with a European company. As the newly appointed Chief Compliance Officer, I triage the risks, run a targeted audit, handle the regulatory and legal fallout, and present a remediation plan to the Board.

### The four allegations

| | Allegation | Framework at risk |
|---|---|---|
| A | EU customer data is transferred to the US with no valid legal mechanism | GDPR Chapter V, *Schrems II* |
| B | Brazil sales team offers "incentives" to win government contracts | FCPA, Brazil Clean Company Act |
| C | No central process for deletion requests, and many are ignored | GDPR Art. 17, CCPA/CPRA, LGPD |
| D | Financial reporting controls cannot be proven effective | Sarbanes-Oxley ss. 302 and 404 |

### Why the stakes are high

- **The merger:** undisclosed compliance liabilities can derail the deal or cut its value.
- **Fines:** up to EUR 20M or 4% of worldwide turnover under GDPR.
- **Criminal exposure:** bribery and false certification can lead to prosecution of the company and individuals.
- **Operations:** regulators can order EU data flows to stop, which would halt service to EU customers.
- **Pattern:** four failures in four legal areas point to a weak control culture, not isolated mistakes.

### Scope of this work

1. Initial discovery and risk triage (5x5 risk matrix)
2. Compliance audit: scope, evidence plan and a formal finding
3. Regulatory and legal response: CNIL, California class action and a DOJ Deferred Prosecution Agreement
4. Corrective Action Plan and Board presentation
5. Bonus: future-proofing recommendation

### Assumptions

- GlobalSync is treated as an SEC registrant for the SOX analysis.
- Corrective action plan dates assume Board approval on 1 February 2027.
- The case is fictional, and this is a training exercise, not legal advice.

## Read the report

- **[Open the full report (formatted page)](report/GRC104_Compliance_Report.md)**
- **[Open the PDF version](report/GRC104_Compliance_Report.pdf)**

![Risk matrix](evidence/risk_matrix.png)

## What is in this repository

| Path | Contents |
|---|---|
| [`report/GRC104_Compliance_Report.md`](report/GRC104_Compliance_Report.md) | Full report |
| [`report/GRC104_Compliance_Report.pdf`](report/GRC104_Compliance_Report.pdf) | Same report as PDF for submission |
| [`evidence/risk_matrix.png`](evidence/risk_matrix.png) | 5x5 risk matrix with Allegations A-D plotted |
| [`evidence/make_risk_matrix.py`](evidence/make_risk_matrix.py) | Script that regenerates the matrix (needs `matplotlib`) |
| [`evidence/corrective_action_plan.csv`](evidence/corrective_action_plan.csv) | Corrective Action Plan for the DSR failure (importable to Excel) |

## Summary of the work

| Part | Task | Outcome |
|---|---|---|
| 1 | Whistleblower triage; 5x5 risk matrix | A and C rated Critical (20); B High, escalated for Catastrophic impact (15); D High (12) |
| 2 | Audit scope; evidence plan for EU-US transfers; formal finding on DSRs | Scope by business unit and data flow; Condition/Criteria/Cause/Effect finding rated Critical |
| 3 | CNIL inquiry; California class action; DOJ DPA | Layered SCC + TIA + DPF approach; fine cap of EUR 20M or 4% of turnover; CCPA right to delete (with private-right-of-action caveat); DPA benefits and obligations |
| 4 | Corrective Action Plan; Board opening statement | Six-action CAP with owners, dates and metrics; tone-at-the-top statement |
| Bonus | Future-proofing trend | Continuous auditing and controls monitoring |

## Regenerating the risk matrix

```bash
pip install matplotlib
python evidence/make_risk_matrix.py
```

## Notes and assumptions

- GlobalSync is assumed to be an SEC registrant for the SOX analysis (Allegation D).
- CAP dates assume Board approval on 1 February 2027.
- The status of the appeal against the EU-US Data Privacy Framework should be re-checked before relying on it.
- This is a training exercise, not legal advice.
