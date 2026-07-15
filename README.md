# 🔐 Hands-On with Basic Security Tools

> **Vortex Tech Cyber Security Internship – Week 2**

A beginner-to-intermediate cybersecurity project developed as part of the **Vortex Tech Cyber Security Internship**. This project demonstrates two essential security tasks:

- **Password Strength Checker** using Python
- **Basic Port Scanning** using Nmap

The objective is to strengthen password security awareness and gain hands-on experience with basic network reconnaissance using industry-standard tools.

---

## 📌 Project Objectives

- Develop a Python-based Password Strength Checker.
- Evaluate passwords using security best practices.
- Detect common weak passwords.
- Perform a safe Nmap scan on localhost and a personal network.
- Analyze scan results and understand their security implications.
- Learn the importance of strong passwords and secure network configurations.

---

## 🚀 Features

### 🔑 Password Strength Checker

- Minimum password length validation (8+ characters)
- Uppercase letter detection
- Lowercase letter detection
- Number detection
- Special character detection
- Common password detection
- Password strength rating:
  - Very Weak
  - Weak
  - Medium
  - Strong
- Password improvement suggestions

### 🌐 Basic Port Scanning

- Verify Nmap installation
- Scan localhost (`127.0.0.1`)
- Scan a personal/home network
- Identify closed, filtered, and open ports
- Analyze scan results
- Understand firewall behavior and exposed services.

---

## 🛠 Technologies Used

- Python 3
- Nmap
- Kali Linux
- Visual Studio Code

---

## 📂 Project Structure

```text
vortextech-cybersec-week2/
│
├── password_checker.py
├── port_scan_results.txt
├── Project_Report.pdf
├── README.md
├── LICENSE
├── requirements.txt
└── screenshots/
    ├── password_checker_code.png
    ├── password_checker_output.png
    ├── nmap_scan.png
    └── port_scan_results.png
```

---

## ▶️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/MuhammadSameer1-PT/vortextech-cybersec-week2.git
```

### Navigate to the Project Directory

```bash
cd vortextech-cybersec-week2
```

### Run the Password Strength Checker

```bash
python password_checker.py
```

---

## 🔍 Nmap Commands Used

Check Nmap version:

```bash
nmap --version
```

Scan localhost:

```bash
nmap 127.0.0.1
```

Scan your own local network (only if you own or have permission to scan it):

```bash
nmap 192.168.x.0/24
```

---

## 📸 Project Screenshots

The repository includes screenshots demonstrating:

- Password Strength Checker source code
- Password Strength Checker execution
- Nmap version verification
- Localhost port scan
- Home network port scan
- Port scan results

---

## 📊 Results

### Password Strength Checker

The Password Strength Checker successfully evaluates passwords using multiple security criteria, including length, uppercase and lowercase letters, numbers, special characters, and common password detection. Based on these checks, the application classifies passwords as **Very Weak**, **Weak**, **Medium**, or **Strong**, while also providing recommendations to improve password security.

### Nmap Port Scanning

Nmap was successfully used to scan both the localhost and a personal home network. The scan results showed:

- All localhost TCP ports were closed.
- Home network ports were filtered by firewall protection.
- No unnecessary open services were detected.

These findings indicate a reduced attack surface and demonstrate the effectiveness of firewall protection and secure system configurations.

---

## 🔒 Security Concepts Learned

- Password Security
- Password Complexity
- Common Password Detection
- Network Reconnaissance
- Port Scanning
- Firewall Protection
- Attack Surface Reduction
- Basic Network Security
- Cybersecurity Best Practices

---

## 📖 References

- Python Official Documentation
- Nmap Official Documentation
- OWASP Password Security Guidelines
- Kali Linux Documentation

---

## 👨‍💻 Author

### Muhammad Sameer

**BS Cyber Security Graduate | Cyber Security Enthusiast**

🌐 **GitHub:** https://github.com/MuhammadSameer1-PT

💼 **LinkedIn:** https://www.linkedin.com/in/muhammad-sameer-ceh

Passionate about Cyber Security, Ethical Hacking, Penetration Testing, Network Security, and Continuous Learning.

---

## 🤝 Connect With Me

If you found this project useful or have suggestions for improvement, feel free to connect with me on GitHub or LinkedIn.

⭐ If you found this repository helpful, consider giving it a **Star**.

---

## 📄 License

This project is licensed under the **MIT License**.