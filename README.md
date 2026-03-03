# SSH Brute Force Detection in Splunk 🔐

## Overview
This project detects SSH brute force attacks using Splunk. 
It analyzes SSH authentication logs to identify malicious IPs, 
attack patterns, and compromised accounts.

## Tools Used
- Splunk Enterprise (Free License)
- Python 3
- Linux SSH Auth Logs (simulated)

## Project Structure
ssh-bruteforce-detection-splunk/
├── logs/ # Sample SSH auth logs
├── scripts/ # Log generation script
├── splunk_queries/ # SPL detection queries
├── dashboard/ # Splunk dashboard XML
└── screenshots/ # Dashboard screenshots

## Detection Queries
| Query | Purpose |
|-------|---------|
| failed_logins.spl | Find all failed login attempts |
| brute_force_detection.spl | Flag IPs with 10+ failures in 5 mins |
| compromised_accounts.spl | Detect successful login after failures |

## How to Use
1. Install Splunk Enterprise
2. Create index named `ssh_logs`
3. Upload `logs/ssh_auth.log` with source type `linux_secure`
4. Run queries from `splunk_queries/` folder
5. Import `dashboard/ssh_monitor.xml` into Splunk

## Key Findings
- Detected **250+ brute force attempts** from `45.33.32.156`
- Attacker tried multiple usernames: root, admin, ubuntu
- Successfully identified compromised account after brute force

## Screenshots
![Dashboard](screenshots/dashboard.png)