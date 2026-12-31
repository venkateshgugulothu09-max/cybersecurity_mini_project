# Submission checklist

## Report

- [ ] Replace name, batch, date, target IP, subnet, and tool versions.
- [ ] Replace every `[FILL IN]` with facts from your authorized lab.
- [ ] Remove example findings your evidence does not support.
- [ ] Include five evidence-backed findings with fixes, including two challenge services.
- [ ] Check every CVE/CVSS version/score against NVD; explain any no-CVE rating.
- [ ] Export `report/REPORT.md` to a 5–8 page PDF at `report/YourName_MiniProject.pdf`.

## Evidence and packaging

- [ ] Add six genuine screenshots: `evidence/S1.png` ... `evidence/S6.png`.
- [ ] Add original text outputs from your own project folder to `evidence/`.
- [ ] Ensure screenshots show the command/result and lab target IP; no credentials.
- [ ] Shut down both VMs; Metasploitable remains Host-only, never Bridged.
- [ ] Create `YourName_MiniProject.zip` with the PDF, screenshots, and `.txt` outputs.
- [ ] Confirm the ZIP opens and report is readable before uploading to GitHub.
- [ ] Be ready to answer the six viva questions in the report.

## Viva questions

1. How does passive reconnaissance differ from active scanning?
2. What are a vulnerability, threat, and risk?
3. Why can an all-port scan find services missed by a quick scan?
4. What does `-sV` add to a scan?
5. What is a false negative? Explain the Samba example carefully.
6. What would you fix first, and why?
