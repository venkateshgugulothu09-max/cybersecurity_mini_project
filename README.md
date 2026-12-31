# EWB Cybersecurity Mini Project — Security Assessment

**Student:** Replace with your name  
**Batch:** Replace with your batch  
**Submission date:** Replace before exporting the report

This repository is a report and evidence scaffold for the EWB beginner/intermediate mini project. The guide's target is **Metasploitable 2 inside an isolated VirtualBox host-only lab**. It is deliberately vulnerable. Never scan a public website, campus network, home router, or device you do not own and have written permission to assess.

## Honest status

This repository does not contain VM output or screenshots. Findings in the report are **assessment hypotheses from the guide's trainer example**, not results observed on your machine. Replace marked fields with your own evidence and remove unsupported findings. Do not present guide examples as personal scan output.

## Guide deliverables

- A 5–8 page PDF report: cover, summary, scope/rules, method/tools, passive recon, port/service table, at least five evidence-backed findings (including two challenge services), priority, conclusion.
- Six genuine screenshots named `S1.png` through `S6.png`, with the command, result, and lab target IP visible.
- Original `.txt` output files from your own project folder.
- Shut down both VMs; keep Metasploitable on Host-only, never Bridged.
- Package as `YourName_MiniProject.zip`.

See [lab workflow](docs/LAB_WORKFLOW.md), [submission checklist](docs/SUBMISSION_CHECKLIST.md), and [report draft](report/REPORT.md).

## Layout

```text
evidence/                 Your real S1.png ... S6.png and scan outputs
docs/LAB_WORKFLOW.md      Guide-aligned steps and safe commands
docs/SUBMISSION_CHECKLIST.md
report/REPORT.md          Report source; replace [FILL IN] fields
tools/parse_nmap.py       Offline parser for saved Nmap -oN output
```

Run the offline helper on your saved scan output:

```bash
python tools/parse_nmap.py evidence/quick.txt
```

It never connects to a target, scans, exploits, or asserts that a service is vulnerable.

## Sources

- EWB Courses, *Cybersecurity Mini Project: Security Assessment — Student Guide* (user-provided PDF).
- NVD: [CVE-2011-2523](https://nvd.nist.gov/vuln/detail/cve-2011-2523) and [CVE-2007-2447](https://nvd.nist.gov/vuln/detail/cve-2007-2447). Verify current score and exact applicability before finalizing a finding.
