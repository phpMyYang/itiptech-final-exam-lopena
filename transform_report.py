from pathlib import Path
from lxml import etree as ET

BASE_DIR = Path(__file__).resolve().parent
XML_FILE = BASE_DIR / "Data" / "students.xml"
XSL_FILE = BASE_DIR / "Reports" / "students.xsl"
HTML_FILE = BASE_DIR / "Reports" / "students.html"


def main():
    try:
        if not XML_FILE.exists():
            raise FileNotFoundError(f"XML file not found: {XML_FILE}")
        if not XSL_FILE.exists():
            raise FileNotFoundError(f"XSLT stylesheet not found: {XSL_FILE}")

        xml_doc = ET.parse(str(XML_FILE))
        xsl_doc = ET.parse(str(XSL_FILE))

        transform = ET.XSLT(xsl_doc)
        result_tree = transform(xml_doc)

        HTML_FILE.parent.mkdir(parents=True, exist_ok=True)
        HTML_FILE.write_bytes(
            ET.tostring(result_tree, pretty_print=True, method="html", encoding="utf-8")
        )
        print(f"[SUCCESS] HTML report saved to: {HTML_FILE}")

    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
    except (ET.XMLSyntaxError, ET.XSLTParseError, ET.XSLTApplyError) as e:
        print(f"[ERROR] XML/XSLT transformation error: {e}")
    except OSError as e:
        print(f"[ERROR] File I/O error: {e}")


if __name__ == "__main__":
    main()