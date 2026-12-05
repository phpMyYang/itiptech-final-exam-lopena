from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from lxml import etree as ET

NAMESPACE = {"ns": "http://example.edu/ipt1"}
BASE_DIR = Path(__file__).resolve().parent
XML_FILE = BASE_DIR / "Data" / "students.xml"
# XML_FILE = BASE_DIR / "Data" / "missing_students.xml"


def main():
    try:
        if not XML_FILE.exists():
            raise FileNotFoundError(f"XML file not found: {XML_FILE}")

        tree = ET.parse(str(XML_FILE))

        # 1. All student IDs and names
        print("=== ALL STUDENTS (ID & NAME) ===")
        all_students = tree.xpath("//ns:student", namespaces=NAMESPACE)
        for student in all_students:
            sid = student.xpath("string(@id)")
            name = student.xpath("string(ns:name)", namespaces=NAMESPACE)
            print(f"- {sid}: {name}")

        # 2. All students enrolled in BSIT
        bsit_students = tree.xpath("//ns:student[@program='BSIT']", namespaces=NAMESPACE)
        print(f"\n=== BSIT STUDENTS ({len(bsit_students)}) ===")
        for student in bsit_students:
            sid = student.xpath("string(@id)")
            name = student.xpath("string(ns:name)", namespaces=NAMESPACE)
            print(f"- {sid}: {name}")

        # 3. Total number of students
        total_students = int(tree.xpath("count(//ns:student)", namespaces=NAMESPACE))
        print(f"\nTotal Number of Students: {total_students}")

        # 4. Students with grades numerically below 1.75
        below_175 = tree.xpath(
            "//ns:student[number(ns:grade) < 1.75]", namespaces=NAMESPACE
        )
        print(f"\n=== STUDENTS WITH GRADES BELOW 1.75 ({len(below_175)}) ===")
        for student in below_175:
            sid = student.xpath("string(@id)")
            name = student.xpath("string(ns:name)", namespaces=NAMESPACE)
            grade = student.xpath("string(ns:grade)", namespaces=NAMESPACE)
            print(f"- {sid}: {name} (Grade: {grade})")

        # 5. Average grade
        grade_texts = tree.xpath("//ns:student/ns:grade/text()", namespaces=NAMESPACE)
        grades = [Decimal(g.strip()) for g in grade_texts]

        if grades:
            raw_avg = sum(grades) / Decimal(len(grades))
            rounded_avg = raw_avg.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            print(f"\nExact Average Grade    : {raw_avg}")
            print(f"Average Grade (2 dec.) : {rounded_avg}")
        else:
            print("\nNo grades found.")

    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
    except ET.XMLSyntaxError as e:
        print(f"[ERROR] XML syntax error: {e}")
    except (ValueError, OSError) as e:
        print(f"[ERROR] Processing error: {e}")


if __name__ == "__main__":
    main()