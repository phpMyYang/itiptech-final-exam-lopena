ITIPTECH FINAL PRACTICAL EXAMINATION
Integrated Python Student Records Processing and Backup System

ENVIRONMENT
- Operating System : Ubuntu 26.04.1 LTS (Linux 7.0.0-44-generic, x86_64)
- Editor           : Visual Studio Code
- Python Version   : Python 3.14.4 (isolated virtual environment: ~/itiptech-venv)

REQUIRED LIBRARY INSTALLATION
1. Create a Python virtual environment outside the project folder:
   python3 -m venv ~/itiptech-venv
   source ~/itiptech-venv/bin/activate
2. Install lxml:
   pip install lxml
(Standard library modules used: platform, os, getpass, pathlib, xml.sax, xml.dom.minidom, shutil, datetime, logging, hashlib, argparse, decimal.)

HOW TO RUN (From the project root directory)
1. System Inspection & Path Check:
   python system_info.py

2. XML Parsing (Namespace-Aware SAX and DOM):
   python sax_reader.py
   python dom_reader.py

3. XPath Queries & Summary Calculations:
   python xpath_report.py

4. XSLT Transformation to HTML Report:
   python transform_report.py
   (View report in browser: xdg-open Reports/students.html)

5. Safe Backup Program:
   - Preview only (dry-run): python safe_backup.py --mode dry-run
   - Actual backup copy:     python safe_backup.py --mode backup
   - Integrity verification: python safe_backup.py --verify

AUTOMATED BACKUP SCHEDULING CONFIGURATION
A. Ubuntu Linux Implementation (User Crontab - Demonstrated & Disabled After Test)
   Task Label : ITIPTECH_Practical_Backup_Demo
   Schedule   : Daily at 8:00 AM (0 8 * * *)
   Command    : cd /run/media/holy-face/Workspace/python-exam/ITIPTECH_FinalExam_Lopena && /home/holy-face/itiptech-venv/bin/python /run/media/holy-face/Workspace/python-exam/ITIPTECH_FinalExam_Lopena/safe_backup.py --mode backup
   Cleanup    : Entry commented out / removed via crontab -e after demonstration.

B. Windows Task Scheduler Equivalent (Written Configuration Reference)
   Task Name  : ITIPTECH_Practical_Backup_Demo
   Trigger    : Daily (8:00 AM)
   Action     : Start a program
   Program    : C:\Users\<username>\AppData\Local\Programs\Python\Python314\python.exe
   Arguments  : "C:\path\to\ITIPTECH_FinalExam_Lopena\safe_backup.py" --mode backup
   Start in   : C:\path\to\ITIPTECH_FinalExam_Lopena
   Cleanup    : Disable or delete task after demonstration.