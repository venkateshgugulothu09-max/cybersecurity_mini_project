# Cybersecurity Mini Project: Security Assessment

**Student:** [FILL IN]  
**Batch:** [FILL IN]  
**Submission date:** [FILL IN]  
**Trainer:** Bhanu Prakash  
**Assessment target:** Metasploitable 2 (local VirtualBox Host-only lab)  
**Target IP/subnet:** [FILL IN FROM YOUR LAB]

> **Evidence status:** This is a report draft. Service examples below come from the EWB guide's trainer example, not the student's computer. Replace them with actual outputs/screenshots before submission. Delete unsupported findings. Never present guide examples as your own test results.

## 1. Executive summary

This project assesses a deliberately vulnerable Metasploitable 2 server in an isolated VirtualBox Host-only network. The work follows three stages: passive public-record research, authorized host/service discovery inside the lab, and non-exploitative vulnerability analysis. The guide's trainer example lists legacy FTP, SSH, Telnet, web, SMB, and database services; these are expected clues, not confirmed results for this submission. My evidence is recorded in the attached Nmap text output and screenshots [FILL IN FILE NAMES]. The highest-priority confirmed issue is [FILL IN], because [FILL IN IMPACT AND EVIDENCE]. I did not scan public systems or exploit the target. Recommended remediation focuses on removing unsupported software, disabling unnecessary services, restricting access, and validating fixes with a follow-up scan.

## 2. Scope, authorization, and safety

**In scope:** One Metasploitable 2 VM controlled for this exercise, attached only to the local Host-only network; passive DNS/WHOIS/certificate-transparency research for `nmap.org` as the guide instructs.

**Out of scope:** Public websites and their IPs, campus Wi-Fi, home routers, other people's devices, brute force, credential guessing, exploitation, persistence, and denial-of-service. No `nmap.org` recon result is treated as a finding on the lab target.

**Lab details:** VirtualBox version [FILL IN]; Kali/Parrot version [FILL IN]; target IP [FILL IN]; Host-only subnet [FILL IN]; test date/time [FILL IN]. Metasploitable's adapter was Host-only and not Bridged/NAT [S1 evidence]. Both VMs were shut down after evidence collection [FILL IN].

## 3. Method and tools

1. Confirmed VM network isolation and recorded the lab subnet.
2. Collected passive WHOIS, DNS, search-engine, and certificate-transparency facts for `nmap.org`; did not scan that domain.
3. Discovered hosts only within the confirmed Host-only subnet, then scanned the confirmed target for common ports, all TCP ports, and service/version information.
4. Used safe enumeration for FTP/SMB/web and researched observed versions and candidate CVEs. No exploit or brute-force attempt was performed.
5. Mapped evidence to impact, severity, and remediation. A version match alone does not prove the vulnerable build/configuration is present.

Tools: `whois`, `dig`, `nslookup`, Nmap [FILL IN VERSION], `whatweb` [if used], browser/NVD research, Python 3 [if used for the offline parser]. Record exact versions and commands in attached `.txt` files.

## 4. Passive reconnaissance: nmap.org

Lookup date/time: [FILL IN]  
Evidence files: `whois.txt`, `dns_a.txt`, `dns_mx.txt`, `dns_ns.txt`, `dns_txt.txt`, `nslookup.txt`, and [certificate/search source].

| Fact observed | Source/evidence | How it could be misused (risk, not proof of compromise) |
|---|---|---|
| [FILL IN WHOIS registrar/date fact] | [FILL IN] | Helps map administrative lifecycle or a likely renewal/ownership transition. |
| [FILL IN DNS A / MX fact] | [FILL IN] | Reveals public infrastructure and mail providers for an asset map or misconfiguration research. |
| [FILL IN NS/TXT fact] | [FILL IN] | Exposes DNS provider and published email/security policy details. |
| [FILL IN certificate subdomain] | [FILL IN] | Adds a hostname to an asset map; certificate issuance does not mean the host is vulnerable. |

## 5. Host discovery and service inventory

Discovery: `sudo nmap -sn [LAB_SUBNET] -oN discovery.txt`  
Confirmed target: [FILL IN IP, and how you distinguished it from Kali/DHCP]  
Quick scan: [FILL IN command/file]  
All-port scan: [FILL IN command/file]  
Service/version scan: [FILL IN command/file]

| Port/protocol | Observed service/version | Evidence file | Notes |
|---|---|---|---|
| [FILL IN] | [FILL IN] | [FILL IN] | Only ports actually observed. |
| [FILL IN] | [FILL IN] | [FILL IN] | An open port is not automatically a vulnerability. |
| [FILL IN] | [FILL IN] | [FILL IN] | Compare quick and all-port results. |

The guide's sample run reports FTP 21 (`vsftpd 2.3.4`), SSH 22 (`OpenSSH 4.7p1`), Telnet 23, SMTP 25, HTTP 80 (`Apache 2.2.8`), SMB 139/445 (Samba 3.0.20-Debian), and MySQL 3306. **These are expected sample values only.** Replace this paragraph with your own observed scan results.

## 6. Findings and remediation

The entries below are candidate rows based on the guide's trainer example. Include only findings supported by your evidence. Verify exact affected version/configuration and current NVD score before finalizing.

### F1 — Candidate: legacy vsftpd 2.3.4 backdoor

- **Affected asset:** [FILL IN target IP:21/tcp only if observed]
- **Evidence:** [FILL IN `versions.txt`/`ftp_anon.txt` and S5 screenshot]
- **CVE/severity:** CVE-2011-2523; NVD lists CVSS 3.1 9.8 Critical for affected vsftpd 2.3.4 downloads. A banner match is a lead, not proof of the specific compromised build. Do not trigger or validate the backdoor.
- **Impact:** If the affected build is present, the documented backdoor could provide a remote shell, threatening confidentiality, integrity, and availability.
- **Fix:** Remove the legacy build; install a supported package from a trusted source, or disable FTP and use SFTP. Restrict inbound access and verify the replacement version.

### F2 — Candidate: Samba 3.0.20 and CVE-2007-2447

- **Affected asset:** [FILL IN target IP:139/445 only if observed]
- **Evidence:** [FILL IN `smb_os.txt`/`smb_vuln.txt` and S4]
- **CVE/severity:** CVE-2007-2447; NVD displays CVSS v2 base score 6.0 (Medium). The description includes configuration/access conditions; do not infer exposure from a version alone.
- **Impact:** Under the vulnerable configuration, crafted MS-RPC inputs may permit command execution; applicable access conditions matter.
- **Fix:** Upgrade to supported Samba, disable/repair vulnerable configuration, restrict SMB to required hosts, and validate configuration after upgrade.
- **Analysis note:** The guide flags a possible scanner false negative. A scanner not reporting a CVE is not proof of safety; manually verify version/configuration.

### F3 — Candidate challenge: Telnet is unencrypted

- **Affected asset:** [FILL IN target IP:23/tcp only if observed]
- **Evidence:** [FILL IN Nmap result and screenshot]
- **CVE/severity:** No CVE asserted. [FILL IN score, rationale, and CVSS version if you assign one.]
- **Impact:** Network observers on a path may read Telnet session data, including credentials.
- **Fix:** Disable Telnet and use SSH; firewall port 23; rotate credentials if a real exposed Telnet service was used.

### F4 — Candidate challenge: one additional service you investigated

- **Service:** [CHOOSE one actually investigated: NFS 2049, MySQL 3306, VNC 5900, IRC 6667, or another guide challenge]
- **Affected asset/evidence:** [FILL IN port, result file, screenshot, exact observation]
- **CVE/severity:** [FILL IN after version/configuration research; otherwise state no CVE confirmed and justify the risk rating]
- **Impact:** [FILL IN observed exposure; do not overstate]
- **Fix:** [FILL IN service-specific least-privilege fix, disable if unnecessary, restrict network access, upgrade if outdated]

### F5 — Candidate: anonymous FTP access

- **Affected asset:** [FILL IN target IP:21/tcp only if `ftp-anon` confirms]
- **Evidence:** [FILL IN exact listing/permission from `ftp_anon.txt` and screenshot]
- **CVE/severity:** No CVE asserted. [FILL IN rating and reason, considering whether write access exists.]
- **Impact:** Anonymous read access can expose files; anonymous write access can allow unauthorized content placement. State only what your evidence shows.
- **Fix:** Disable anonymous access unless needed; if needed, restrict to a read-only isolated directory; remove secrets and restrict port 21.

### Optional finding — unsupported Apache/PHP

Include only if your scan shows the version and you verify relevant CVEs/configuration. A legacy banner alone is not a specific exploitable flaw. Evidence [FILL IN]; CVE/CVSS [FILL IN from NVD]; impact [FILL IN]; fix by upgrading to supported Apache/PHP and removing unused modules.

## 7. Priority plan

| Priority | Finding | Why now | Action |
|---|---|---|---|
| 1 | [FILL IN highest confirmed risk] | [FILL IN evidence and impact] | [FILL IN immediate containment/fix] |
| 2 | [FILL IN] | [FILL IN] | [FILL IN] |
| 3 | [FILL IN] | [FILL IN] | [FILL IN] |

Prioritize confirmed, remotely reachable, high-impact weaknesses. Remove unneeded services, upgrade unsupported software, restrict access with a firewall, then rescan the lab to confirm remediation. Severity is not a substitute for asset context.

## 8. Conclusion and learning

This assessment showed how passive reconnaissance differs from active scanning, how an all-port scan can find services missed by a common-port scan, and why version results need manual verification. One problem I solved was [FILL IN a real lab issue and your fix]. One limitation was [FILL IN]. The most important fix is [FILL IN] because [FILL IN]. I stayed within the authorized isolated lab and did not exploit the target.

## Appendix A — Evidence index

| Artifact | Description |
|---|---|
| S1.png | [FILL IN] |
| S2.png | [FILL IN] |
| S3.png | [FILL IN] |
| S4.png | [FILL IN] |
| S5.png | [FILL IN; safe FTP enumeration only] |
| S6.png | [FILL IN] |
| `*.txt` | Original command outputs in `evidence/` |

## Appendix B — Viva preparation

1. **Passive vs active reconnaissance:** passive work reads existing public records without directly probing the target; active scanning sends packets to the authorized target and may be logged or disruptive.
2. **Vulnerability/threat/risk:** a vulnerability is a weakness; a threat is a potential cause of harm; risk combines likelihood and impact in context.
3. **All-port vs quick scan:** a quick scan checks selected common ports; `-p-` checks all TCP ports and can reveal less common services.
4. **`-sV`:** probes open ports to estimate service/version, guiding patch/CVE research; banners can be incomplete or misleading.
5. **False negative:** a real weakness exists but a tool fails to report it. The guide's Samba example says the scanner did not report a known candidate; verify version/configuration manually.
6. **First fix:** identify the highest-impact confirmed finding, explain reachability/evidence, then give a specific safe remediation. Do not claim a finding based only on an expected sample.
