#!/usr/bin/env python3

import os
import subprocess
import sys

SECLISTS = "/usr/share/seclists"

def run(cmd):
    print("\n[+] Command:\n" + cmd + "\n")
    subprocess.call(cmd, shell=True)

def banner():
    print("""
 _____    ____             _      _
|  ___|  / ___|  ___   ___(_) ___| |_ _   _ 
| |_ ____\___ \ / _ \ / __| |/ _ \ __| | | |
|  _|_____|__) | (_) | (__| |  __/ |_| |_| |
|_|      |____/ \___/ \___|_|\___|\__|\__, |
                                      |___/ 
==========================================================
                  KALI FULL TOOLS
			====
              FOR EDUCATIONAL PURPOSES 
                AUTHORIZED USE ONLY 
Git:@boluwatife06-bit  Email:boluwatife06-bit@proton.me
==========================================================
""")

def menu():
    print("""
--- RECON ---                     --- ENUMERATION ---              --- WEB ---                    
 1  Nmap Basic                     8  enum4linux                   16  WhatWeb
 2  Nmap Full TCP                  9  smbclient                    17  Nikto
 3  Nmap Vulnerabilities          10  snmpwalk                     18  Gobuster DIR
 4  Nmap UDP                      11  ldapsearch                   19  Gobuster DNS
 5  Masscan                       12  rpcclient                    20  FFUF
 6  Rustscan                      13  nbtscan                      21  WFuzz
 7  Ping Sweep                    14  FTP                          22  SQLMap
                                  15  SSH Banner                   23  Dirsearch
                                                                   24  HTTPX
====================================================================================

--- CREDENTIALS ---              --- NETWORK ---                   --- EXPLOIT --- 
25  Hydra SSH                     30  Netdiscover                   33  Searchsploit
26  Hydra HTTP                    31  ARP Scan                      34  Metasploit
27  Medusa SSH                    32  Tcpdump                       35  MSFVenom
28  Ncrack SSH
29  CrackMapExec SMB

====================================================================================

--- POST ---
36  LinPEAS
37  PSPY
38  Python HTTP Server
39  Netcat Listener
40  Whois
41  Traceroute
42  Dig

 0  Exit
""")

def main():
    os.system("clear")
    banner()
    target = input("Target (IP / domain / URL): ").strip()

    if not target:
        sys.exit("Target required.")

    while True:
        menu()
        c = input("Select: ").strip()

        cmds = {
            "1": f"nmap {target}",
            "2": f"nmap -p- -sC -sV {target}",
            "3": f"nmap --script vuln {target}",
            "4": f"nmap -sU {target}",
            "5": f"masscan {target} -p1-65535 --rate 1000",
            "6": f"rustscan -a {target}",
            "7": f"nmap -sn {target}/24",

            "8": f"enum4linux {target}",
            "9": f"smbclient -L //{target} -N",
            "10": f"snmpwalk -v2c -c public {target}",
            "11": f"ldapsearch -x -H ldap://{target}",
            "12": f"rpcclient -U \"\" {target}",
            "13": f"nbtscan {target}",
            "14": f"ftp {target}",
            "15": f"nmap -p22 --script ssh-hostkey {target}",

            "16": f"whatweb http://{target}",
            "17": f"nikto -h http://{target}",
            "18": f"gobuster dir -u http://{target} -w {SECLISTS}/Discovery/Web-Content/common.txt",
            "19": f"gobuster dns -d {target} -w {SECLISTS}/Discovery/DNS/subdomains-top1million-5000.txt",
            "20": f"ffuf -u http://{target}/FUZZ -w {SECLISTS}/Discovery/Web-Content/common.txt",
            "21": f"wfuzz -c -w {SECLISTS}/Discovery/Web-Content/common.txt http://{target}/FUZZ",
            "22": f"sqlmap -u http://{target} --batch",
            "23": f"dirsearch -u http://{target}",
            "24": f"httpx -u {target}",

            "25": f"hydra -l root -P {SECLISTS}/Passwords/Common-Credentials/10k-most-common.txt ssh://{target}",
            "26": f"hydra -l admin -P {SECLISTS}/Passwords/Common-Credentials/10k-most-common.txt {target} http-post-form",
            "27": f"medusa -h {target} -u root -P {SECLISTS}/Passwords/Common-Credentials/10k-most-common.txt -M ssh",
            "28": f"ncrack -p 22 --user root -P {SECLISTS}/Passwords/Common-Credentials/10k-most-common.txt {target}",
            "29": f"crackmapexec smb {target}",

            "30": "netdiscover -r 192.168.1.0/24",
            "31": f"arp-scan {target}",
            "32": f"tcpdump -i any host {target}",

            "33": "searchsploit",
            "34": "msfconsole",
            "35": "msfvenom -l payloads",

            "36": "wget https://github.com/carlospolop/PEASS-ng/releases/latest/download/linpeas.sh",
            "37": "wget https://github.com/DominicBreuker/pspy/releases/latest/download/pspy64",
            "38": "python3 -m http.server 8000",
            "39": "nc -lvnp 4444",
            "40": f"whois {target}",
            "41": f"traceroute {target}",
            "42": f"dig {target}"
        }

        if c == "0":
            sys.exit(0)

        if c in cmds:
            run(cmds[c])
        else:
            print("Invalid option.")

        input("\nPress ENTER to continue...")
        os.system("clear")
        banner()

if __name__ == "__main__":
    main()
