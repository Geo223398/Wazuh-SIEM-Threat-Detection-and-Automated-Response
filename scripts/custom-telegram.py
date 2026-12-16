#!/usr/bin/env python3

import json
import sys
import urllib.parse
import urllib.request

CREDENTIAL_FILE = "/var/ossec/etc/telegram_credentials"

def main():
    if len(sys.argv) < 2:
        raise ValueError("Missing Wazuh alert file argument")

    credentials = {}

    with open(CREDENTIAL_FILE) as f:
        for line in f:
            if "=" in line:
                key, value = line.strip().split("=", 1)
                credentials[key] = value

    token = credentials["BOT_TOKEN"]
    chat_id = credentials["CHAT_ID"]

    with open(sys.argv[1]) as f:
        alert = json.load(f)

    rule = alert.get("rule", {})
    agent = alert.get("agent", {})
    data = alert.get("data", {})

    source_ip = (
        data.get("srcip")
        or data.get("src_ip")
        or alert.get("srcip")
        or "Not available"
    )

    message = (
        "MINI SOC - SECURITY ALERT\n\n"
        f"Rule ID: {rule.get('id', 'N/A')}\n"
        f"Description: {rule.get('description', 'N/A')}\n"
        f"Severity: {rule.get('level', 'N/A')}\n"
        f"Source IP: {source_ip}\n"
        f"Agent: {agent.get('name', 'Manager')}\n"
        f"Agent ID: {agent.get('id', 'N/A')}\n"
        f"Timestamp: {alert.get('timestamp', 'N/A')}\n\n"
        "STATUS: Pending analyst review\n"
        "ACTION: No IP blocked"
    )

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=payload)

    with urllib.request.urlopen(request, timeout=10) as response:
        result = json.loads(response.read())

    if not result.get("ok"):
        raise RuntimeError("Telegram delivery failed")

if __name__ == "__main__":
    main()
