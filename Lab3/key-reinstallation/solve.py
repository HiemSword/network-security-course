from scapy.all import Dot11, rdpcap

pkts = rdpcap("capture-2.pcap")
form = open("expense-form.txt", "rb").read()


def ciphertext(n):
    return bytes(pkts[n - 1][Dot11].payload)[8:-8]


c1, c2 = ciphertext(245), ciphertext(422)
print(bytes(a ^ b ^ c for a, b, c in zip(c2[48:], c1[48:], form)).decode())
