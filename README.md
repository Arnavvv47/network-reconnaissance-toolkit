# 🔍 Network Reconnaissance Toolkit

A Python-based **multithreaded Network Reconnaissance Toolkit** that performs DNS resolution, TCP port scanning, service identification, banner grabbing, HTTP fingerprinting, and automated JSON report generation.

This project demonstrates practical cybersecurity concepts including **network reconnaissance, socket programming, concurrent scanning, service enumeration, and HTTP protocol analysis**.

---

## 📌 Features

* DNS Resolution (Domain → IP Address)
* Multithreaded TCP Port Scanning
* Service Identification
* SSH Banner Grabbing
* HTTP Server Fingerprinting
* Real-Time Scan Progress Indicator
* JSON Report Generation
* Clean Modular Architecture
* Cross-Platform (Linux & Windows)

---

## 🛠 Technologies Used

* Python 3
* Socket Programming
* ThreadPoolExecutor
* TCP/IP
* DNS
* HTTP
* JSON
* Git & GitHub

---

## 📂 Project Structure

```text
network_recon_toolkit/
│
├── scanner/
│   ├── __init__.py
│   ├── port_scanner.py
│   ├── banner_grabber.py
│   └── http_fingerprint.py
│
├── reports/
│   └── report_generator.py
│
├── utils/
│   ├── formatter.py
│   ├── resolver.py
│   └── services.py
│
├── output/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Arnavvv47/network-reconnaissance-toolkit.git
```

Navigate into the project:

```bash
cd network-reconnaissance-toolkit
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scanner:

```bash
python main.py
```

---

## 🚀 Usage

Enter a target domain when prompted.

Example:

```text
Target: scanme.nmap.org
```

---

## 📊 Sample Output

```text
======================================================================
NETWORK RECONNAISSANCE REPORT
======================================================================

Target : scanme.nmap.org
IP     : 45.33.32.156

OPEN PORTS
----------------------------------------------------------------------
PORT      SERVICE        BANNER
----------------------------------------------------------------------
22        SSH            SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
80        HTTP           Apache/2.4.7 (Ubuntu)
----------------------------------------------------------------------
Total Open Ports: 2
```

---

## 🏗 Architecture

```mermaid
flowchart LR

A[Target Domain]
--> B[DNS Resolution]

B
--> C[Multithreaded Port Scanner]

C
--> D[Service Identification]

D
--> E[Banner Grabbing]

D
--> F[HTTP Fingerprinting]

E
--> G[JSON Report]

F
--> G
```

---

## 🧠 Concepts Demonstrated

* Network Reconnaissance
* DNS Resolution
* TCP Socket Programming
* Concurrent Programming
* Service Enumeration
* Banner Grabbing
* HTTP Fingerprinting
* JSON Serialization
* Modular Software Design

---

## 🔮 Future Improvements

* HTTPS Fingerprinting
* SSL/TLS Certificate Analysis
* Port Range Selection
* OS Fingerprinting
* CSV & PDF Report Export
* CVE Lookup Integration
* Whois Lookup
* DNS Enumeration
* Vulnerability Scoring

---

## ⚠️ Disclaimer

This project is intended for **educational purposes** and **authorized security testing only**.

Do **not** scan networks or systems without explicit permission from the owner.

---


