from scapy.all import ATT_Hdr, rdpcap

fragments = {}

for p in rdpcap("capture-2.pcap"):
    if ATT_Hdr in p and p[ATT_Hdr].opcode == 0x1B:
        payload = bytes(p[ATT_Hdr].payload)
        if payload[:2] == b"\x2e\x00":  # 0x002e Log Data
            fragments[payload[2:4]] = payload[4:]  # se la seq si ripete, si sovrascrive

log = b"".join(fragments[seq] for seq in sorted(fragments)).decode()
print(log)
