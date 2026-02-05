# honeypot
a simple honeypot for logging intrusion nd analyzing the pattern

# 🕷️ Telnet-Based Honeypot Project

## 📌 Overview

This project is a **Telnet-based Honeypot** developed as part of an *Information Security* academic project. The honeypot simulates a vulnerable **Kali Linux environment** to attract attackers, monitor their behavior, capture credentials, log commands, and study intrusion patterns in a controlled environment.

The system mimics a real terminal experience and records all attacker interactions for forensic and security analysis.

---

## 👤 Author

* **This project is created **strictly for educational and research purposes**. Do not deploy this honeypot on public or production networks without proper authorization.**

---

## 🎯 Objectives

* Simulate a real Linux terminal to deceive attackers
* Capture **username & password attempts**
* Log **attacker commands and navigation behavior**
* Analyze intrusion techniques used via Telnet
* Demonstrate practical honeypot implementation

---

## ⚙️ Features

* Telnet service running on **port 23**
* Fake Kali Linux login banner
* Credential harvesting (username & password)
* Command logging (`ls`, `cd`, `cat`, `whoami`, etc.)
* Fake directory structure (Desktop, Documents, Database, etc.)
* Simulated sensitive files (`Password.txt`, `Account_Database`)
* Ransomware-style warning simulation on deep intrusion
* Complete activity logging with timestamp & IP

---

## 🛠️ Technologies Used

* **Programming Language:** Python 3
* **Networking:** Socket Programming
* **Protocol:** Telnet
* **OS Environment:** Kali Linux / Linux
* **Libraries:**

  * `socket`
  * `time`
  * `atexit`
  * `termcolor`
  * `_thread`

---

## 📂 Project Structure

```
├── hon.py          # Main honeypot server script
├── log.txt         # Stores captured credentials & commands
└── README.md       # Project documentation
```

---

## 🚀 How to Run the Project

1. **Install required dependency**

```bash
pip install termcolor
```

2. **Run the honeypot server**

```bash
python3 hon.py
```

3. **Connect using Telnet (attacker simulation)**

```bash
telnet 127.0.0.1 23
```

4. **Login Credentials (for simulation)**

```
Username: admin
Password: admin
```

---

## 🧾 Logging Details

All attacker activities are stored in `log.txt`, including:

* Timestamp
* Attacker IP & Port
* Username and Password attempts
* Executed commands

### Sample Log Output

```
Time: Tue Oct 22 14:52:12 2024
IP: 127.0.0.1
Port: 46654
Username: admin
Password: admin
==================================================
```

---

## ⚠️ Disclaimer

This project is created **strictly for educational and research purposes**. Do not deploy this honeypot on public or production networks without proper authorization.

---

## 📘 Use Case

* Cybersecurity labs
* SOC & Blue Team training
* Attack behavior analysis
* Academic demonstrations

---

## 📫 Contact

For queries or collaboration:

* **Modify this section with your own contact details**

---

📝 *Note: This README is a template. Please customize names, identifiers, and contact information before using it for submission or public deployment.*

