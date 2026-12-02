# GRC104: The GlobalSync Inc. Compliance Crisis

**Course:** GRC104 (Compliance, Audit and Legal Frameworks)
**Author:** Adaeze Elizabeth Adeteye
**Role played:** Newly appointed Chief Compliance Officer, GlobalSync Inc.

A case-study exercise on compliance frameworks, audit processes, data privacy law and the legal consequences of non-compliance. Scenario: a US multinational cloud-collaboration company with EU and Brazil operations receives a whistleblower email alleging cross-border transfer failures, bribery, ignored deletion requests and weak financial controls, six months before a major merger.

## Read the report

- **[Open the full report (formatted page)](report/GRC104_Compliance_Report.md)**
- **[Open the PDF version](report/GRC104_Compliance_Report.pdf)**

![Risk matrix](evidence/risk_matrix.png)

## What is in this repository

| Path | Contents |
|---|---|
| [`report/GRC104_Compliance_Report.md`](report/GRC104_Compliance_Report.md) | Full report (Markdown, renders on GitHub) |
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
