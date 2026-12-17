# 🎨 Project Assets

This directory contains visual resources used in the Wazuh Mini SOC project documentation.

## 📁 Directory Contents

| File | Description |
|---|---|
| `architecture.png` | SIEM architecture diagram |
| `data-flow.png` | Security event and alert flow |
| `workflow.png` | Detection and response workflow |

## 🏗️ Architecture Diagram

The architecture diagram represents the communication between monitored endpoints and the central Wazuh server.

Main components:

- Linux Wazuh Agent
- Windows Wazuh Agent
- Wazuh Manager
- Wazuh Indexer
- Wazuh Dashboard
- Custom Telegram Integration
- Wazuh Active Response

## 📊 Event Processing Flow

1. Endpoint agents collect security events.
2. Events are forwarded to the Wazuh Manager.
3. The manager analyses events using configured detection rules.
4. Security alerts are indexed for dashboard investigation.
5. Selected alerts are forwarded to Telegram.
6. Configured Active Response rules can execute firewall actions.

## 🖼️ Adding Project Images

Upload your architecture diagrams and other project-related images into this directory.

Recommended image formats:

- PNG
- JPG
- SVG

## 🎥 Demonstration Video

The project demonstration video will be linked from the main README.md.

It will demonstrate:

- Wazuh Dashboard
- Endpoint connectivity
- Security event detection
- Telegram notifications
- Active Response

All images and diagrams should represent the actual lab configuration.
