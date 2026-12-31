# Lab workflow (guide-aligned)

## 1. Isolate the practice target

Use a local VirtualBox lab with Kali (or Parrot) and Metasploitable 2. Connect both VMs to the same Host-only network. Kali may use Adapter 2 NAT for the guide's passive-recon phase. Keep the target's second adapter disabled. Never put Metasploitable on Bridged or NAT. Shut down both VMs at the end.

## 2. Passive reconnaissance: public records only

The guide uses `nmap.org` only for public-record lookups. Do not scan it.

```bash
mkdir -p ~/miniproject && cd ~/miniproject
whois nmap.org | tee whois.txt
dig nmap.org A +short | tee dns_a.txt
dig nmap.org MX +short | tee dns_mx.txt
dig nmap.org NS +short | tee dns_ns.txt
dig nmap.org TXT +short | tee dns_txt.txt
nslookup nmap.org | tee nslookup.txt
```

Search-engine and certificate-transparency lookups may reveal subdomains. Record date and source. These public lookups are not evidence about the lab VM.

## 3. Active checks: authorized Host-only target only

On Metasploitable, identify its Host-only IP with `ifconfig`. On Kali, identify the Host-only subnet with `ip -br a`. Use the address you observed, not the guide's sample address.

```bash
export TARGET=192.168.56.X   # replace X with your confirmed VM address
ping -c 4 "$TARGET" | tee ping.txt
sudo nmap -sn 192.168.56.0/24 -oN discovery.txt
nmap "$TARGET" -oN quick.txt
sudo nmap -sS -p- "$TARGET" -oN allports.txt
sudo nmap -sV -O -p 21,22,23,25,80,139,445,3306 "$TARGET" -oN versions.txt
sudo nmap -sC -sV -p 21,22,80,445 "$TARGET" -oN scripts.txt
nmap --script ftp-anon -p 21 "$TARGET" -oN ftp_anon.txt
nmap --script smb-os-discovery -p 445 "$TARGET" -oN smb_os.txt
```

Before each command, confirm `$TARGET` is the Metasploitable Host-only address. Stop if it reaches any other network. Change the `/24` subnet if your lab uses a different subnet. Do not blindly copy the sample IP.

This scaffold does not ask you to run exploit/backdoor validation or brute-force scripts. Use version banners, safe enumeration, and authoritative CVE references; label a version match as a candidate until applicability is verified. Never run an exploit.

## 4. Evidence capture

Capture screenshots directly from your VM/terminal. Show command and result, with the lab target IP visible. Save genuine screenshots in `evidence/`:

| Name | Suggested content |
|---|---|
| S1.png | VM network setup and Kali Host-only address |
| S2.png | Passive recon commands/results for `nmap.org` |
| S3.png | Quick Nmap scan against your lab target |
| S4.png | Service/version enumeration against your lab target |
| S5.png | FTP anonymous enumeration (do not trigger a backdoor) |
| S6.png | Web/service enumeration or one challenge service |

Do not create synthetic screenshots or edit results to look successful.

## 5. Analysis and cleanup

Research each observed version/CVE in NVD. Record CVSS version, score, evidence, impact, and remediation. A scanner's lack of an alert is not proof a service is safe. An open port alone is not automatically a vulnerability. Include at least two challenge findings only if you investigated them and have evidence. Shut down Metasploitable and Kali after copying evidence out.
