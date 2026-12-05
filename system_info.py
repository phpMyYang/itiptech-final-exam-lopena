import getpass
import os
import platform
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def main():
    print("=== SYSTEM INFORMATION ===")
    print(f"Operating System  : {platform.system()}")
    print(f"OS Release        : {platform.release()}")
    print(f"OS Version        : {platform.version()}")
    print(f"Architecture      : {platform.machine()}")
    print(f"Python Version    : {platform.python_version()}")
    print(f"Logged-in Account : {getpass.getuser()}")
    print(f"Working Directory : {os.getcwd()}")

    print("\n=== PROJECT FOLDER & FILE CHECK ===")
    paths_to_check = [
        BASE_DIR / "Data",
        BASE_DIR / "Data" / "students.xml",
        BASE_DIR / "Reports",
        BASE_DIR / "Backups",
        BASE_DIR / "Logs",
    ]

    for path in paths_to_check:
        rel_path = path.relative_to(BASE_DIR)
        if path == BASE_DIR / "Reports" and not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            print(f"{str(rel_path):<20} : CREATED AUTOMATICALLY")
        else:
            status = "EXISTS" if path.exists() else "MISSING"
            print(f"{str(rel_path):<20} : {status}")


if __name__ == "__main__":
    main()