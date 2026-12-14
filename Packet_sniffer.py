# packet_sniffer.py
import argparse
from scapy.all import sniff, IP, TCP, UDP, ICMP


def describe_packet(packet):
    if IP not in packet:
        return

    src = packet[IP].src
    dst = packet[IP].dst

    if TCP in packet:
        protocol = "TCP"
        details = f"{packet[TCP].sport} -> {packet[TCP].dport}"
    elif UDP in packet:
        protocol = "UDP"
        details = f"{packet[UDP].sport} -> {packet[UDP].dport}"
    elif ICMP in packet:
        protocol = "ICMP"
        details = f"type={packet[ICMP].type}, code={packet[ICMP].code}"
    else:
        protocol = str(packet[IP].proto)
        details = "Other IP protocol"

    print(f"{src} -> {dst} | {protocol} | {details}")


def main():
    parser = argparse.ArgumentParser(description="Authorized packet sniffer")
    parser.add_argument(
        "--iface",
        help="Network interface to capture on, e.g. eth0 or wlan0",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=20,
        help="Number of packets to capture (default: 20)",
    )
    parser.add_argument(
        "--filter",
        default="ip",
        help='BPF capture filter (default: "ip"), e.g. "tcp"',
    )
    args = parser.parse_args()

    print("Starting capture. Press Ctrl+C to stop.")
    sniff(
        iface=args.iface,
        filter=args.filter,
        prn=describe_packet,
        count=args.count,
        store=False,
    )


if __name__ == "__main__":
    main()
