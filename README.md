# Wazuh-SIEM-Threat-Detection-and-Automated-Response
This project demonstrates the deployment of a Security Information and Event Management (SIEM) platform using Wazuh.

The objective is to build a centralized security monitoring environment capable of collecting endpoint logs, detecting suspicious activities, generating security alerts, and notifying administrators through Telegram.

The project also implements Wazuh Active Response to automatically block suspicious IP addresses using firewall rules.

Project status: Implementation and testing in progress.

Objectives

Deploy a centralized Wazuh SIEM platform.

Install and connect Ubuntu endpoint agents.

Monitor SSH authentication activities.

Detect suspicious login attempts and brute-force activity.

Generate security alerts through Wazuh.

Integrate Telegram for real-time notifications.

Implement automated IP blocking using Wazuh Active Response.

Validate detection and response through controlled security testing.

Architecture

The project consists of the following components:

Component

Description

Wazuh Manager

Centralized event processing and security analysis

Wazuh Indexer

Stores and indexes security events

Wazuh Dashboard

Security monitoring and visualization

Ubuntu Agent

Collects endpoint security events

Telegram Bot

Sends security notifications

Firewall-drop

Performs automated IP blocking

Architecture Diagram

flowchart TD
    A[Testing Machine] -->|SSH Attempts| B[Ubuntu Agent]
    B -->|Authentication Logs| C[Wazuh Manager]
    C --> D[Detection Engine]
    D --> E[Security Alerts]
    E --> F[Telegram Notifications]
    D --> G[Active Response]
    G -->|Firewall Drop| B
    C --> H[Wazuh Indexer]
    H --> I[Wazuh Dashboard]

Infrastructure

Wazuh Manager

Operating System: Ubuntu 24.04.5 LTS

Wazuh Version: 4.14.11

Deployment: All-in-one installation

Components: Manager, Indexer, Dashboard and Filebeat

Dashboard: HTTPS, port 443

Wazuh Agent

Operating System: Ubuntu Linux

Hostname: ip-172-31-10-54

Private IP: 172.31.10.54

Agent ID: 001

Sensitive infrastructure information and credentials should be excluded from the public repository.

Implemented Features

1. Centralized Security Monitoring

Wazuh collects endpoint security events and forwards them to the centralized manager for analysis.

2. SSH Authentication Monitoring

The Ubuntu agent monitors authentication logs:

sudo tail -f /var/log/auth.log

3. SSH Brute-Force Detection

Wazuh analyzes SSH authentication events and generates security alerts.

Example detection rules observed during testing:

Rule ID

Description

5710

Attempt to log in using a non-existent user

5760

SSH authentication failed

5715

SSH authentication success

4. Telegram Notifications

A custom Telegram integration forwards selected Wazuh alerts to a Telegram chat.

Integration configuration is maintained in the Wazuh manager configuration.

Credentials and bot tokens are intentionally excluded.

5. Automated Incident Response

Wazuh Active Response uses the firewall-drop script to block suspicious source IP addresses.

The intended configuration uses a temporary firewall block with a 180-second timeout.

This feature will be marked operational after successful testing and verification.

Testing and Validation

The following tests are included:

SSH authentication failure simulation.

Wazuh alert generation.

Telegram notification validation.

Active Response execution.

Firewall DROP rule verification.

Automatic removal of temporary firewall blocks.

Repository Structure

Wazuh-SIEM-Project/
├── README.md
├── architecture/
├── installation/
├── configuration/
├── detection-rules/
├── testing/
├── screenshots/
├── scripts/
└── video/

Future Improvements

Detect additional authentication attacks.

Monitor suspicious privilege escalation.

Implement file integrity monitoring investigations.

Add malware detection use cases.

Create additional automated response workflows.

Expand endpoint monitoring to Windows systems.

Disclaimer

This project is developed for educational purposes and authorized security testing only.

All simulated attacks are performed against infrastructure controlled by the project owner.

Author

Cybersecurity | Security Operations | SIEM | Threat Detection | Incident Response
