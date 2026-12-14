# Python Network Packet Sniffer

A Python-based network packet sniffer built using Scapy to capture and inspect network traffic. The project focuses on understanding packet-level communication, IP addressing, network protocols, and TCP/IP traffic analysis.

## Overview

A packet sniffer is a network analysis tool that captures packets travelling through a network interface. By inspecting packet headers and protocol information, users can develop a better understanding of how devices communicate over a network.

This project uses Python and Scapy to capture and analyse packets in a controlled environment.

## Features

- **Packet Capture:** Captures network packets using Scapy.
- **IP Address Extraction:** Inspects source and destination IP addresses.
- **Protocol Identification:** Identifies protocols present in captured traffic, according to the implemented packet handlers.
- **Packet Inspection:** Examines packet-level information to understand network communication.
- **Network Traffic Analysis:** Helps explore traffic patterns and TCP/IP communication.

## Technologies Used

- Python 3
- Scapy
- TCP/IP
- Network Protocol Analysis

## Getting Started

### Prerequisites

- Python 3 installed on your system.
- Git installed.
- Appropriate permissions to capture network traffic.

### Installation

Clone the repository:

```bash
git clone https://github.com/code-with-bharat/Python-Network-Packet-Sniffer.git
```

Move into the project directory:

```bash
cd Python-Network-Packet-Sniffer
```

Install Scapy:

```bash
pip install scapy
```

If your repository includes a `requirements.txt` file, you can instead install its dependencies using:

```bash
pip install -r requirements.txt
```

### Usage

Run the Python script using the filename present in your repository:

```bash
sudo python3 <script_name>.py
```

> Replace `<script_name>.py` with the actual Python filename. On Linux, packet capture may require elevated privileges. Follow your operating system's packet-capture permission configuration.

## Learning Outcomes

- Understanding how network packets are transmitted.
- Learning packet capture and inspection using Scapy.
- Understanding source and destination IP addresses.
- Identifying common network protocols.
- Developing practical knowledge of TCP/IP communication.
- Exploring basic network traffic analysis.

## Ethical Use Disclaimer

This project is intended for educational purposes and authorized network monitoring only.

Capture traffic only on networks and devices you own or have explicit permission to monitor. Respect privacy and applicable laws when analysing network traffic.

## Author

**Bharat Kumar Choudhary**

[GitHub Profile](https://github.com/code-with-bharat)
