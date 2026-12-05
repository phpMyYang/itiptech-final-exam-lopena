import argparse
import datetime
import hashlib
import logging
from pathlib import Path
import shutil

BASE_DIR = Path(__file__).resolve().parent
SOURCE_FOLDERS = ["Data", "Reports"]
BACKUP_DIR = BASE_DIR / "Backups"
LOG_DIR = BASE_DIR / "Logs"
LOG_FILE = LOG_DIR / "backup.log"


def setup_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=str(LOG_FILE),
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def compute_sha256(file_path: Path) -> str:
    hasher = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def collect_source_files():
    selected_files = []
    errors = 0

    for folder_name in SOURCE_FOLDERS:
        folder_path = BASE_DIR / folder_name
        if not folder_path.exists() or not folder_path.is_dir():
            msg = f"Source folder missing or invalid directory: {folder_path}"
            print(f"[ERROR] {msg}")
            logging.error(msg)
            errors += 1
            continue

        for item in sorted(folder_path.rglob("*")):
            if item.is_file():
                selected_files.append(item)

    return selected_files, errors


def run_backup(dry_run: bool):
    setup_logging()
    run_timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mode_label = "DRY-RUN" if dry_run else "ACTUAL BACKUP"

    print(f"=== SAFE BACKUP SYSTEM ({mode_label}) ===")
    print(f"Run Time : {run_timestamp}")
    print(f"Base Dir : {BASE_DIR}\n")

    logging.info("==================================================")
    logging.info("Backup started | Mode: %s | Time: %s", mode_label, run_timestamp)

    selected_files, failed = collect_source_files()

    print("Files selected for backup:")
    if not selected_files:
        print("  (No files found)")
        logging.warning("No files found in source folders.")
    else:
        for f in selected_files:
            rel = f.relative_to(BASE_DIR)
            print(f"  - {rel}")
            logging.info("Selected file: %s", rel)

    print()
    copied = 0
    skipped = 0

    if dry_run:
        print("[DRY-RUN PREVIEW] No files will be copied.")
        for src_file in selected_files:
            rel = src_file.relative_to(BASE_DIR)
            dest_file = BACKUP_DIR / rel
            if dest_file.exists():
                print(f"  [WOULD SKIP - EXISTS] {rel} -> Backups/{rel}")
            else:
                print(f"  [WOULD COPY]          {rel} -> Backups/{rel}")
        logging.info(
            "Dry-run completed | Previewed: %d | Errors: %d",
            len(selected_files),
            failed,
        )
        print(f"\nDry-run complete. Total files previewed: {len(selected_files)}")
        return

    try:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    except (PermissionError, OSError) as e:
        msg = f"Cannot prepare Backups folder: {e}"
        print(f"[ERROR] {msg}")
        logging.error(msg)
        return

    for src_file in selected_files:
        rel = src_file.relative_to(BASE_DIR)
        dest_file = BACKUP_DIR / rel

        try:
            if not src_file.exists():
                raise FileNotFoundError(f"Source file missing: {src_file}")

            if dest_file.exists():
                msg = f"Skipped (destination already exists): {rel}"
                print(f"[SKIPPED] {msg}")
                logging.warning(msg)
                skipped += 1
                continue

            dest_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dest_file)
            msg = f"Copied successfully: {rel} -> Backups/{rel}"
            print(f"[COPIED]  {msg}")
            logging.info(msg)
            copied += 1

        except FileNotFoundError as e:
            print(f"[ERROR] FileNotFoundError on {rel}: {e}")
            logging.error("FileNotFoundError on %s: %s", rel, e)
            failed += 1
        except PermissionError as e:
            print(f"[ERROR] PermissionError on {rel}: {e}")
            logging.error("PermissionError on %s: %s", rel, e)
            failed += 1
        except OSError as e:
            print(f"[ERROR] OSError on {rel}: {e}")
            logging.error("OSError on %s: %s", rel, e)
            failed += 1

    status = "COMPLETED WITH ERRORS" if failed > 0 else "COMPLETED SUCCESSFULLY"
    print("\n=== BACKUP SUMMARY ===")
    print(f"Files Copied : {copied}")
    print(f"Files Skipped: {skipped}")
    print(f"Files Failed : {failed}")
    print(f"Status       : {status}")

    logging.info(
        "Backup finished | Status: %s | Copied: %d | Skipped: %d | Failed: %d",
        status,
        copied,
        skipped,
        failed,
    )


def verify_backups():
    print("=== BACKUP INTEGRITY VERIFICATION (SIZE & SHA-256) ===")
    selected_files, _ = collect_source_files()
    all_ok = True

    for src_file in selected_files:
        rel = src_file.relative_to(BASE_DIR)
        dest_file = BACKUP_DIR / rel

        if not dest_file.exists():
            print(f"[MISSING] {rel} -> No backup copy found.")
            all_ok = False
            continue

        src_size = src_file.stat().st_size
        dst_size = dest_file.stat().st_size
        src_hash = compute_sha256(src_file)
        dst_hash = compute_sha256(dest_file)

        match = (src_size == dst_size) and (src_hash == dst_hash)
        tag = "MATCH" if match else "MISMATCH"
        if not match:
            all_ok = False

        print(f"[{tag}] {rel}")
        print(f"  Size   : Original={src_size} bytes | Backup={dst_size} bytes")
        print(f"  SHA256 : {src_hash}")

    print("\nVerification Result:", "ALL VERIFIED" if all_ok else "ISSUES FOUND")


def main():
    parser = argparse.ArgumentParser(
        description="Safe Backup Program for ITIPTECH Final Practical Examination"
    )
    parser.add_argument(
        "--mode",
        choices=["dry-run", "backup"],
        default="dry-run",
        help="Select 'dry-run' (preview only) or 'backup' (copy files).",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Verify backup files against originals using file size and SHA-256.",
    )
    args = parser.parse_args()

    if args.verify:
        verify_backups()
    else:
        run_backup(dry_run=(args.mode == "dry-run"))


if __name__ == "__main__":
    main()