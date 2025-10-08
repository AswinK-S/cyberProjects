import sqlite3
import matplotlib.pyplot as plt
from collections import Counter

# connect to db
conn = sqlite3.connect('packet_logs.db')
cursor = conn.cursor()

# fetch all source IPs
cursor.execute('SELECT src_ip FROM packets')
src_ips = [row[0] for row in cursor.fetchall()]

# Count frequency of each IP
ip_counts = Counter(src_ips)

# Get top 10 IPs
top_ips = ip_counts.most_common(10)

# split data for plotting
ips = [ip for ip, count in top_ips]
counts = [count for ip, count in top_ips]

# plot
plt.figure(figsize=(10, 6))
plt.bar(ips, counts, color='skyblue')
plt.title("Top 10 Source IPs by Packet Count")
plt.xlabel("Source IP")
plt.ylabel("Packets Sent")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()