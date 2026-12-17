
# 🧪 Wazuh Mini SOC – Testing and Validation

This document describes the testing procedures used to validate the Wazuh SIEM deployment, endpoint monitoring, Telegram integration and Active Response configuration.

## 1. Testing Objectives

The main objectives are:

- Verify Wazuh services.
- Confirm endpoint connectivity.
- Validate SSH authentication monitoring.
- Verify security event detection.
- Test Telegram alert delivery.
- Validate Active Response functionality.
- Review firewall blocking behaviour.

## 2. Wazuh Service Validation

Run on the central server:

```bash
sudo systemctl status wazuh-manager --no-pager

sudo systemctl status wazuh-indexer --no-pager

sudo systemctl status wazuh-dashboard --no-pager
```

Expected result:

All three services should show:

```text
Active: active (running)
```

## 3. Agent Connectivity Testing

Run on the Wazuh Manager:

```bash
sudo /var/ossec/bin/agent_control -l
```

Expected result:

Registered Linux and Windows agents should appear in the agent list.

Verify Linux agent:

```bash
sudo systemctl status wazuh-agent --no-pager
```

## 4. SSH Authentication Monitoring Test

On the Linux endpoint:

```bash
sudo tail -f /var/log/auth.log
```

From an authorized test machine, perform a controlled SSH authentication attempt using an intentionally incorrect test username or password.

Check whether the authentication event is recorded in the Linux log.

Then investigate the event through:

**Wazuh Dashboard → Threat Hunting → Events**

Expected result:

Relevant authentication events should be collected and processed by Wazuh, subject to the configured log collection and detection rules.

## 5. Telegram Integration Testing

Create a test JSON alert on the Wazuh Manager:

```bash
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
    "name": "Windows-Test-Agent"
  },
  "data": {
    "srcip": "192.0.2.10"
  }
}
EOF
```

Execute the integration:

```bash
sudo /var/ossec/integrations/custom-telegram \
/tmp/telegram-test-alert.json
```

Expected result:

A Telegram message containing the following information:

- Rule ID
- Alert description
- Severity level
- Source IP
- Agent name
- Agent ID
- Timestamp

**Note:** This test verifies the custom Python integration directly. It does not by itself prove that Wazuh automatically triggered the integration.

## 6. Wazuh Alert Integration Testing

Generate a controlled security event that matches a configured Wazuh rule with level 10 or higher.

Check the Telegram chat.

Expected result:

The custom integration should send the corresponding alert to Telegram when the integration is correctly configured and the alert meets its selection criteria.

## 7. Active Response Testing

Active Response is configured to use the built-in `firewall-drop` command.

Example configuration:

```xml
<active-response>
  <disabled>no</disabled>
  <command>firewall-drop</command>
  <location>local</location>
  <rules_id>5710,5712</rules_id>
  <timeout>300</timeout>
</active-response>
```

Testing procedure:

1. Confirm the Active Response configuration.
2. Use an authorized test endpoint.
3. Generate activity matching the selected rule.
4. Check Wazuh logs for the Active Response execution.
5. Inspect firewall rules on the endpoint where the response runs.
6. Verify that the temporary block expires.

Check the manager log:

```bash
sudo tail -n 100 /var/ossec/logs/ossec.log
```

Check firewall rules on the response endpoint:

```bash
sudo iptables -L INPUT -n -v --line-numbers
```

Expected result:

The intended test source IP should be temporarily blocked when the configured response successfully executes.

**Safety:** Do not test against your own active SSH management connection. Ensure you have an alternative way to access the machine.

## 8. Test Results

Complete this table after performing the tests in your lab.

| Test Case | Expected Result | Status |
|---|---|---|
| Manager service | Running | Update after test |
| Indexer service | Running | Update after test |
| Dashboard service | Running | Update after test |
| Linux agent | Connected | Update after test |
| Windows agent | Connected | Update after test |
| SSH log monitoring | Events collected | Update after test |
| Telegram direct test | Message delivered | Update after test |
| Wazuh Telegram alert | Alert delivered | Update after test |
| Active Response | Temporary block executed | Update after test |

## 9. Testing Evidence

Add screenshots to the repository's `screenshots/` folder.

Recommended evidence:

1. Wazuh service status.
2. Active endpoint list.
3. SSH authentication event.
4. Telegram test notification.
5. Wazuh-generated Telegram alert.
6. Active Response execution.
7. Firewall blocking evidence.

## 10. Conclusion

The testing process validates the main capabilities of the Mini SOC environment.

The project demonstrates centralized security monitoring, endpoint event collection, alert notification through Telegram and automated firewall response using Wazuh Active Response.

Testing results should be documented with actual screenshots and logs from the lab.
