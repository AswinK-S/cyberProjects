# 🕵️‍♂️ Network Packet Sniffer with Alert System

## 📘 Project Overview
This project demonstrates a simple **Network Packet Sniffer** that captures live network traffic, logs packet data into a **SQLite database**, and analyzes the captured data using **Matplotlib**.  
It helps beginners understand how real-time network monitoring and basic threat detection work.

The sniffer detects heavy traffic from specific IPs (possible signs of DoS or port scanning) and stores packet data for later visualization and analysis.

---

## 🎯 Goal
- Capture real-time network packets using Python.
- Log each packet’s source and destination IP into a database.
- Detect IPs that send excessive traffic (alert condition).
- Visualize the captured traffic using bar charts.

---

## ⚙️ Tools & Libraries Used
| Tool / Library | Purpose |
|----------------|----------|
| **Python 3.x** | Main programming language |
| **Scapy** | Capture and inspect network packets |
| **SQLite3** | Store packet data locally |
| **Matplotlib** | Visualize packet counts (graphs) |
| **PowerShell (Admin)** | Run sniffer with elevated permissions |
| **Wireshark** *(optional)* | Verify packet capture results |

---

## 🧩 Project Files
| File | Description |
|------|--------------|
| `packet_sniffer.py` | Captures packets and stores them into SQLite database |
| `packet_analyze.py` | Reads database and visualizes top source IPs |
| `packet_log.db` | Database file storing captured packet details |
| `Network_Packet_Sniffer_Project.md` | Project documentation file |

---

## 🚀 Full Setup & Execution Guide

### **Step 1: Navigate to Your Project Folder**
Open **PowerShell** or **VS Code Terminal** and go to your project directory:
```bash
## 🚀 Full Setup & Execution Guide

Follow the steps below to set up and run the entire project from start to finish.

```bash
# Step 1: Navigate to Your Project Folder
cd "your path"

# Step 2: Install Required Libraries
pip install scapy matplotlib

# Step 3: Run the Packet Sniffer
# (This captures live packets and saves them into 'packet_log.db')
python packet_sniffer.py

# While the sniffer is running, generate some network traffic by browsing or pinging:
ping google.com

# Stop capturing packets using:
# (Press Ctrl + C in your terminal)

# Step 4: Verify the Database File
dir
# You should now see: packet_log.db

# Step 5: Run the Packet Analyzer
# (This visualizes top source IPs using a bar chart)
python packet_analyze.py

# Step 6: Optional - Start a Fresh Capture
del packet_logs.db
python packet_sniffer.py
# Stop again (Ctrl + C) and re-run analyzer:
python packet_analyze.py

