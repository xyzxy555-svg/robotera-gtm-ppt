"""Normalize editable PowerPoint typography, preserving symbols and image artwork."""
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
from lxml import etree as E

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
FONT = "Microsoft YaHei"

def normalize(path):
    buf = BytesIO()
    with ZipFile(path) as source, ZipFile(buf, "w", ZIP_DEFLATED) as target:
        for name in source.namelist():
            data = source.read(name)
            if name.startswith("ppt/") and name.endswith(".xml"):
                root = E.fromstring(data)
                for tag in ("latin","ea","cs","font"):
                    for node in root.iter(A+tag):
                        node.set("typeface", FONT)
                for tag in ("rPr","defRPr","endParaRPr"):
                    for props in root.iter(A+tag):
                        for family in ("latin","ea","cs"):
                            if props.find(A+family) is None:
                                node = E.Element(A+family, typeface=FONT)
                                pos = next((i for i,c in enumerate(props) if c.tag in
                                    [A+v for v in ("ea","cs","sym","hlinkClick","hlinkMouseOver","rtl","extLst")]
                                    and not (family=="cs" and c.tag==A+"ea")),len(props))
                                props.insert(pos,node)
                data = E.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
            target.writestr(name,data)
    path.write_bytes(buf.getvalue())
