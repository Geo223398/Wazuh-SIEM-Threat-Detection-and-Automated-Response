
# 🔐 Security Configuration and Best Practices

This document describes the security considerations applied to the Wazuh Mini SOC environment.

## 1. Server Security

The central SIEM server runs Ubuntu Server 24.04.

Security practices:

- Keep Ubuntu packages updated.
- Install only required packages.
- Use administrative privileges only when necessary.
- Protect SSH access.
- Monitor authentication logs.
- Review system and Wazuh service logs.

Update packages:

```bash
sudo apt update
sudo apt upgrade -y
```

## 2. Network Security

The Wazuh server requires specific network ports for communication.

| Port | Purpose | Security Recommendation |
|---|---|---|
| 443/TCP | Dashboard | Restrict administrator access |
| 1514/TCP | Agent communication | Allow trusted endpoints |
| 1515/TCP | Agent enrollment | Restrict enrollment access |
| 55000/TCP | Wazuh API | Keep private |
| 9200/TCP | Indexer API | Keep private |

Review firewall rules:

```bash
sudo iptables -L INPUT -n -v --line-numbers
```

Cloud firewall rules and the Ubuntu host firewall should both be reviewed.

## 3. Credential Protection

The Telegram bot token and chat ID are stored outside the public GitHub repository.

Credential location:

```text
/var/ossec/etc/telegram_credentials
```

Recommended permissions:

```bash
sudo chown root:wazuh /var/ossec/etc/telegram_credentials

sudo chmod 640 /var/ossec/etc/telegram_credentials
```

Sensitive information that must never be committed:

- Telegram bot tokens.
- Telegram chat IDs.
- Wazuh administrator passwords.
- Private SSH keys.
- Password archives.
- Server credentials.
- Sensitive configuration backups.

## 4. Telegram Integration Security

The custom Telegram integration:

- Reads credentials from a protected file.
- Processes Wazuh JSON alert data.
- Extracts available security event information.
- Sends notifications through the Telegram Bot API.
- Does not independently block IP addresses.

Telegram notifications are intended to help the analyst review security events.

## 5. Active Response Security

Wazuh Active Response is configured to use the built-in `firewall-drop` command.

Configuration includes:

- Selected detection rule IDs.
- Response execution location.
- Temporary blocking timeout.

Example:

```xml
<active-response>
  <disabled>no</disabled>
  <command>firewall-drop</command>
  <location>local</location>
  <rules_id>5710,5712</rules_id>
  <timeout>300</timeout>
</active-response>
```

Security considerations:

- Test responses using controlled lab activity.
- Verify the source IP before blocking.
- Avoid blocking trusted administrator IPs.
- Maintain alternative access to the server.
- Verify that temporary blocks expire.
- Review firewall rules after testing.

## 6. Monitoring and Log Review

Monitor Wazuh service logs:

```bash
sudo tail -n 100 /var/ossec/logs/ossec.log
```

Review Linux authentication events:

```bash
sudo tail -n 50 /var/log/auth.log
```

Check service status:

```bash
sudo systemctl status wazuh-manager
```

## Conclusion

Security controls are an important part of deploying a SIEM platform. This project includes credential protection, network access restrictions, log monitoring and controlled automated response as part of the lab design.
