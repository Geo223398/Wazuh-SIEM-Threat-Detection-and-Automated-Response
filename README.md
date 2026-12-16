# 🛡️ Mini SOC Lab – Wazuh SIEM

\<p align="center">   \<img src="[https://img.shields.io/badge/Wazuh-4.14.11-blue?style=for-the-badge](https://img.shields.io/badge/Wazuh-4.14.11-blue?style=for-the-badge)" />   \<img src="[https://img.shields.io/badge/Ubuntu-24.04-orange?style=for-the-badge&logo=ubuntu](https://img.shields.io/badge/Ubuntu-24.04-orange?style=for-the-badge\&logo=ubuntu)" />   \<img src="[https://img.shields.io/badge/Python-3.x-yellow?style=for-the-badge&logo=python](https://img.shields.io/badge/Python-3.x-yellow?style=for-the-badge\&logo=python)" />   \<img src="[https://img.shields.io/badge/Telegram-Integration-blue?style=for-the-badge&logo=telegram](https://img.shields.io/badge/Telegram-Integration-blue?style=for-the-badge\&logo=telegram)" /> \</p>

## 📌 Project Overview

This project demonstrates the deployment of a Mini Security Operations Center (SOC) using Wazuh SIEM.

The objective is to centralize security monitoring, collect endpoint logs, detect suspicious activities, receive real-time security notifications through Telegram, and automate IP blocking using Wazuh Active Response.

## 🎯 Project Objectives

- Deploy Wazuh Manager, Indexer and Dashboard.
- Connect Linux and Windows endpoints.
- Monitor SSH authentication activities.
- Detect suspicious security events.
- Integrate Telegram for real-time security alerts.
- Configure automated firewall-based IP blocking.
- Investigate and monitor security events through the Wazuh Dashboard.

## 🏗️ Architecture

```text
          LINUX ENDPOINT
          Wazuh Agent
               |
               |
               v
       +------------------+
       |  WAZUH MANAGER   |
       |                  |
       |  Event Analysis  |
       |  Rule Detection  |
       +------------------+
               |
        +------+------+
        |             |
        v             v
   WAZUH INDEXER   TELEGRAM BOT
        |             |
        v             v
   WAZUH DASHBOARD  SECURITY ALERT
        |
        v
   THREAT HUNTING

   ACTIVE RESPONSE
   Firewall IP Blocking
```

## 🖥️ Lab Environment

| Component          | Configuration       |
| ------------------ | ------------------- |
| Operating System   | Ubuntu Server 24.04 |
| SIEM Platform      | Wazuh               |
| Wazuh Version      | 4.14.11             |
| Deployment         | All-in-One          |
| Endpoints          | Linux and Windows   |
| Alert Integration  | Telegram Bot        |
| Response Mechanism | Firewall Drop       |

## ⚙️ Installation

### 1. Update Ubuntu

```bash
sudo apt update
sudo apt upgrade -y
```

### 2. Install required utilities

```bash
sudo apt install -y curl wget unzip tar gzip jq vim git gnupg apt-transport-https python3
```

### 3. Create project directories

```bash
mkdir -p ~/SIEM-Project/{installation,logs,scripts,documentation}
```

### 4. Download Wazuh installation assistant

```bash
cd ~/SIEM-Project/installation

curl -fL -o wazuh-install.sh \
https://packages.wazuh.com/4.14/wazuh-install.sh
```

### 5. Install Wazuh

```bash
sudo bash ./wazuh-install.sh -a -v
```

### 6. Verify services

```bash
sudo systemctl status wazuh-manager
sudo systemctl status wazuh-indexer
sudo systemctl status wazuh-dashboard
```

### 7. Access Dashboard

```text
https://YOUR_SERVER_PUBLIC_IP
```

## 🔌 Endpoint Monitoring

Linux and Windows agents are enrolled using the deployment commands generated from the Wazuh Dashboard.

Verify registered agents:

```bash
sudo /var/ossec/bin/agent_control -l
```

Linux agent status:

```bash
sudo systemctl status wazuh-agent
```

## 🔍 SSH Authentication Monitoring

Configure Linux authentication log monitoring in the agent configuration.

File:

```text
/var/ossec/etc/ossec.conf
```

Configuration:

```xml
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/auth.log</location>
</localfile>
```

Restart agent:

```bash
sudo systemctl restart wazuh-agent
```

SSH authentication events can then be investigated through:

**Wazuh Dashboard → Threat Hunting → Events**

## 📲 Telegram Alert Integration

A custom Python integration was developed to forward Wazuh security alerts to a Telegram bot.

### Features

- Receives Wazuh JSON alert data.
- Extracts rule ID and description.
- Displays severity level.
- Extracts source IP when available.
- Includes agent information.
- Sends notifications to Telegram.

### Alert Configuration

```xml
<integration>
  <name>custom-telegram</name>
  <level>10</level>
  <alert_format>json</alert_format>
</integration>
```

Only alerts with severity level 10 or higher are selected by this configuration.

### Telegram Alert Example

```text
MINI SOC - SECURITY ALERT

Rule ID: 5710
Description: Example SSH authentication alert
Severity: 10
Source IP: 192.0.2.10
Agent: Linux-Test-Agent

STATUS: Pending analyst review
ACTION: No IP blocked by this notification
```

## 🚫 Active Response – IP Blocking

Wazuh Active Response is configured to execute the built-in firewall-drop command when the selected detection rule is triggered.

Example configuration:

```xml
<active-response>
  <disabled>no</disabled>
  <command>firewall-drop</command>
  <location>local</location>
  <rules_id>5710</rules_id>
  <timeout>300</timeout>
</active-response>
```

This provides a temporary firewall blocking mechanism for the selected test scenario.

The response must be independently verified; receiving a Telegram alert does not confirm that an IP was blocked.

## 🧪 Testing and Validation

The following activities are included in the lab validation:

- Wazuh service status verification.
- Endpoint agent enrollment.
- SSH authentication event monitoring.
- Telegram integration testing.
- Security alert notification testing.
- Active Response configuration testing.
- Firewall rule verification.

## 📸 Project Screenshots

Screenshots will be added here after testing.

| Screenshot      | Description                        |
| --------------- | ---------------------------------- |
| Dashboard       | Wazuh dashboard overview           |
| Agents          | Connected Linux and Windows agents |
| Threat Hunting  | Security event investigation       |
| Telegram        | Received security notification     |
| Active Response | Firewall response evidence         |

## 🎥 Project Demonstration

**Video demonstration:** Coming soon.

The demonstration will cover endpoint monitoring, SSH event detection, Telegram alert delivery and Active Response.

## 🔐 Security Considerations

- Credentials are stored outside the public repository.
- Telegram bot tokens must never be published.
- Wazuh API and Indexer ports should not be publicly exposed.
- Firewall rules should be restricted to trusted IP addresses.
- Active Response must be tested before production deployment.

## 📚 References

- [Wazuh Documentation](https://documentation.wazuh.com/current/)
- [Wazuh Installation Guide](https://documentation.wazuh.com/current/installation-guide/index.html)
- [Wazuh Active Response](https://documentation.wazuh.com/current/user-manual/capabilities/active-response/index.html)
- [Telegram Bot API](https://core.telegram.org/bots/api)

## 👨‍💻 Author

**Geo Babu**

Cybersecurity | Security Operations | SIEM | Wazuh

Hands-on cybersecurity project focused on SIEM deployment, endpoint monitoring, security alerting and automated response.
