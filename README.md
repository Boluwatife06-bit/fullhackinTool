 ![Screenshot 2025-12-19 221255](https://github.com/user-attachments/assets/6c900026-8234-46d7-92dd-21c0ae8a3bde) 
 
                                            Kali Master Pentest Launcher
A Simple, Practical Pentesting Command Launcher for Kali Linux
Overview

Kali Master Pentest Launcher is a terminal‑based utility designed to make penetration testing on Kali Linux faster, cleaner, and easier to manage.

Instead of memorizing dozens of commands or constantly switching between tools and syntax, this launcher provides a structured menu where you simply choose the tool you want to run, provide a target (IP address, domain, or URL), and let the tool execute using commonly accepted penetration‑testing parameters.

This project is intentionally transparent. Every command is visible before execution, and nothing runs in the background without user interaction.

It is built for learning, labs, demonstrations, and authorized security testing.

Why This Project Exists


When doing penetration testing—especially during training or lab environments—you often spend unnecessary time:

Re‑typing long commands

Forgetting tool flags

Switching between recon, enumeration, and web testing tools

Explaining commands during teaching or demos

This launcher solves that problem by acting as a workflow assistant, not an exploitation engine.

It reflects how real security professionals organize their tooling.

Key Features

Menu‑driven interface

Supports 40+ core Kali Linux tools

Covers the full penetration‑testing lifecycle

Uses official Kali tools and Seclists

No hidden automation or obfuscation

Commands are printed before execution

Easy to read, modify, and extend

Included Tool Categories
Reconnaissance & Scanning

Nmap (multiple modes), Masscan, Rustscan, Ping sweeps

Enumeration

Enum4linux, SMB client, SNMP, LDAP, RPC, FTP, SSH banner checks

Web Application Testing

WhatWeb, Nikto, Gobuster (DIR & DNS), FFUF, WFuzz, SQLMap, Dirsearch, HTTPX

Credential Testing

Hydra (SSH & HTTP), Medusa, Ncrack, CrackMapExec

Network Discovery

Netdiscover, ARP scan, Tcpdump

Exploitation Support

Searchsploit, Metasploit Framework, MSFVenom payload listing

Post‑Exploitation Utilities

LinPEAS, PSPY, Netcat listener, Python HTTP server

Screenshots

Screenshots are not included by default.

Recommended screenshots to add:

Main menu view

Tool selection example

Command execution output

Multi‑tool workflow against a single target

Create a /screenshots directory and reference images here once added.

Requirements

Kali Linux (Rolling recommended)

Python 3.x

Standard Kali repositories enabled

All tools used by this launcher are available directly through Kali’s package manager.

Installation
git clone https://github.com/yourusername/kali-master-pentest-launcher.git
cd kali-master-pentest-launcher
chmod +x kali_master_launcher.py
sudo ./kali_master_launcher.py

Usage

Launch the tool

Enter a target (IP address, domain, or URL)

Select the tool you want to run

Review the command

View results directly in the terminal

You can run multiple tools against the same target without restarting the program.

Project Philosophy

This tool is not designed to:

Automatically exploit systems

Bypass authorization

Hide user activity

Act as malware

It is designed to:

Improve workflow

Support learning

Standardize command usage

Assist authorized security testing

Legal & Ethical Notice

This tool must only be used on systems:

You own

You have explicit written permission to test

Legal training environments (labs, ranges, CTFs)

Unauthorized use against real‑world systems may be illegal and unethical.

The user is fully responsible for compliance with applicable laws.

Customization

The script is intentionally straightforward:

Add new tools by extending the menu dictionary

Modify default flags or wordlists

Adapt it to your personal workflow

Use it as a teaching or demo aid

This project is meant to grow with the user.

Contributing

Contributions are welcome.

If you want to contribute:

Fork the repository

Create a feature branch

Keep changes readable and documented

Avoid adding automated exploitation logic

Submit a pull request with a clear description

Suggested contribution ideas:

Additional tools

Improved input validation

Reporting features

UI/UX improvements

Documentation updates

Versioning & Releases
v1.0.0

Initial public release

40+ Kali tools supported

Menu‑based launcher

Transparent command execution

Future releases may include:

GUI version

Auto‑generated reports

Beginner / Advanced modes

Tool recommendations

Kali startup integration

Disclaimer

This project is provided as‑is for educational and authorized security testing purposes only.

The author assumes no responsibility for misuse.
