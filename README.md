# ITIPTECH Final Practical Examination

## Integrated Python Student Records Processing and Backup System

A cross-platform Python 3 application developed to inspect the host operating system, parse namespace-aware XML student records using **SAX** and **DOM**, query and calculate academic statistics using **XPath**, generate an HTML report via **XSLT**, and perform verified, non-destructive backups with dry-run preview, duplicate protection, logging, and automated scheduling.

---

## Project Folder Structure

```text
ITIPTECH_FinalExam_Lopena/
├── Data/
│   └── students.xml          # Original supplied XML source (unchanged)
├── Reports/
│   ├── students.xsl          # XSLT stylesheet for HTML report generation
│   └── students.html         # Generated Student Academic Report
├── Backups/                  # Verified backup copies of Data/ and Reports/
├── Logs/
│   └── backup.log            # Timestamped backup activity, skips, and errors
├── Screenshots/              # Execution, browser, error-test, and schedule evidence
├── system_info.py            # Part A: System inspection and folder verification
├── sax_reader.py             # Part B1: Namespace-aware SAX XML reader
├── dom_reader.py             # Part B2: Namespace-aware DOM XML reader
├── xpath_report.py           # Part C1: XPath queries and grade statistics
├── transform_report.py       # Part C3: XSLT-to-HTML report generator
├── safe_backup.py            # Part D: Safe backup, dry-run, logging, and SHA-256 verification
├── test_record.txt           # Part E: 11 documented test cases and results
├── README.txt                # Plain-text submission documentation
└── README.md                 # Full documentation (Linux/Windows setup & defense notes)
```

---

## Prerequisites

- **Python 3.x** (tested on Python 3.14.4)
- **Visual Studio Code** with the **Python (Microsoft)** extension
- **Standard Library Modules (built-in):** `platform`, `os`, `getpass`, `pathlib`, `xml.sax`, `xml.dom.minidom`, `shutil`, `datetime`, `logging`, `hashlib`, `argparse`, `decimal`
- **Third-Party Library:** `lxml`

---

## Phase 1: Environment & VS Code Setup

> **Best Practice:** Create the Python virtual environment (`itiptech-venv`) **outside** the project folder so it is never accidentally included in the submission `.zip` archive. Do not pre-create `Reports/` so `system_info.py` can demonstrate automatic folder creation.

### Option A: Linux (Ubuntu + VS Code)

1. **Create the project folder and empty files:**
   ```bash
   mkdir -p ITIPTECH_FinalExam_Lopena/{Data,Backups,Logs,Screenshots}
   cd ITIPTECH_FinalExam_Lopena
   touch Data/students.xml system_info.py sax_reader.py dom_reader.py xpath_report.py transform_report.py safe_backup.py test_record.txt README.txt
   ```
2. **Create an isolated virtual environment and install `lxml`** (avoids Ubuntu's `externally-managed-environment` error without using `sudo`):
   ```bash
   python3 -m venv ~/itiptech-venv
   ~/itiptech-venv/bin/python -m pip install lxml
   ```
   _(If `ensurepip is not available`, install `sudo apt update && sudo apt install -y python3-venv` first, then re-run.)_
3. **Open the folder in VS Code:**
   ```bash
   code .
   ```
4. **Configure VS Code:**
   - Click **Restricted Mode** (lower-left) and select **Trust**.
   - Press `Ctrl + Shift + P` → **Python: Select Interpreter** → **Enter interpreter path...** → `/home/<username>/itiptech-venv/bin/python`.
   - Open the integrated terminal (`` Ctrl + ` ``) and confirm `(itiptech-venv)` is active (if not, run `source ~/itiptech-venv/bin/activate`).

### Option B: Windows (Windows 10/11 + VS Code)

1. **Create the project folder and empty files (PowerShell):**
   _(Use a local folder such as `Documents`; do not use system directories, network shares, or external drives.)_
   ```powershell
   mkdir ITIPTECH_FinalExam_Lopena\Data, ITIPTECH_FinalExam_Lopena\Backups, ITIPTECH_FinalExam_Lopena\Logs, ITIPTECH_FinalExam_Lopena\Screenshots
   cd ITIPTECH_FinalExam_Lopena
   New-Item Data\students.xml, system_info.py, sax_reader.py, dom_reader.py, xpath_report.py, transform_report.py, safe_backup.py, test_record.txt, README.txt -ItemType File
   ```
2. **Create an isolated virtual environment and install `lxml`:**
   ```powershell
   python -m venv $HOME\itiptech-venv
   & "$HOME\itiptech-venv\Scripts\python.exe" -m pip install lxml
   ```
3. **Open the folder in VS Code:**
   ```powershell
   code .
   ```
4. **Configure VS Code:**
   - Trust the workspace if prompted.
   - Press `Ctrl + Shift + P` → **Python: Select Interpreter** → select `C:\Users\<username>\itiptech-venv\Scripts\python.exe`.
   - Open the integrated terminal (`` Ctrl + ` ``). If PowerShell blocks `Activate.ps1`, switch the terminal profile to **Command Prompt (`cmd`)** and run:
     ```cmd
     %USERPROFILE%\itiptech-venv\Scripts\activate.bat
     ```

### Verify Installation (Linux & Windows)

```bash
python -c "import lxml.etree; print(lxml.etree.__version__)"
```

Expected result: Prints the installed `lxml` version number without errors.

---

## Phase 2: Step-by-Step Execution & Testing (Parts A–E)

All Python scripts use `pathlib` and run identically on Linux and Windows from inside `ITIPTECH_FinalExam_Lopena/`.

### Part A: System Inspection (`system_info.py`)

1. Save the supplied XML dataset into `Data/students.xml` (do not modify this file afterward).
2. Run:
   ```bash
   python system_info.py
   ```
3. **Expected Output:** Displays OS name, release/version, architecture, Python version, logged-in account, and current working directory. Confirms `Data`, `Data/students.xml`, `Backups`, and `Logs` exist, and prints `Reports : CREATED AUTOMATICALLY`.
4. **Screenshot:** `Screenshots/01_system_info.png`

### Part B: XML Parsing (`sax_reader.py` & `dom_reader.py`)

1. Run the SAX reader:
   ```bash
   python sax_reader.py
   ```
2. Run the DOM reader:
   ```bash
   python dom_reader.py
   ```
3. **Expected Output:** Both scripts display the exact same **6 student records** (`2026-001` through `2026-006`) with ID, Name, Program, and Grade, ending with `Total student records processed: 6`.
4. **Screenshots:** `Screenshots/02_sax_reader.png` and `Screenshots/03_dom_reader.png`

### Part C: XPath Queries & XSLT HTML Report

1. Run the XPath report:
   ```bash
   python xpath_report.py
   ```

   - **Expected Output:** `6` total students, `4` BSIT students, `3` students with grades below `1.75` (`2026-001`, `2026-004`, `2026-006`), exact average `1.625`, displayed as `1.63`.
   - **Screenshot:** `Screenshots/04_xpath_report.png`
2. Save `Reports/students.xsl` and run the XSLT transformation:
   ```bash
   python transform_report.py
   ```
3. Open the generated HTML report in a web browser:
   - **Linux:** `xdg-open Reports/students.html`
   - **Windows:** `start Reports\students.html`
   - **Expected Output:** Web page titled **Student Academic Report** displaying a 4-column table (`Student ID`, `Student Name`, `Program`, `Grade`) with all 6 students and `Total Student Records: 6`.
   - **Screenshot:** `Screenshots/05_html_report.png`

### Part D: Safe Backup Program (`safe_backup.py`)

1. **Dry-Run Preview (must not copy files):**
   - **Linux:** `python safe_backup.py --mode dry-run && ls -la Backups`
   - **Windows:** `python safe_backup.py --mode dry-run && dir Backups`
   - **Expected Output:** Previews 3 files (`Data/students.xml`, `Reports/students.html`, `Reports/students.xsl`); `Backups/` remains empty.
   - **Screenshot:** `Screenshots/06_backup_dryrun.png`
2. **Actual Backup + Duplicate Protection Test:**
   ```bash
   python safe_backup.py --mode backup
   python safe_backup.py --mode backup
   ```

   - **Expected Output:** First run reports `Copied: 3, Skipped: 0, Failed: 0`. Second run skips all existing files (`Copied: 0, Skipped: 3, Failed: 0`) without overwriting.
   - **Screenshot:** `Screenshots/07_backup_actual.png`
3. **Integrity Verification (Size + SHA-256) & Log Inspection:**
   - **Linux:** `python safe_backup.py --verify && cat Logs/backup.log`
   - **Windows (CMD):** `python safe_backup.py --verify && type Logs\backup.log`
   - **Windows (PowerShell):** `python safe_backup.py --verify; Get-Content Logs\backup.log`
   - **Expected Output:** All 3 files return `[MATCH]` for byte size and SHA-256 hash; `Logs/backup.log` shows timestamps, selected files, copies, skip warnings, and completion status.
   - **Screenshot:** `Screenshots/08_backup_verify_p1.png` / `08_backup_verify_p2.png`

### Part E: Controlled Error Test & `test_record.txt`

1. Temporarily change `students.xml` to `missing_students.xml` inside `xpath_report.py`, save, and run:
   ```bash
   python xpath_report.py
   ```

   - **Expected Output:** Cleanly catches `FileNotFoundError` and prints `[ERROR] XML file not found: ...` with no unhandled traceback.
   - **Screenshot:** `Screenshots/09_error_test.png`
2. **Restore** `students.xml` immediately in `xpath_report.py`, save, and re-run `python xpath_report.py` to confirm normal operation.
3. Record all 11 test cases (`PASS`/`FAIL`), actual outputs, byte sizes, and SHA-256 hashes in `test_record.txt`.

---

## Phase 3: Automated Backup Scheduling & Cleanup (Part F)

> **Security Rule:** Use ordinary user permissions only. Never request unauthorized administrator privileges or bypass system restrictions. Always disable or delete the demo task after verification.

### Option A: Linux (`cron`)

1. Confirm the `cron` daemon is active and retrieve absolute paths:
   ```bash
   systemctl is-active cron
   which python
   pwd
   ```
2. Edit the user crontab:
   ```bash
   crontab -e
   ```
3. Append the daily backup task at the bottom (replace paths with your actual paths):
   ```cron
   # ITIPTECH_Practical_Backup_Demo
   0 8 * * * cd /path/to/ITIPTECH_FinalExam_Lopena && /home/<user>/itiptech-venv/bin/python /path/to/ITIPTECH_FinalExam_Lopena/safe_backup.py --mode backup
   ```
4. Display the configured job and capture evidence (`Screenshots/10_schedule_cron.png`):
   ```bash
   crontab -l
   ```
5. **Cleanup:** Re-open `crontab -e`, comment out (`#`) or remove the cron line, save, and confirm with `crontab -l`.

### Option B: Windows (Task Scheduler)

1. Locate your Python executable:
   ```cmd
   where python
   ```
2. Open **Task Scheduler** → click **Create Basic Task...**
3. Configure the task:
   - **Name:** `ITIPTECH_Practical_Backup_Demo`
   - **Trigger:** `Daily` (e.g., 8:00 AM)
   - **Action:** `Start a program`
   - **Program/script:** `C:\Users\<user>\itiptech-venv\Scripts\python.exe` (or full path to `python.exe`)
   - **Add arguments:** `"C:\path\to\ITIPTECH_FinalExam_Lopena\safe_backup.py" --mode backup`
   - **Start in:** `C:\path\to\ITIPTECH_FinalExam_Lopena`
4. Review and capture a screenshot of the task settings (`Screenshots/10_schedule_task.png`).
5. With instructor permission, right-click the task → **Run** once to verify execution in `Logs/backup.log`.
6. **Cleanup:** Right-click `ITIPTECH_Practical_Backup_Demo` → **Disable** or **Delete**.
   _(If Task Scheduler is restricted on a lab machine, inform the instructor and submit the written configuration above.)_

---

## Phase 4: Clean Packaging & Submission Audit

Move to the parent directory of `ITIPTECH_FinalExam_Lopena` before archiving, and exclude temporary cache/IDE folders (`__pycache__`, `*.pyc`, `.vscode`).

### Linux

```bash
cd /path/to/parent-directory
rm -f ITIPTECH_FinalExam_Lopena.zip
zip -r ITIPTECH_FinalExam_Lopena.zip ITIPTECH_FinalExam_Lopena -x "*/__pycache__/*" "*.pyc" "*/.vscode/*"
unzip -l ITIPTECH_FinalExam_Lopena.zip
```

### Windows (PowerShell)

```powershell
cd C:\path\to\parent-directory
Get-ChildItem -Path ITIPTECH_FinalExam_Lopena -Recurse -Include "__pycache__", ".vscode" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Compress-Archive -Path ITIPTECH_FinalExam_Lopena -DestinationPath ITIPTECH_FinalExam_Lopena.zip -Force
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::OpenRead("$PWD\ITIPTECH_FinalExam_Lopena.zip").Entries | Select-Object FullName, Length
```

---

## Quick Reference: Linux vs. Windows Commands

| Task             | Linux (Ubuntu)                        | Windows (CMD / PowerShell)                             |
| :--------------- | :------------------------------------ | :----------------------------------------------------- |
| Create `venv`    | `python3 -m venv ~/itiptech-venv`     | `python -m venv $HOME\itiptech-venv`                   |
| Activate `venv`  | `source ~/itiptech-venv/bin/activate` | `%USERPROFILE%\itiptech-venv\Scripts\activate.bat`     |
| Install `lxml`   | `python -m pip install lxml`          | `python -m pip install lxml`                           |
| Open HTML Report | `xdg-open Reports/students.html`      | `start Reports\students.html`                          |
| List Directory   | `ls -la Backups`                      | `dir Backups`                                          |
| Read Log File    | `cat Logs/backup.log`                 | `type Logs\backup.log` / `Get-Content Logs\backup.log` |
| Find Python Path | `which python`                        | `where python`                                         |
| Scheduler        | `crontab -e` / `crontab -l`           | Windows Task Scheduler (`Create Basic Task`)           |
| Clean `.zip`     | `zip -r ... -x "*/__pycache__/*"`     | `Compress-Archive` (after removing `__pycache__`)      |

---

## Oral Defense & Code Explanation Reviewer Notes

Use these file-by-file talking points if the instructor asks you to explain your implementation or defend design decisions during the examination.

### 1. `system_info.py` — OS Scripting Fundamentals

- **Purpose:** Inspects the runtime machine environment and verifies that required project directories and source files exist before running other scripts.
- **Key Modules & Why:**
  - `platform` gathers OS name, kernel release/version, CPU architecture, and Python version.
  - `getpass.getuser()` safely retrieves the current logged-in account across both Linux and Windows.
  - `os.getcwd()` prints the active working directory.
  - `pathlib.Path(__file__).resolve().parent` anchors all checks to the script's own folder so paths work reliably regardless of OS path separators (`/` vs `\`) or where the terminal was launched.
- **Auto-Create Logic:** Checks `BASE_DIR / "Reports"` and calls `.mkdir(parents=True, exist_ok=True)` automatically if it does not exist yet.

### 2. `sax_reader.py` — Event-Driven, Namespace-Aware SAX Parsing

- **Purpose:** Reads `Data/students.xml` sequentially as a stream without loading the entire XML document into memory.
- **How It Works:**
  - Enables `xml.sax.handler.feature_namespaces` on the parser so `startElementNS` and `endElementNS` receive `(uri, localname)` tuples instead of raw tag names.
  - Validates `uri == "http://example.edu/ipt1"` to ensure elements belong to the expected default namespace.
  - Extracts `id` and `program` attributes when `<student>` opens using `attrs.get((None, "id"))` (attributes without prefixes have `None` as their namespace URI in XML).
  - **Character Buffering:** Because SAX is allowed to split text nodes across multiple `characters()` callbacks, `self.buffer` collects all chunks in a list and joins them with `"".join(self.buffer).strip()` only when `</name>` or `</grade>` closes.
- **Error Handling:** Catches `FileNotFoundError`, `SAXParseException` (malformed XML), and `OSError`.

### 3. `dom_reader.py` — Tree-Based, Namespace-Aware DOM Parsing

- **Purpose:** Parses `Data/students.xml` into an in-memory tree using `xml.dom.minidom` and extracts the same 6 records for cross-verification against SAX.
- **How It Works:**
  - Uses `doc.getElementsByTagNameNS("http://example.edu/ipt1", "student")` to locate all `<student>` nodes inside the default namespace.
  - Uses `getAttribute("id")` and `getAttribute("program")` for attributes, and a helper function (`get_child_text`) that calls `getElementsByTagNameNS` on each student node and concatenates its `TEXT_NODE` children.
  - Prints the total record count using `len(students)`.
- **SAX vs. DOM Talking Point:** SAX is memory-efficient and ideal for very large XML streams because it processes events one at a time, while DOM loads the full tree into RAM, making random navigation and querying easier for small-to-medium files.

### 4. `xpath_report.py` — XPath Querying & Exact Numeric Processing

- **Purpose:** Performs targeted filtering, counting, and grade calculations on `Data/students.xml` using `lxml.etree`.
- **How It Works:**
  - Maps the default namespace URI to a prefix (`NAMESPACE = {"ns": "http://example.edu/ipt1"}`) because XPath 1.0 treats unprefixed element names as belonging to _no_ namespace.
  - Key XPath expressions:
    - All students: `//ns:student`
    - BSIT students: `//ns:student[@program='BSIT']`
    - Total count: `count(//ns:student)`
    - Grades below 1.75: `//ns:student[number(ns:grade) < 1.75]` (uses `number()` for numeric rather than string comparison)
  - **Precision & Rounding Talking Point:** Uses Python's `Decimal` with `ROUND_HALF_UP` to compute the average grade. The exact average is `9.75 / 6 = 1.625`; Python's built-in `round()` / float formatting uses banker's rounding (round-half-to-even), which would display `1.62`, whereas `ROUND_HALF_UP` accurately produces the required `1.63`.

### 5. `Reports/students.xsl` & `transform_report.py` — XSLT to HTML Transformation

- **Purpose:** Separates presentation from data by transforming the unchanged `Data/students.xml` into a styled, browser-readable HTML report (`Reports/students.html`).
- **How `students.xsl` Works:**
  - Declares both the XSLT namespace (`xmlns:xsl`) and the source data namespace (`xmlns:ns="http://example.edu/ipt1"`), with `exclude-result-prefixes="ns"` to keep the generated HTML clean.
  - Matches the root element via `<xsl:template match="/ns:students">`, loops through every `<student>` with `<xsl:for-each select="ns:student">`, outputs one table row per student (`@id`, `ns:name`, `@program`, `ns:grade`), and displays the total using `count(ns:student)`.
- **How `transform_report.py` Works:**
  - Parses both XML and XSL via `lxml.etree.parse()`, compiles the stylesheet using `ET.XSLT(xsl_doc)`, applies it to the XML tree, and writes UTF-8 pretty-printed HTML to `Reports/students.html` while keeping `Data/students.xml` untouched.

### 6. `safe_backup.py` — Controlled, Verified, Non-Destructive Backup

- **Purpose:** Safely backs up `Data/` and `Reports/` into `Backups/` inside the project folder with safety guardrails and audit logs.
- **Key Features & Design Choices:**
  - **Safe Default Mode (`argparse`):** Defaults to `--mode dry-run` so accidentally running the script without flags only previews files and never writes to disk. Actual copying requires explicitly passing `--mode backup`.
  - **Path Validation:** Checks `folder_path.exists()` and `folder_path.is_dir()` before enumerating files; all operations stay strictly inside `BASE_DIR`.
  - **Duplicate Protection:** Checks `if dest_file.exists():` before every copy. Existing backups are skipped and logged as `WARNING` rather than overwritten.
  - **Metadata Preservation:** Uses `shutil.copy2()` instead of `shutil.copy()` to preserve file timestamps and metadata.
  - **Exception Handling:** Explicitly catches `FileNotFoundError`, `PermissionError`, and `OSError` per file so a single failure is logged and counted without crashing the rest of the backup run.
  - **Logging:** Writes timestamped entries (start time, mode, selected files, copied files, skipped duplicates, errors, and final summary counts) to `Logs/backup.log`.
  - **Integrity Verification (`--verify`):** Compares both byte size (`stat().st_size`) and **SHA-256 cryptographic hash** (`hashlib.sha256`) between each source file and its backup copy to prove zero data corruption.

### 7. Common Instructor Q&A Quick Answers

- **Q: Why did you need a namespace in SAX, DOM, XPath, and XSLT?**
  - **A:** Because `<students xmlns="http://example.edu/ipt1">` places the root and all child elements in a default namespace. Without namespace-aware methods or a prefix mapping, parsers and XPath/XSLT queries return zero matches.
- **Q: Why didn't you put your virtual environment inside the exam folder?**
  - **A:** A `venv` contains thousands of OS-specific files and absolute paths that bloat the `.zip` archive and break portability on another computer. Keeping it outside keeps the submission clean and compliant with the folder structure guidelines.
- **Q: Why did you use `cron` instead of Windows Task Scheduler?**
  - **A:** The development machine runs Ubuntu Linux, where user-level `cron` is the native, non-root equivalent of Windows Task Scheduler. Both the demonstrated `cron` setup and the equivalent Windows Task Scheduler configuration are documented, and the temporary job was disabled immediately after verification.
- **Q: How do you know the backup files are identical to the originals?**
  - **A:** Running `python safe_backup.py --verify` compares both file size in bytes and the SHA-256 hash of every original file against its backup copy; all three files returned `[MATCH]` (e.g., `Data/students.xml` matched at `757 bytes`).
