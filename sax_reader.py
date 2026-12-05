from pathlib import Path
import xml.sax
from xml.sax.handler import feature_namespaces

NAMESPACE = "http://example.edu/ipt1"
BASE_DIR = Path(__file__).resolve().parent
XML_FILE = BASE_DIR / "Data" / "students.xml"


class StudentSAXHandler(xml.sax.ContentHandler):
    def __init__(self):
        super().__init__()
        self.current_tag = None
        self.buffer = []
        self.current_student = {}
        self.count = 0

    def startElementNS(self, name, qname, attrs):
        uri, localname = name
        if uri != NAMESPACE:
            return

        if localname == "student":
            self.current_student = {
                "id": attrs.get((None, "id"), ""),
                "program": attrs.get((None, "program"), ""),
                "name": "",
                "grade": "",
            }
        elif localname in ("name", "grade"):
            self.current_tag = localname
            self.buffer = []

    def characters(self, content):
        if self.current_tag in ("name", "grade"):
            self.buffer.append(content)

    def endElementNS(self, name, qname):
        uri, localname = name
        if uri != NAMESPACE:
            return

        if localname in ("name", "grade"):
            self.current_student[localname] = "".join(self.buffer).strip()
            self.current_tag = None
            self.buffer = []
        elif localname == "student":
            self.count += 1
            print(f"Student ID : {self.current_student['id']}")
            print(f"Name       : {self.current_student['name']}")
            print(f"Program    : {self.current_student['program']}")
            print(f"Grade      : {self.current_student['grade']}")
            print("-" * 35)
            self.current_student = {}


def main():
    try:
        if not XML_FILE.exists():
            raise FileNotFoundError(f"XML file not found: {XML_FILE}")

        parser = xml.sax.make_parser()
        parser.setFeature(feature_namespaces, True)
        handler = StudentSAXHandler()
        parser.setContentHandler(handler)

        print("=== STUDENT RECORDS (SAX PARSER) ===")
        parser.parse(str(XML_FILE))
        print(f"Total student records processed: {handler.count}")

    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
    except xml.sax.SAXParseException as e:
        print(f"[ERROR] Invalid XML syntax: {e}")
    except OSError as e:
        print(f"[ERROR] File access error: {e}")


if __name__ == "__main__":
    main()