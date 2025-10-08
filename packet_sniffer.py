from scapy.all import sniff, IP
from collections import defaultdict
import sqlite3
from datetime import datetime

# connect to db
conn = sqlite3.connect('packet_logs.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS packets(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    src_ip TEXT,
    dst_ip TEXT,
    timestamp TEXT
    )
    ''')

# dictionary to count packets per IP
packet_counter = defaultdict(int)

# number of packets before alert
THRESHOLD =50

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        packet_counter[src_ip] += 1

        print(f"packet from {src_ip} count:{packet_counter[src_ip]}")

        # check for suspicious activity
        if packet_counter[src_ip] ==THRESHOLD:
            print(f"Alert: High traffic from {src_ip} ({THRESHOLD} packets)")

# sniff packets (Ctrl+c to stop)
print("Starting packets sniffer... press Ctrl+C to stop.")
sniff(prn=process_packet, store=False)
