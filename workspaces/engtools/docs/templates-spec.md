# EngTools 1.0 workbook layouts

Each section defines one standalone workbook. Each line is a worksheet followed by its columns in left to right order. Common Data holds part number, part name, revision, customer, supplier, prepared by and date. Rows 1–3 show title and linked metadata. Row 5 contains headers. Shaded cells from row 6 are inputs. Registers use 100 numbered slots. Dashboards summarize closure and overdue status. Printed forms use a compact area. Owners review these original layouts after v1.0 and changes enter v1.1.

## 01 Receiving
Receiving: Lot|PO|Material|Quantity|Inspected|Rejected|Decision|Inspector|Date
Lot checklist: Lot|Check|Requirement|Evidence|Result|Inspector
## 02 First Article
Accountability: Drawing zone|Characteristic|Unit|Nominal|Minus|Plus|Reading|Verdict|Evidence|Inspector
## 03 NCR
Register: ID|Opened|Lot|Nonconformity|Quantity|Disposition|Cost|Owner|Due|Status|Flag|Age days|Closed date
NCR form: NCR ID|Description|Requirement|Containment|Disposition|Approval|Verification
## 04 Complaint
Register: ID|Opened|Customer ref|Issue|Target hours|Response due|Response sent|Response flag|CAPA or 8D|Owner|Due|Status|Flag
## 05 Calibration
Register: ID|Gauge|Serial|Location|Last check|Interval months|Due|Owner|Status|Flag
History: Gauge|Date|As found|As left|Certificate|Result|Technician
## 06 Supplier
Scorecard: Supplier|Quality|Delivery|Responsiveness|Score|Grade|Review date
Approved suppliers: Supplier|Scope|Approval date|Expiry|Owner|Status
## 07 SCAR
Register: ID|Supplier|Issue|Issued|Containment|Owner|Due|Status|Flag|Effectiveness
Request form: SCAR ID|Supplier|Requirement|Observed gap|Containment due|Cause evidence|Permanent action|Effectiveness evidence|Approval
## 08 Audit
Register: ID|Area|Clause|Finding|Evidence|Action|Owner|Due|Status|Flag|Closure verification
Schedule: Area|Planned date|Auditor|Scope|Actual date|Status
Checklist: Process|Question|Evidence|Result|Finding ID
## 09 Documents
Register: ID|Document|Revision|Previous revision|Change|Effective date|Approved by|Owner|Due|Status|Flag
History: Document|Revision|Change|Author|Approval|Date
## 10 APQP
Phase checklist: Phase|Deliverable|Owner|Due|Status|Evidence
Timing plan: Activity|Start|Finish|Owner|Weeks
## 11 PPAP
Summary: Submission reason|Level|Part family|Manufacturing location|Decision|Reviewer|Date
Elements: Element|Required|Evidence|Owner|Status
Dimensional: Characteristic|Unit|Nominal|Minus|Plus|Reading|Verdict
Material tests: Material|Requirement|Method|Report|Reading|Result
Performance tests: Test|Requirement|Conditions|Report|Reading|Result
## 12 PFMEA
PFMEA: Process ID|Structure|Function|Characteristic|Effect|Mode|Cause|Prevention|Detection|S|O|D|AP|Optimization|Owner|Due|Status|Residual AP
## 13 Control Plan
Control Plan: Process ID|Characteristic|Unit|Nominal|Minus|Plus|Method|Gauge|Sample size|Frequency|Reaction|Owner
## 14 Quality Alert
Alert: Defect|Risk|Affected lots|Containment|Required check|Expiry|Defect photo|OK photo
Acknowledgment: Employee|Shift|Date|Signature|Trainer
## 15 Work Instruction
Steps: Step|Operation|Key point|Tool|Gauge|Quality checkpoint|Photo
Revision history: Revision|Change|Date|Author|Approved by
## 16 Inspection Check Sheet
Inspection: Characteristic|Unit|Nominal|Minus|Plus|Sample 1|Sample 2|Sample 3|Sample 4|Sample 5|Sample 6|Sample 7|Sample 8|Sample 9|Sample 10|Verdict
## 17 Five Why
Five Why: Problem|Why level|Cause|Evidence or reason|Status|Action|Owner
Three legs: Leg|Why level|Cause|Evidence or reason|Status|Action|Owner
## 18 Fishbone
Causes: 6M|Cause|Status|Evidence or reason|Owner
Action log: Cause|Action|Owner|Due|Status|Effectiveness
## 19 Eight D
Register: ID|Issue|Customer ref|Leader|Due|Status|Flag|Closure verification
Eight D: Discipline|Response|Cause|Evidence or reason|Status|Owner|Due|Verification
## 20 CAPA
Register: ID|Source|Issue|Root cause|Correction|Prevention|Owner|Due|Status|Flag|Effectiveness|Closed date
