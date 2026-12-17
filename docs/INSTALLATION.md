
# ⚙️ Wazuh SIEM – Installation Guide

This document explains the installation and initial configuration of the Wazuh Mini SOC environment.

## 1. Lab Environment

| Component | Configuration |
|---|---|
| Operating System | Ubuntu Server 24.04 LTS |
| SIEM | Wazuh |
| Version | 4.14.11 |
| Deployment | All-in-One |
| Server Components | Manager, Indexer, Dashboard |
| Endpoints | Linux and Windows |
| Alert Integration | Telegram Bot |
| Response | Firewall Drop |

## 2. Prepare Ubuntu Server

Update the operating system:

```bash
sudo apt update
sudo apt upgrade -y
```

Install the required utilities:

```bash
sudo apt install -y curl wget unzip tar gzip jq vim git gnupg apt-transport-https python3
```

Check server resources:

```bash
nproc
uname -m
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
df -Th
```

## 3. Create Project Directories

```bash
mkdir -p ~/SIEM-Project/{installation,logs,scripts,documentation}
```

Verify:

```bash
tree ~/SIEM-Project
```

## 4. Download Wazuh Installation Assistant

```bash
cd ~/SIEM-Project/installation

curl -fL -o wazuh-install.sh \
https://packages.wazuh.com/4.14/wazuh-install.sh
```

Check the downloaded file:

```bash
ls -lh wazuh-install.sh
```

## 5. Install Wazuh All-in-One

Execute:

```bash
sudo bash ./wazuh-install.sh -a -v
```

The all-in-one installation deploys:

- Wazuh Manager
- Wazuh Indexer
- Wazuh Dashboard

**Important:** Save the generated administrator credentials securely. Never upload the generated password archive to GitHub.

## 6. Verify Wazuh Services

```bash
sudo systemctl status wazuh-manager --no-pager

sudo systemctl status wazuh-indexer --no-pager

sudo systemctl status wazuh-dashboard --no-pager
```

Check dashboard connectivity locally:

```bash
curl -k -I https://localhost:443
```

Access the dashboard:

```text
https://YOUR_SERVER_PUBLIC_IP
```

## 7. Configure Firewall Access

The following ports are used in this lab:

| Port | Protocol | Purpose |
|---|---|---|
| 443 | TCP | Dashboard HTTPS |
| 1514 | TCP | Agent communication |
| 1515 | TCP | Agent enrollment |
| 55000 | TCP | Wazuh API |
| 9200 | TCP | Wazuh Indexer |

Allow only the required trusted source IPs through your host firewall and cloud security rules.

Example:

```bash
sudo iptables -I INPUT -p tcp --dport 1514 -s TRUSTED_AGENT_IP -j ACCEPT

sudo iptables -I INPUT -p tcp --dport 1515 -s TRUSTED_AGENT_IP -j ACCEPT

sudo iptables -I INPUT -p tcp --dport 443 -s ADMIN_PUBLIC_IP -j ACCEPT
```

Replace the example IP values with your actual trusted addresses.

Do not expose the Indexer or API ports publicly.

## 8. Connect Linux and Windows Agents

Use:

**Wazuh Dashboard → Agents → Deploy new agent**

Select the operating system and follow the generated deployment instructions.

On the Wazuh Manager, verify registered agents:

```bash
sudo /var/ossec/bin/agent_control -l
```

On a Linux endpoint:

```bash
sudo systemctl status wazuh-agent
```

Restart when necessary:

```bash
sudo systemctl restart wazuh-agent
```

## 9. Configure SSH Authentication Monitoring

On the Linux endpoint, edit:

```bash
sudo nano /var/ossec/etc/ossec.conf
```

Add this configuration inside the existing `<ossec_config>` element:

```xml
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/auth.log</location>
</localfile>
```

Restart the agent:

```bash
sudo systemctl restart wazuh-agent
```

Check authentication logs:

```bash
sudo tail -n 20 /var/log/auth.log
```

Investigate events through:

**Wazuh Dashboard → Threat Hunting → Events**

## 10. Configure Telegram Integration

Create a Telegram bot using BotFather.

Obtain the bot token and chat ID, then securely store the credentials on the Wazuh Manager.

Credentials file:

```text
/var/ossec/etc/telegram_credentials
```

Expected format:

```text
BOT_TOKEN=YOUR_BOT_TOKEN
CHAT_ID=YOUR_CHAT_ID
```

Install the custom Python integration at:

```text
/var/ossec/integrations/custom-telegram
```

Set permissions:

```bash
sudo chown root:wazuh /var/ossec/integrations/custom-telegram

sudo chmod 750 /var/ossec/integrations/custom-telegram
```

Configure the integration in the manager's existing `ossec.conf`:

```xml
<integration>
  <name>custom-telegram</name>
  <level>10</level>
  <alert_format>json</alert_format>
</integration>
```

Restart the manager:

```bash
sudo systemctl restart wazuh-manager
```

## 11. Configure Active Response

Check whether the built-in firewall-drop command is already defined.

```bash
sudo grep -n -A5 -B2 firewall-drop /var/ossec/etc/ossec.conf
```

Configure the command and Active Response rule as documented in the repository's `configs/manager-active-response.xml`.

The initial test uses rule ID 5710 and a 300-second timeout.

Ensure the response executes on the intended endpoint and test it in a controlled environment.

## 12. Validate Configuration

Validate XML:

```bash
sudo python3 -c "import xml.etree.ElementTree as ET; ET.parse('/var/ossec/etc/ossec.conf'); print('XML configuration is valid')"
```

Verify services:

```bash
sudo systemctl status wazuh-manager --no-pager

sudo systemctl status wazuh-indexer --no-pager

sudo systemctl status wazuh-dashboard --no-pager
```

Verify agents:

```bash
sudo /var/ossec/bin/agent_control -l
```

## Installation Complete

The central Wazuh SIEM and the documented integrations are ready for the lab's testing and validation procedures.

Refer to `TESTING.md` for the testing checklist and evidence requirements.

---

**Note:** Adapt the commands and configuration to the actual environment. Keep credentials, private keys and sensitive server information outside this public repository.
