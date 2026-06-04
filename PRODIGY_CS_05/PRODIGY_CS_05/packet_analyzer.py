"""
Offline Packet Analyzer (Educational)
Analyzes packets from an existing PCAP file.
Does NOT capture live network traffic.
"""

from scapy.all import rdpcap

pcap_file = input("Enter PCAP file path: ")

packets = rdpcap(pcap_file)

print(f"Total packets: {len(packets)}\n")

for i, packet in enumerate(packets[:20], start=1):
    print(f"Packet {i}:")
    if packet.haslayer("IP"):
        print(" Source IP:", packet["IP"].src)
        print(" Destination IP:", packet["IP"].dst)
        print(" Protocol:", packet["IP"].proto)
    print("-" * 30)
