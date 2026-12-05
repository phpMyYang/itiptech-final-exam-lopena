from pathlib import Path
from xml.dom import minidom
from xml.parsers.expat import ExpatError

NAMESPACE = "http://example.edu/ipt1"
BASE_DIR = Path(__file__).resolve().parent
XML_FILE = BASE_DIR / "Data" / "students.xml"


def get_child_text(parent, tag_name):
    elements = parent.getElementsByTagNameNS(NAMESPACE, tag_name)
    if not elements:
        return ""
    return "".join(
        node.data for node in elements[0].childNodes if node.nodeType == node.TEXT_NODE
    ).strip()


def main():
    try:
        if not XML_FILE.exists():
            raise FileNotFoundError(f"XML file not found: {XML_FILE}")

        doc = minidom.parse(str(XML_FILE))
        students = doc.getElementsByTagNameNS(NAMESPACE, "student")

        print("=== STUDENT RECORDS (DOM PARSER) ===")
        for student in students:
            student_id = student.getAttribute("id")
            program = student.getAttribute("program")
            name = get_child_text(student, "name")
            grade = get_child_text(student, "grade")

            print(f"Student ID : {student_id}")
            print(f"Name       : {name}")
            print(f"Program    : {program}")
            print(f"Grade      : {grade}")
            print("-" * 35)

        print(f"Total student records processed: {len(students)}")

    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
    except ExpatError as e:
        print(f"[ERROR] Invalid XML syntax: {e}")
    except OSError as e:
        print(f"[ERROR] File access error: {e}")


if __name__ == "__main__":
    main()