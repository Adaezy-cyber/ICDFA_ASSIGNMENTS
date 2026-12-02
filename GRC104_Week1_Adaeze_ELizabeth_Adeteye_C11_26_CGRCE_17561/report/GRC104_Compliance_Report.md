---
title: "GRC104: The GlobalSync Inc. Compliance Crisis"
subtitle: "Chief Compliance Officer Assessment and Board Report"
author: "Adaeze Elizabeth Adeteye"
---

# Executive Summary

GlobalSync Inc. faces four whistleblower allegations that, taken together, threaten the planned EU merger, the company's licence to operate in the EU and Brazil, and the personal liability of its executives. This report triages the allegations, scopes a targeted audit, drafts a formal finding on the data subject request (DSR) failure, answers the regulatory, litigation and DOJ questions, and sets out a corrective action plan.

| Allegation | Primary framework | Inherent score | Rating |
|---|---|---|---|
| A. EU-US transfers with no valid mechanism | GDPR Chapter V (Arts. 44-49) | 20 | Critical |
| B. Brazil "incentives" for government contracts | FCPA; Brazil Clean Company Act | 15 | High (escalated, see 1.2) |
| C. No DSR process; requests ignored | GDPR Arts. 12 and 17; CCPA/CPRA; LGPD | 20 | Critical |
| D. Cannot prove financial reporting controls | SOX ss. 302 and 404 | 12 | High |

**Assumptions.** The scenario does not say whether GlobalSync is publicly listed. SOX is analysed on the basis that it is an SEC registrant (or preparing to become one). If it is private, Allegation D falls back to contractual, lender and merger due-diligence exposure. Dates in the corrective action plan are relative to an assumed Board approval date of **1 February 2027**.

---

# Part 1: Initial Discovery and Risk Triage

## Task 1.1: The Whistleblower Email

| | Primary regulation / framework | Potential legal implication | Key dimension |
|---|---|---|---|
| **A. EU data processed in US with no legal mechanism** | **GDPR Chapter V**, Arts. 44-46 (transfer rules), read with the CJEU's *Schrems II* ruling (Case C-311/18) | **Financial penalty**: up to EUR 20M or 4% of total worldwide annual turnover, whichever is higher (Art. 83(5)(c)). **Administrative action**: supervisory authorities can order suspension of data flows (Art. 58(2)(j)). **Civil claims** from data subjects (Art. 82) and customer contract breach. | **Unintentional but systemic.** Most likely a growth-driven governance gap rather than a decision to break the law. It affects every EU tenant routed to the US data centre. It becomes harder to defend as unintentional once the company has been put on notice. |
| **B. Brazil sales "incentives" for government contracts** | **US FCPA** anti-bribery provisions (GlobalSync is a US-headquartered "domestic concern" and/or issuer), plus the **Brazilian Clean Company Act** (Law 12,846/2013) | **Criminal liability** for the company and individuals (FCPA: up to USD 2M per violation for entities and up to 5 years' imprisonment per violation for individuals; fines can be higher under the Alternative Fines Act). **Civil/administrative**: SEC enforcement, Brazilian fines of 0.1%-20% of prior-year gross revenue under strict liability, debarment from public contracts, disgorgement. | **Intentional and potentially systemic.** Offering inducements to win government contracts is deliberate conduct. If it is sales-team practice rather than one rogue employee, it points to a control-environment and "tone at the top" failure. |
| **C. No centralised deletion-request process** | **GDPR Arts. 12 and 17** (one-month response; right to erasure). Parallel exposure under **CCPA/CPRA** s. 1798.105 and Brazil's **LGPD** Art. 18. | **Financial penalty**: up to EUR 20M or 4% of turnover (GDPR Art. 83(5)(b)); CCPA civil penalties per violation. **Administrative action** (orders to comply, audits). **Civil lawsuit** (class actions, which this scenario goes on to produce). | **Unintentional and systemic.** No one designed the failure, but it is process-wide, repeated and ongoing. Regulators treat a known, unremediated failure as negligence. |
| **D. Cannot prove financial reporting controls work** | **Sarbanes-Oxley Act** s. 302 (officer certification) and s. 404 (internal control over financial reporting), with s. 906 for criminal certification | **Administrative action** by the SEC; potential restatement, auditor qualification and loss of investor confidence. **Criminal liability** for officers who knowingly or wilfully certify inaccurate reports (s. 906: up to USD 1M / 10 years for knowing, USD 5M / 20 years for wilful). Merger due-diligence and valuation impact. | **Unintentional and systemic** (a control-design and documentation gap) unless evidence shows management knew and certified anyway, in which case it becomes intentional. |

## Task 1.2: Risk Assessment Matrix

**Method.** Score = Likelihood (1-5) x Impact (1-5). Bands: Low 1-4, Medium 5-9, High 10-16, Critical 17-25. Scores are **inherent** (before any remediation).

![5x5 Risk Matrix](../evidence/risk_matrix.png)

| Allegation | Likelihood | Impact | Score | Rating |
|---|---|---|---|---|
| A | Likely (4) | Catastrophic (5) | 20 | Critical |
| B | Possible (3) | Catastrophic (5) | 15 | High (escalated) |
| C | Almost Certain (5) | Major (4) | 20 | Critical |
| D | Possible (3) | Major (4) | 12 | High |

**Justification**

**A: Likely x Catastrophic.**

- *Likelihood:* post-*Schrems II*, regulators actively test transfer mechanisms, and a core product that stores EU client data in a US data centre with no valid mechanism is exactly their target. The company must assume discovery is probable.
- *Financial:* fine ceiling of 4% of worldwide turnover, plus customer credits and lost contracts.
- *Legal:* a suspension order would stop EU data flows and could stop service delivery in the EU.
- *Reputational:* EU enterprise customers are the platform's core market and would reassess GlobalSync as a processor.
- *Deal impact:* the pending European merger is directly exposed.

**B: Possible x Catastrophic.**

- *Likelihood:* the allegation is unverified and specific facts (who, how much, which contracts) are unknown. Possible is the honest rating until the audit tests it.
- *Impact:* criminal prosecution of the company and individuals, disgorgement, debarment from public contracts and monitor appointment.
- *Reputational:* bribery allegations are the most damaging category for a merger counterparty, and a conviction can block deals or licences.
- *Escalation rule:* a 15 sits in "High", but any Catastrophic-impact item involving criminal exposure is escalated to Critical handling, so it is investigated under legal privilege from day one.

**C: Almost Certain x Major.**

- *Likelihood:* the allegation says requests are ignored or lost routinely, so the event is already occurring. Almost Certain.
- *Impact:* Major rather than Catastrophic, because each individual failure is modest, but the volume creates regulatory fines, class-action exposure and evidence of systemic non-compliance.
- *Financial and legal:* GDPR tier-2 fines, CCPA penalties and litigation cost.
- *Reputational:* ignored deletion requests are easy for the press and plaintiffs to understand.

**D: Possible x Major.**

- *Likelihood:* "cannot prove" is a documentation and testing gap. It does not necessarily mean the controls are failing, so Possible.
- *Impact:* an adverse ICFR conclusion, restatement risk and auditor concerns would hit valuation and the merger's due diligence.
- *Financial:* financial and reputational impact is serious, but typically less immediate than A, B or C.

---

# Part 2: The Compliance Audit Deep Dive

## Task 2.1: Scoping the Audit

**Audit title:** Targeted Compliance Audit - Cross-Border Data Transfers, DSR Handling, Anti-Corruption Controls and ICFR.

**Objectives**

1. Determine whether EU personal data is transferred to and processed in the US under a valid GDPR transfer mechanism.
2. Determine whether a documented, owned and effective process exists for handling data subject requests, and quantify the failure rate.
3. Determine whether Brazil sales practices breach anti-corruption law and whether anti-bribery controls exist and operate.
4. Determine whether internal controls over financial reporting are designed and operating effectively, and whether they can be evidenced.
5. Produce root causes, risk-rated findings and a corrective action plan the Board can act on before the merger.

**In-scope business units, processes and data flows**

| Area | Business units / functions | Processes and data flows examined |
|---|---|---|
| A. Transfers | Cloud Engineering / Infrastructure, Legal and Privacy, Customer Success and Support, Procurement (sub-processors) | EU tenant data path from EU customer, to EU edge or storage, to the US data centre; backups and replication; US-based support and engineering access; intra-group and sub-processor transfers |
| B. Anti-bribery | Brazil Sales, Brazil Legal/Compliance, Finance (expense and payment approvals), Government Contracts team | Government tender process, use of agents, distributors and consultants, gifts and hospitality, commission and discount approvals, payment records |
| C. DSRs | Privacy Office, Customer Support, Product and Engineering, IT (data stores and backups), Marketing (CRM) | Request intake channels, identity verification, routing, deletion across production, backup, analytics and third-party systems, response to the requester |
| D. Financial controls | Finance and Accounting, Internal Audit, IT General Controls, Revenue Operations | Revenue recognition, close process, journal entries, access to financial systems, change management, management's control testing evidence |

**Out of scope (this phase):** product security testing, HR processes unrelated to the allegations, and jurisdictions other than the US, EU and Brazil.

**Period:** the last 24 months, with a focus on the most recent 12.

**Key audit questions**

- *A.* Where is each category of EU personal data stored, accessed and backed up? Which legal mechanism covers each transfer? Are the mechanisms executed, current and supported by a transfer impact assessment?
- *B.* Who are the third parties and individuals involved in Brazilian government contracts? Are there payments, discounts or "incentives" without a legitimate business rationale? Are due diligence, approvals and anti-bribery training in place and followed?
- *C.* Is there a documented DSR procedure with a named owner and SLA? How many requests were received, and how many were completed within one month (GDPR) and 45 days (CCPA)? Where does deleted data remain?
- *D.* Which key financial controls exist? Are they documented, tested and evidenced? Where are the deficiencies, and do any rise to a significant deficiency or material weakness?
- *All.* Who knew what, and when? What do the board and executive records show?

**Governance of the audit:** because Allegation B involves possible crime, it is run under the direction of external counsel to preserve legal privilege, with a defined reporting line to the Audit Committee, not to management.

## Task 2.2: Evidence-Gathering Plan (Allegation A)

**Document review: first three documents requested**

1. **Record of Processing Activities (GDPR Art. 30) and data-flow map.** This shows what EU data is processed, where it goes and who receives it. Without it, no transfer can be tested.
2. **Executed transfer instruments and supporting assessments.** These are the Standard Contractual Clauses (the correct module, with completed annexes), any Binding Corporate Rules, the company's EU-US Data Privacy Framework certification status (if any), and the Transfer Impact Assessments. They show whether a mechanism exists on paper.
3. **Customer Data Processing Agreements and the sub-processor list**, with the intra-group data transfer agreement and cloud hosting contracts. These show what GlobalSync promised customers about data location and onward transfers, and whether those promises are being kept.

**Interviews: three roles, two key questions each**

| Role | Question 1 | Question 2 |
|---|---|---|
| **Data Protection Officer / Head of Privacy** | Which transfer mechanism does the company rely on for EU-to-US transfers, and who approved it and when? | Has a transfer impact assessment been completed, and was any customer or regulator query on transfers ever raised? |
| **Head of Cloud Infrastructure / Data Engineering** | Where are EU tenant data, logs and backups physically stored, and can any of it replicate or fail over to the US region? | Which US-based teams or systems can access EU tenant data, and how is that access logged and approved? |
| **Head of Sales Contracts / Legal Counsel (customer contracts)** | What data-location and transfer commitments do we make to EU customers in contracts and DPAs? | Have any EU customers requested data residency or raised transfer concerns, and how were they answered? |

**Testing: control test to verify the transfer mechanism**

*Objective:* confirm that every EU-to-US transfer in operation is covered by a valid, executed mechanism, and that the actual data flow matches the documented one.

*Procedure*

1. From the customer master list, select a **risk-based sample** of EU customer tenants (for example 25, stratified by size and by region, plus all top-10 customers by revenue).
2. For each tenant, **trace the actual data flow**: inspect cloud configuration (storage region, replication and backup settings), network flow logs and encryption-key location to establish whether EU data reaches the US.
3. For each tenant that does transfer data, **match it to a legal mechanism**: obtain the executed SCCs or DPA, check the signature date, check the correct module (controller-to-processor, processor-to-processor), and check that Annex I-III are complete and accurate.
4. **Re-perform a TIA review** for a sample: does it assess US surveillance law exposure and document supplementary measures (for example encryption with EU-held keys)?
5. Test **US support access**: sample 25 support or engineering access events to EU tenant data from the access logs and confirm each was approved, necessary and recorded.

*Pass criteria:* 100% of transfers map to a valid executed mechanism and a current TIA. Any transfer with no mechanism is a confirmed exception. Results are recorded in a working paper with the exception rate and evidence references.

## Task 2.3: Audit Finding - Data Subject Request (DSR) Failure

**Finding title:** No formal DSR process; 40% of sampled deletion requests not actioned.

**Condition (the fact).** GlobalSync has no formal, documented process for receiving, routing, fulfilling and recording data subject requests. Requests arrive through several uncoordinated channels (for example support tickets, email and sales contacts) with no central log, owner or deadline tracking. In the audit sample of deletion requests, **40% were never actioned**.

**Criteria (what should happen).**

- **GDPR Art. 17(1):** the data subject has the right to obtain erasure of personal data without undue delay where a ground in the Article applies.
- **GDPR Art. 12(3):** the controller must provide information on action taken without undue delay and in any event **within one month** of receipt of the request.
- **GDPR Art. 12(2) and Art. 24:** the controller must facilitate the exercise of data subject rights and implement appropriate measures to demonstrate compliance.
- **CCPA/CPRA, Cal. Civ. Code s. 1798.105:** a business must delete a consumer's personal information on a verifiable request and direct service providers to do the same, with a response within 45 days (s. 1798.130).
- **LGPD Art. 18:** Brazilian data subjects can request deletion of personal data processed with their consent.

**Cause (root cause analysis).**

1. **No process ownership:** DSRs were never assigned to a named function or role, and no privacy office capacity was built during rapid growth.
2. **No central intake or tracking:** no ticketing workflow, no SLA clock and no audit trail, so requests are lost between teams.
3. **Technical gaps:** no data inventory or deletion tooling across production, backups, analytics and sub-processors, so staff cannot confirm deletion is complete even when they want to.
4. **Training and awareness gaps:** front-line staff do not recognise a DSR when they receive one.
5. **Governance gap:** no management reporting or KPI on DSRs, so leadership never saw the failure. This is a control-environment weakness, not a one-off error.

**Effect (impact and risk).**

- *Legal and regulatory:* continuing breaches of GDPR Arts. 12 and 17, exposing the company to fines of up to EUR 20M or 4% of worldwide turnover (Art. 83(5)(b)), corrective orders and audits; CCPA/CPRA enforcement; LGPD sanctions.
- *Financial:* penalties, litigation and settlement cost (a class action has already been filed), and remediation cost, which rises if data has been lost or copied into further systems.
- *Reputational:* ignored deletion requests are easy to explain to the press and to regulators, and they undermine trust in a platform that sells itself on handling business data.
- *Transactional:* an open, systemic finding weakens the company's position in merger due diligence.

**Risk rating: CRITICAL.** The failure is confirmed, not hypothetical. It is systemic (affecting 40% of a sample, with no process behind it), ongoing, spans several jurisdictions, and has already triggered regulator interest and litigation. Likelihood is Almost Certain and impact is Major, giving a score of 20.

**Management action required:** approve the Corrective Action Plan in Part 4 and clear the backlog of ignored requests as an immediate priority.

---

# Part 3: Navigating the Legal and Regulatory Maze

## Task 3.1: The Regulator Knocks (CNIL)

**Question 1: What legal mechanisms exist for EU-US transfers post-*Schrems II*, which is most robust, and what must GlobalSync do?**

In *Schrems II* (July 2020) the CJEU invalidated the EU-US Privacy Shield and confirmed that Standard Contractual Clauses remain valid only if the exporter checks, case by case, that the destination country's law gives essentially equivalent protection, and adds supplementary measures where it does not.

The mechanisms available under GDPR Chapter V are:

| Mechanism | Basis | Comment |
|---|---|---|
| **Adequacy decision** | Art. 45; for the US, the **EU-US Data Privacy Framework (DPF)** adequacy decision of 10 July 2023 | Covers only US organisations that self-certify under the DPF. No further transfer tool is needed for those flows. |
| **Standard Contractual Clauses (SCCs)** | Art. 46(2)(c), Commission Decision (EU) 2021/914 | Widely used. Requires a Transfer Impact Assessment and supplementary measures where needed. |
| **Binding Corporate Rules (BCRs)** | Art. 47 | Strong for intra-group transfers, but approval by a supervisory authority takes a long time. |
| **Derogations** | Art. 49 (for example explicit consent, contract necessity) | Narrow, for occasional transfers. Not suitable for systematic, large-scale platform processing. |

**Most robust option.** For a multinational cloud platform moving data systematically, the most robust position is **layered**:

- **Primary: SCCs (the correct modules) with a documented TIA and technical supplementary measures** (strong encryption with EU-held keys, access controls, data minimisation, EU data residency where feasible). This works irrespective of any change in DPF status.
- **Additional: DPF self-certification** as a second legal basis, which simplifies compliance while it stands. Note that the General Court dismissed a challenge to the DPF on 3 September 2025 (*Latombe v Commission*, T-553/23), but an appeal to the Court of Justice was filed. Given that the CJEU struck down both Safe Harbour and Privacy Shield, GlobalSync should not rely on the DPF alone. **Check the current status of that appeal before relying on this statement.**
- **Longer term: BCRs** for intra-group flows, and EU data residency options for customers who want them.

**What GlobalSync must do to implement it**

1. Complete a **data-mapping exercise** to identify every EU-US flow (the audit in Part 2 feeds this).
2. **Execute the correct SCC module** with each customer, sub-processor and group entity that needs one, with completed annexes.
3. Perform and document a **Transfer Impact Assessment** for the US, reviewing US surveillance law (for example FISA s. 702, EO 12333 and the safeguards of EO 14086) against the actual data and recipients.
4. Implement **supplementary technical measures**, for example encryption in transit and at rest with keys controlled in the EU, and pseudonymisation.
5. Update the **Records of Processing, privacy notices and customer DPAs**, assign ownership and review annually or when the legal position changes.
6. **Respond to CNIL promptly and honestly**: give an accurate account of the position, explain the remediation plan with dates, and avoid asserting a mechanism that the audit has not confirmed. Brief external EU counsel and consider engaging the lead supervisory authority under the one-stop-shop where applicable.

**Question 2: Maximum potential fine.**

Transfers in breach of Arts. 44-49 fall in the higher tier of GDPR fines: **up to EUR 20 million or 4% of the undertaking's total worldwide annual turnover of the preceding financial year, whichever is higher** (Art. 83(5)(c)). "Undertaking" is read as the whole corporate group, so GlobalSync's global turnover, not just EU revenue, sets the cap. The CNIL can also order suspension of the data flows (Art. 58(2)(j)) and impose a ban on processing, which may be more damaging than the fine itself. Fine amounts depend on the Art. 83(2) factors (nature, gravity, duration, intent or negligence, cooperation and remediation).

## Task 3.2: The Lawsuit (California)

**Question 1: Which California law, and which consumer right?**

The suit falls under the **California Consumer Privacy Act of 2018, as amended by the California Privacy Rights Act of 2020 (CCPA/CPRA)**, Cal. Civ. Code s. 1798.100 and following. The consumer right allegedly violated is the **right to delete** personal information (s. 1798.105): a business must delete a consumer's personal information on a verifiable request and instruct its service providers and contractors to do the same.

*Important caveat for accuracy.* The CCPA's statutory private right of action (s. 1798.150) is limited to certain **data breaches** caused by a failure to maintain reasonable security. A failure to honour a deletion request is enforced by the **California Privacy Protection Agency and the Attorney General** (civil penalties per violation; the base amounts of USD 2,500 and USD 7,500 are adjusted periodically for inflation). So plaintiffs in a class action over ignored deletion requests will usually have to plead other causes of action, for example California's Unfair Competition Law (Bus. & Prof. Code s. 17200), breach of contract or the privacy policy, or negligence. The legal team should test the pleadings on that basis. The expected exam answer is the CCPA/CPRA right to delete, and the caveat shows how the case is likely to be argued.

**Question 2: Key difference in the private right of action, CCPA/CPRA versus GDPR.**

| | **CCPA/CPRA** | **GDPR** |
|---|---|---|
| Scope of private action | **Narrow**: only for certain data breaches (s. 1798.150); consumers cannot sue directly for most other violations | **Broad**: any person who suffered material or non-material damage from an infringement can claim compensation (Art. 82) |
| Damages | Statutory damages of USD 100-750 per consumer per incident (or actual damages, if greater), for breaches only | Compensation for proven damage, including distress. No fixed statutory amount |
| Other enforcement route | Mainly the CPPA and Attorney General | Supervisory authorities, plus representative actions by not-for-profit bodies (Art. 80 and the Representative Actions Directive) |

In short: the CCPA gives consumers a private right of action only for data breaches, while GDPR gives data subjects a general right to compensation for any infringement.

## Task 3.3: The Settlement Dilemma (DOJ and DPA)

**Question 1: What is a DPA and what are two key benefits?**

A **Deferred Prosecution Agreement** is a written agreement between a prosecutor (here the DOJ) and a company, filed with a court. The DOJ files criminal charges but agrees to **defer prosecution** for a set period (commonly 2-3 years) while the company meets agreed conditions. If it complies, the charges are dismissed. If it breaches the terms, the DOJ can prosecute.

**Key benefits to GlobalSync**

1. **It avoids a criminal conviction.** A conviction can lead to debarment from government contracts, loss of licences and regulatory permissions, and collateral consequences in other jurisdictions. It would also be a serious obstacle to the pending merger.
2. **It usually brings a reduced penalty and more certainty.** Cooperation and remediation credit lowers the fine compared with a trial outcome, and the company avoids the cost, time and publicity of a contested prosecution and keeps control over the outcome.

**Question 2: One major obligation.**

GlobalSync will likely have to **implement and certify an enhanced anti-corruption compliance programme** (policies, due diligence on third parties, training, monitoring and testing), usually overseen by an **independent compliance monitor** who reports to the DOJ. Other typical obligations are paying a monetary penalty and disgorgement, **full cooperation** with the investigation, and periodic reporting.

*Recommendation:* the Board should authorise engagement with the DOJ through external counsel, preserve all relevant documents, consider voluntary self-disclosure and cooperation credit, and consider the Brazilian authorities' parallel interest (a leniency agreement route under the Clean Company Act).

---

# Part 4: The Strategic Roadmap and Board Presentation

## Task 4.1: Corrective Action Plan (CAP) for Allegation C - DSR Failure

**Target:** a documented, owned, tested DSR process that meets the GDPR one-month deadline and the CCPA 45-day deadline, with the backlog cleared.

| # | Action item | Owner | Target date | Metric for success |
|---|---|---|---|---|
| 1 | **Contain the backlog:** log and action all ignored deletion requests found so far; notify affected individuals; record outcomes | Privacy Office (DPO) with Customer Support lead | 28 Feb 2027 (30 days) | 100% of known backlog requests fulfilled or lawfully refused with a written reason |
| 2 | **Appoint an accountable owner and approve a DSR policy and procedure:** define request types, identity verification, SLAs (GDPR 1 month; CCPA 45 days), exemptions and escalation | Chief Compliance Officer; approval by General Counsel | 15 Mar 2027 (45 days) | Policy approved and published; owner named; RACI signed off |
| 3 | **Centralise intake and tracking:** one web form and mailbox, a ticketing workflow with an SLA clock, and a request log with audit trail | IT / Business Systems with the Privacy Office | 30 Apr 2027 (90 days) | 100% of requests logged centrally; zero requests outside the system in monthly sampling |
| 4 | **Build a data inventory and deletion capability** across production, backups, analytics, CRM and sub-processors, with sub-processor deletion instructions | Engineering and Data Platform with Procurement | 31 Jul 2027 (6 months) | Systems with in-scope personal data mapped (target 100%); deletion tested end-to-end on sample requests, with at least 95% verified complete |
| 5 | **Train staff** on recognising and routing DSRs (all customer-facing staff) and role-specific training for the DSR team | HR / Compliance Training with the Privacy Office | 31 Mar 2027 (60 days) | At least 95% completion; post-test pass rate of at least 90% |
| 6 | **Monitor and report:** monthly DSR KPI dashboard to the CCO and quarterly to the Audit Committee; Internal Audit retest | Compliance (CCO) and Internal Audit | First report 31 Mar 2027; retest 31 Oct 2027 | At least 98% of requests closed within statutory deadlines for three consecutive months; retest finds the finding closed |

**Closure criteria:** Internal Audit retest confirms process design and operating effectiveness; no overdue requests; backlog at zero.

## Task 4.2: Tone at the Top - Opening Statement to the Board

> "Members of the Board, I am here to report a serious problem and to propose that we treat it as the best strategic opportunity we have this year. Our whistleblower raised four issues, and our early audit work shows at least one is confirmed. These issues touch our EU customers, our Brazil operations, our financial reporting and our merger. We can treat compliance as a cost to be minimised, and risk fines that could reach four per cent of our worldwide turnover, criminal exposure for our people, and a deal that falls apart in due diligence. Or we can treat it as the foundation of trust on which a company that holds other businesses' data must be built. I am asking this Board to lead from the front: to fund the remediation plan, to give compliance a direct line to the Audit Committee, and to make clear to every employee that no contract, and no quarter's number, is worth breaking the law. A buyer, a regulator and a customer will each judge us by what we do in the next six months. If we act openly and decisively, we show our merger partner a company that can be trusted with their future. That is why compliance is a strategic investment that protects our survival, and why I am asking for your commitment today."

---

# Bonus Challenge: The Future-Proofing Question

**Recommended trend: Continuous Auditing and Continuous Controls Monitoring (CCM), supported by automated privacy operations tooling.**

**Why it is a strategic investment for GlobalSync**

1. **It fits the root cause.** Every allegation here was a failure the company did not know about: untracked data flows, lost DSRs, controls it could not evidence. Point-in-time annual audits found these only because a whistleblower spoke up. Continuous monitoring (automated data-flow and configuration alerts, DSR SLA dashboards, control-effectiveness testing and payment red-flag analytics) would surface them in days, not years.
2. **It scales with a fast-growing business.** Manual compliance does not keep pace with growth. Automation lets a small compliance team cover many systems and jurisdictions.
3. **It produces the evidence regulators and buyers ask for.** Allegation D was precisely an inability to prove controls work. Continuous evidence collection supports SOX testing, GDPR accountability (Art. 5(2)) and merger due diligence.
4. **It makes the merger easier.** Real-time compliance reporting gives the acquirer confidence in the company's risk position.

*Runner-up:* Privacy-Enhancing Technologies (for example encryption with customer-held keys and confidential computing) to reduce transfer risk directly, and AI governance as GlobalSync adds AI features to its platform.

---

# Appendix: Sources and Notes

- GDPR (Regulation (EU) 2016/679): Arts. 5, 12, 17, 24, 30, 44-49, 58, 80, 82, 83.
- CJEU, Case C-311/18, *Data Protection Commissioner v Facebook Ireland and Schrems* (*Schrems II*), 16 July 2020.
- Commission Implementing Decision (EU) 2023/1795 of 10 July 2023 (EU-US Data Privacy Framework adequacy decision).
- General Court, Case T-553/23, *Latombe v Commission*, judgment of 3 September 2025; appeal to the Court of Justice pending at the time of writing. Verify status before relying on it.
- Commission Implementing Decision (EU) 2021/914 (Standard Contractual Clauses).
- Foreign Corrupt Practices Act, 15 U.S.C. ss. 78dd-1 et seq.; Brazil Law 12,846/2013 (Clean Company Act); Brazil Law 13,709/2018 (LGPD).
- Sarbanes-Oxley Act of 2002, ss. 302, 404, 906.
- California Consumer Privacy Act (Cal. Civ. Code s. 1798.100 et seq.) as amended by the CPRA.
- Penalty figures and statutory amounts are as understood at the time of writing and are adjusted periodically. Confirm with counsel before external use.
- This report is a training exercise for the GRC104 course. It is not legal advice.
