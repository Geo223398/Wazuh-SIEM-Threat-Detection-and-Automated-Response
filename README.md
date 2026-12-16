<div align="center">🛡️ Mini SOC Lab — Wazuh SIEM + Telegram Alerting
A hands-on Security Operations Center (SOC) lab built with Wazuh on Ubuntu 24.04




Centralized log monitoring · Security detection · Telegram notifications · Active Response
</div>📌 Project overview
This project documents the deployment of a small Security Information and Event Management (SIEM) lab using the Wazuh 4.14.11 all-in-one installation on Ubuntu Server 24.04.

The central server runs the Wazuh Manager, Wazuh Indexer, and Wazuh Dashboard. Endpoint agents forward security events to the manager. Selected alerts are forwarded to a Telegram bot, and Wazuh Active Response can run the built-in firewall-drop response for configured detection rules.
Lab status: This repository describes the components and tests configured in my lab. It is not a production-ready SOC deployment. Screenshots and test results should be added to show the final state of each feature.

🎯 Objectives
- Deploy a centralized Wazuh SIEM on Ubuntu Server 24.04.
- Enrol Linux and Windows endpoints as Wazuh agents.
- Collect and inspect endpoint security events.
- Monitor Linux SSH authentication logs.
- Forward Wazuh alerts (level 10 and above) to Telegram.
- Configure and test Wazuh Active Response using firewall-drop.
- Document validation commands, troubleshooting, and evidence.
🏗️ Architecture
```mermaid
flowchart TB
    subgraph ENDPOINTS["Monitored endpoints"]
      LINUX["Linux endpoint<br/>Wazuh agent + auth.log"]
      WINDOWS["Windows endpoint<br/>Wazuh agent + event logs"]
    end

    subgraph SERVER["Ubuntu 24.04 — Wazuh central server"]
      MANAGER["Wazuh Manager"]
      INDEXER["Wazuh Indexer"]
      DASH["Wazuh Dashboard"]
      AR["Active Response<br/>firewall-drop"]
      TG["Custom Telegram integration"]
    end

    LINUX -->|"1514/TCP agent events"| MANAGER
    WINDOWS -->|"1514/TCP agent events"| MANAGER
    LINUX -.->|"1515/TCP enrollment"| MANAGER
    WINDOWS -.->|"1515/TCP enrollment"| MANAGER
    MANAGER --> INDEXER
    INDEXER --> DASH
    MANAGER --> AR
    MANAGER --> TG
    TG --> TELEGRAM["Telegram bot / analyst phone"]
```
Main components
Component	Purpose
Wazuh Manager	Receives agent data, analyses events, and generates alerts
Wazuh Indexer	Stores and indexes security events
Wazuh Dashboard	Web interface for monitoring and threat hunting
Wazuh Agent	Collects endpoint telemetry and forwards it to the manager
Custom Telegram integration	Sends selected Wazuh alerts to a Telegram chat
Active Response	Executes configured response actions such as temporary IP blocking
Default network ports used by this Wazuh 4.x lab
Port	Protocol	Purpose	Exposure guidance
443	TCP	Dashboard HTTPS	Restrict to trusted administrator IPs where possible
1514	TCP	Agent communication	Allow from monitored endpoints
1515	TCP	Agent enrollment	Allow only when enrolling agents; restrict source IPs
55000	TCP	Wazuh API	Do not expose publicly
9200	TCP	Indexer API	Keep private; do not expose publicly
Port requirements can vary by Wazuh version and configuration. This table is for the Wazuh 4.x agent workflow used in this lab. See the official Wazuh architecture documentation.
🧰 Lab environment
Item	Configuration
Central server OS	Ubuntu Server 24.04 LTS
Wazuh version	4.14.11 (as reported by the installed manager)
Deployment	All-in-one
Core services	Manager, Indexer, Dashboard
Endpoint types	Linux and Windows
Alert channel	Telegram bot
Response	Wazuh firewall-drop Active Response
Replace example values such as <WAZUH_MANAGER_IP> and <YOUR_BOT_TOKEN> with your own values. Never commit real credentials or private infrastructure details.
📁 Repository structure
wazuh-mini-soc/
├── README.md
├── .gitignore
├── scripts/
│   └── custom-telegram.py
├── configs/
│   ├── manager-integration.xml
│   ├── manager-active-response.xml
│   └── linux-agent-localfile.xml
├── docs/
│   ├── INSTALLATION.md
│   ├── TESTING.md
│   └── SECURITY-NOTES.md
├── screenshots/
│   └── README.md
└── assets/
    └── README.md
🚀 Installation and configuration
Phase 1 — Prepare Ubuntu Server 24.04
Update the server:
sudo apt update
sudo apt upgrade -y
Install basic utilities:
sudo apt install -y curl wget unzip tar gzip jq vim git gnupg \
  apt-transport-https python3
Check system resources and architecture:
nproc
uname -m
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
df -Th
sudo -v
Verify tools:
curl --version
git --version
python3 --version
Phase 2 — Create the project directory
mkdir -p ~/SIEM-Project/{installation,logs,scripts,documentation}
tree ~/SIEM-Project
If tree is not installed:
sudo apt install -y tree
Phase 3 — Install Wazuh all-in-one
Download the Wazuh 4.14 installation assistant:
cd ~/SIEM-Project/installation

curl -fL -o wazuh-install.sh \
  https://packages.wazuh.com/4.14/wazuh-install.sh

ls -lh wazuh-install.sh
Run the all-in-one installation:
sudo bash ./wazuh-install.sh -a -v
Important: Save the generated credentials securely. Do not commit the generated password archive or extracted passwords to GitHub.

If you need to retrieve the generated credentials locally:
sudo tar -O -xvf wazuh-install-files.tar \
  wazuh-install-files/wazuh-passwords.txt
Rotate the Wazuh admin password when required:
sudo bash /usr/share/wazuh-indexer/plugins/opensearch-security/tools/wazuh-passwords-tool.sh -u admin
Check the three services:
sudo systemctl status wazuh-manager --no-pager
sudo systemctl status wazuh-indexer --no-pager
sudo systemctl status wazuh-dashboard --no-pager
Check the dashboard HTTPS listener locally:
curl -k -I https://localhost:443
Open the dashboard:
https://<WAZUH_MANAGER_PUBLIC_IP>
A browser certificate warning can occur when the lab uses a self-signed certificate. Do not treat that warning as proof that the dashboard is broken.
Phase 4 — Configure network access
For Wazuh 4.x agents, the common ports are:
- 1514/TCP — agent communication
- 1515/TCP — agent enrollment
- 443/TCP — dashboard HTTPS
Example iptables rules (review your existing firewall policy and cloud security rules first):
sudo iptables -I INPUT -p tcp --dport 1514 -s <TRUSTED_AGENT_IP> -j ACCEPT
sudo iptables -I INPUT -p tcp --dport 1515 -s <TRUSTED_AGENT_IP> -j ACCEPT
sudo iptables -I INPUT -p tcp --dport 443 -s <ADMIN_PUBLIC_IP> -j ACCEPT
For multiple agents, use an appropriate trusted subnet or add individual source rules. Do not blindly expose management ports to the entire internet.

Check current INPUT rules:
sudo iptables -L INPUT -n -v --line-numbers
Firewall note: iptables rules may not survive a reboot unless persistence is configured. Also check the cloud provider's network security list/security group and Ubuntu's UFW status. Avoid inserting rules at fixed line numbers without checking the current ruleset.
Phase 5 — Enrol and verify agents
Use Wazuh Dashboard → Agents → Deploy new agent to generate the correct installation and enrollment command for each endpoint. Follow the generated command for the endpoint's operating system and manager address.

On the manager, list registered agents:
sudo /var/ossec/bin/agent_control -l
On a Linux agent, inspect the manager connection configuration:
sudo grep -A8 '<client>' /var/ossec/etc/ossec.conf
Restart the Linux agent after configuration changes:
sudo systemctl restart wazuh-agent
sudo systemctl status wazuh-agent --no-pager
From an endpoint, test manager reachability (Wazuh 4.x):
nc -zv <WAZUH_MANAGER_IP> 1514
nc -zv <WAZUH_MANAGER_IP> 1515
On Windows PowerShell:
Test-NetConnection <WAZUH_MANAGER_IP> -Port 1514
Test-NetConnection <WAZUH_MANAGER_IP> -Port 1515
Phase 6 — Enable Linux SSH authentication log collection
On the Linux agent, edit:
sudo nano /var/ossec/etc/ossec.conf
Add the following <localfile> block inside the existing <ossec_config> root element. Do not add a second closing </ossec_config> tag if the file already has one.
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/auth.log</location>
</localfile>
Restart and verify the agent:
sudo systemctl restart wazuh-agent
sudo systemctl status wazuh-agent --no-pager
sudo tail -n 20 /var/log/auth.log
Check configured local log sources:
sudo grep -n -A4 '<localfile>' /var/ossec/etc/ossec.conf
In the Wazuh Dashboard, use Threat Hunting → Events to inspect incoming events. Depending on the decoder and event type, useful source-IP fields may include data.srcip, data.src_ip, or source.ip. Not every event contains all of these fields.
📲 Telegram alert integration
Phase 7 — Create a Telegram bot
1. Open Telegram and search for @BotFather.
2. Send /start.
3. Send /newbot.
4. Enter a display name, such as SOC Monitor.
5. Choose a unique username ending in bot.
6. Store the generated bot token in a password manager or another secure location.
7. Open your new bot and send /start.
Do not paste the bot token into this README, a screenshot, a GitHub commit, or a public issue.
Phase 8 — Test Telegram connectivity securely
On the Wazuh manager, enter the token without displaying it:
read -rsp "Telegram bot token: " BOT_TOKEN
echo
Verify the token:
curl -sS "https://api.telegram.org/bot${BOT_TOKEN}/getMe" | python3 -m json.tool
Send /start to your bot, then retrieve updates:
curl -sS "https://api.telegram.org/bot${BOT_TOKEN}/getUpdates" | python3 -m json.tool
Find the correct chat ID in the response. Keep it private if you do not want it associated with your public repository.

Enter the chat ID:
read -rp "Telegram chat ID: " CHAT_ID
Send a test message:
curl -sS -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  -d "chat_id=${CHAT_ID}" \
  --data-urlencode "text=Mini SOC: Telegram integration successful!"
Phase 9 — Store Telegram credentials on the manager
Create a root-owned credentials file:
sudo install -o root -g wazuh -m 640 /dev/null \
  /var/ossec/etc/telegram_credentials
Write the values without placing them in shell history:
sudo bash -c 'umask 027; printf "BOT_TOKEN=%s\nCHAT_ID=%s\n" "$1" "$2" > /var/ossec/etc/telegram_credentials' \
  _ "$BOT_TOKEN" "$CHAT_ID"

sudo chown root:wazuh /var/ossec/etc/telegram_credentials
sudo chmod 640 /var/ossec/etc/telegram_credentials
Unset the shell variables when finished:
unset BOT_TOKEN CHAT_ID
Phase 10 — Install the custom Telegram integration
Copy scripts/custom-telegram.py from this repository to the Wazuh manager as:
/var/ossec/integrations/custom-telegram
For example, if you cloned this repository on the manager:
sudo install -o root -g wazuh -m 750 \
  scripts/custom-telegram.py \
  /var/ossec/integrations/custom-telegram
The script reads credentials from /var/ossec/etc/telegram_credentials and sends a concise alert message to Telegram.

Add the integration block inside the existing <ossec_config> element in /var/ossec/etc/ossec.conf:
<integration>
  <name>custom-telegram</name>
  <level>10</level>
  <alert_format>json</alert_format>
</integration>
This configuration selects alerts with rule level 10 or higher. It does not mean every alert will be sent.

Validate the XML:
sudo python3 -c "import xml.etree.ElementTree as ET; ET.parse('/var/ossec/etc/ossec.conf'); print('XML configuration is valid')"
Restart the manager:
sudo systemctl restart wazuh-manager
sudo systemctl status wazuh-manager --no-pager
Phase 11 — Test the Telegram integration directly
Create a sample alert file:
sudo tee /tmp/telegram-test-alert.json > /dev/null <<'EOF'
{
  "timestamp": "2026-12-15T12:00:00.000+0000",
  "rule": {
    "id": "100001",
    "level": 10,
    "description": "Telegram Integration Test - Suspicious Activity"
  },
  "agent": {
    "id": "001",
    "name": "Linux-Test-Agent"
  },
  "data": {
    "srcip": "192.0.2.10"
  }
}
EOF
Run the integration:
sudo /var/ossec/integrations/custom-telegram /tmp/telegram-test-alert.json
The example IP 192.0.2.10 is reserved for documentation and is not a real attacker address.

Check the Telegram chat for the test alert. If it does not arrive, inspect the manager logs and verify the credentials file permissions, token, chat ID, script ownership, and network connectivity.
🚫 Active Response — temporary IP blocking
Phase 12 — Configure firewall-drop
Wazuh includes a built-in firewall-drop response. In Wazuh 4.x, its command definition is commonly already present in the manager configuration. Check before adding another definition:
sudo grep -n -A5 -B2 'firewall-drop' /var/ossec/etc/ossec.conf
If the command definition is missing, add this block inside <ossec_config>:
<command>
  <name>firewall-drop</name>
  <executable>firewall-drop</executable>
  <timeout_allowed>yes</timeout_allowed>
</command>
For a controlled lab test, the following Active Response block uses rule ID 5710, which Wazuh documents for SSH attempts using a non-existent user:
<active-response>
  <disabled>no</disabled>
  <command>firewall-drop</command>
  <location>local</location>
  <rules_id>5710</rules_id>
  <timeout>300</timeout>
</active-response>
Add it inside the existing <ossec_config> root element. Do not create duplicate or conflicting Active Response blocks. Start with one known rule ID and verify the event and response before expanding the rule selection.

Important: location determines where the response runs. local means the endpoint where the alert was generated. Confirm that this is the machine you intend to protect. Test with a controlled source IP and maintain console or out-of-band access so you do not lock yourself out.

Validate the configuration and restart:
sudo python3 -c "import xml.etree.ElementTree as ET; ET.parse('/var/ossec/etc/ossec.conf'); print('XML configuration is valid')"
sudo systemctl restart wazuh-manager
sudo systemctl status wazuh-manager --no-pager
Check manager logs for configuration or Active Response errors:
sudo tail -n 100 /var/ossec/logs/ossec.log
Wazuh's official Active Response documentation explains supported response locations, rule matching, and timeouts.
🧪 Validation checklist
Use this checklist to record what you have actually tested. Mark an item complete only after verifying it in your own lab.
- [ ] Wazuh Manager service is running.
- [ ] Wazuh Indexer service is running.
- [ ] Wazuh Dashboard is reachable over HTTPS.
- [ ] Linux agent appears as active in the dashboard.
- [ ] Windows agent appears as active in the dashboard.
- [ ] Linux SSH authentication events are visible.
- [ ] Telegram test message is delivered.
- [ ] A real Wazuh level 10+ alert is delivered to Telegram.
- [ ] Active Response is triggered by the intended test rule.
- [ ] The temporary block expires after the configured timeout.
- [ ] No credentials or sensitive infrastructure details are present in the repository.
Useful verification commands
# Central services
sudo systemctl status wazuh-manager --no-pager
sudo systemctl status wazuh-indexer --no-pager
sudo systemctl status wazuh-dashboard --no-pager

# Registered agents
sudo /var/ossec/bin/agent_control -l

# Manager log
sudo tail -n 100 /var/ossec/logs/ossec.log

# Agent log (run on the Linux endpoint)
sudo tail -n 100 /var/ossec/logs/ossec.log

# Linux authentication events (run on the Linux endpoint)
sudo tail -n 50 /var/log/auth.log

# Firewall rules (run on the system where the response is configured)
sudo iptables -L INPUT -n -v --line-numbers
📸 Screenshots and demo video
Screenshots make the project easier to review. Add only genuine screenshots from your own lab. Blur or crop public IPs, usernames, email addresses, chat IDs, tokens, passwords, and other identifying information.

Suggested screenshots:
Filename	What to capture
01-dashboard-overview.png	Wazuh dashboard overview
02-agents-active.png	Linux and Windows agents showing as active
03-threat-hunting-events.png	SSH/security events in Threat Hunting
04-telegram-alert.png	Telegram notification from the bot
05-active-response.png	Active Response event or evidence of the block
06-services-running.png	Manager, Indexer, and Dashboard service status
Save screenshots in screenshots/, then embed them in this README:
![Wazuh dashboard](screenshots/01-dashboard-overview.png)
Add a working demo video
Recommended video length: 2–4 minutes.

Suggested recording sequence:
1. Show the Wazuh dashboard and active agents.
2. Generate a controlled SSH authentication test event.
3. Show the event appearing in Threat Hunting.
4. Show the corresponding Telegram alert arriving.
5. Demonstrate the Active Response test and explain the timeout.
6. Finish with the three Wazuh services running.
How to put the video on GitHub:
- Option A: Upload the MP4 to a GitHub Release, then link to the release asset from this README.
- Option B: Create a GitHub Issue or Discussion, drag the MP4 into the comment editor, wait for GitHub to upload it, and copy the generated attachment URL into this README.
- Option C: Upload the video to YouTube as Public or Unlisted and link it here.
GitHub README files do not reliably play a locally committed MP4 as an inline video player. A linked GitHub-hosted attachment or YouTube video is usually better.

Add a link after uploading:
## 🎥 Project demonstration

[▶ Watch the Mini SOC demonstration](PASTE_YOUR_VIDEO_URL_HERE)
🔐 Security considerations
- Never commit Telegram tokens, chat IDs, Wazuh passwords, private keys, or credential archives.
- Keep /var/ossec/etc/telegram_credentials readable only by the required privileged account/group.
- Do not expose Wazuh Indexer port 9200 or the Wazuh API port 55000 to the public internet.
- Restrict dashboard access to trusted administrator addresses or a VPN.
- Restrict agent communication and enrollment ports to known endpoint networks where possible.
- Test Active Response in a lab before enabling it on production systems.
- Keep an alternative access path available before testing firewall blocking.
- Review the firewall rules and cloud security controls together; host firewall rules alone may not provide the intended protection.
See [SECURITY-NOTES.md](docs/SECURITY-NOTES.md) for the publication checklist.
🧯 Troubleshooting
Dashboard does not open
sudo systemctl status wazuh-dashboard --no-pager
sudo ss -lntp | grep ':443'
curl -k -I https://localhost:443
Check the cloud firewall/security list and host firewall. Confirm that TCP/443 is allowed from your administrator IP.
Agent is disconnected
On the agent:
sudo systemctl status wazuh-agent --no-pager
sudo systemctl restart wazuh-agent
sudo tail -n 100 /var/ossec/logs/ossec.log
Check connectivity to the manager's TCP/1514 port and verify the manager address in the agent configuration.
Telegram message is not received
sudo ls -l /var/ossec/etc/telegram_credentials
sudo ls -l /var/ossec/integrations/custom-telegram
sudo tail -n 100 /var/ossec/logs/ossec.log
Check that the bot token and chat ID are correct, the bot conversation has been started, the integration script is executable, and outbound HTTPS is allowed.
XML configuration is invalid
sudo python3 -c "import xml.etree.ElementTree as ET; ET.parse('/var/ossec/etc/ossec.conf'); print('XML configuration is valid')"
Make sure every configuration block is inside the single existing <ossec_config> root element and that tags are correctly closed.
📚 References
- Wazuh documentation
- Wazuh installation guide
- Wazuh architecture and network ports
- Wazuh agent deployment
- Wazuh Active Response
- Telegram Bot API
- GitHub documentation — adding files
👨‍💻 Author
Geo Babu
Cybersecurity | Security Operations | SIEM | Wazuh

This project was created as a hands-on learning lab to practise SIEM deployment, endpoint monitoring, alert triage, and automated response.
<div align="center">
⭐ If you find this project useful, consider giving the repository a star.
</div>
