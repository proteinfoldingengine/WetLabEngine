from pathlib import Path
import hashlib
import json
import re
import zipfile
from lxml import etree as E

ROOT = Path(__file__).parent
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
W = "{" + NS["w"] + "}"
R = "{" + NS["r"] + "}"

def xml_text(element):
    bits = []
    for x in element.iter():
        if x.tag == W + "t":
            bits.append(x.text or "")
        elif x.tag in (W + "br", W + "cr", W + "tab"):
            bits.append(" ")
        elif x.tag == W + "footnoteReference":
            bits.append("[^" + x.get(W + "id") + "]")
    return "".join(bits)

def normal(s):
    s = re.sub(r"^#{1,6}\s+", "", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    return " ".join(s.split())

md = (ROOT / "README.md").read_text()
body, notes_part = md.split("\n[^1]:", 1)
notes_part = "[^1]:" + notes_part
md_paras = [normal(b) for b in re.split(r"\n\s*\n", body.strip())]
md_notes = {int(m.group(1)): normal(m.group(2)) for m in re.finditer(r"(?ms)^\[\^(\d+)\]:\s*(.*?)(?=^\[\^\d+\]:|\Z)", notes_part)}
md_body_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
md_note_links = {int(m.group(1)): re.findall(r"\[([^\]]+)\]\(([^)]+)\)", m.group(2)) for m in re.finditer(r"(?ms)^\[\^(\d+)\]:\s*(.*?)(?=^\[\^\d+\]:|\Z)", notes_part)}

with zipfile.ZipFile(ROOT / "Genesis_Pin_Working_Hypothesis.docx") as z:
    document = E.fromstring(z.read("word/document.xml"))
    notes = E.fromstring(z.read("word/footnotes.xml"))
    doc_rels = {e.get("Id"): e.get("Target") for e in E.fromstring(z.read("word/_rels/document.xml.rels"))}
    note_rels = {e.get("Id"): e.get("Target") for e in E.fromstring(z.read("word/_rels/footnotes.xml.rels"))}

doc_paras = [normal(xml_text(p)) for p in document.xpath("//w:body/w:p", namespaces=NS)]
doc_paras = [x for x in doc_paras if x]
doc_notes = {int(n.get(W + "id")): normal(xml_text(n)) for n in notes if int(n.get(W + "id")) > 0}
doc_body_links = [(normal(xml_text(e)), doc_rels[e.get(R + "id")]) for e in document.xpath("//w:hyperlink[@r:id]", namespaces=NS)]
doc_note_links = {int(n.get(W + "id")): [(normal(xml_text(e)), note_rels[e.get(R + "id")]) for e in n.xpath(".//w:hyperlink[@r:id]", namespaces=NS)] for n in notes if int(n.get(W + "id")) > 0}

differences = []
if len(md_paras) != len(doc_paras):
    differences.append({"kind": "paragraph_count", "markdown": len(md_paras), "docx": len(doc_paras)})
for i, (a, b) in enumerate(zip(md_paras, doc_paras), 1):
    if a != b:
        differences.append({"kind": "paragraph", "index": i, "markdown": a, "docx": b})
for i in sorted(set(md_notes) | set(doc_notes)):
    if md_notes.get(i) != doc_notes.get(i):
        differences.append({"kind": "footnote", "index": i, "markdown": md_notes.get(i), "docx": doc_notes.get(i)})
    if md_note_links.get(i) != doc_note_links.get(i):
        differences.append({"kind": "footnote_links", "index": i, "markdown": md_note_links.get(i), "docx": doc_note_links.get(i)})
if md_body_links != doc_body_links:
    differences.append({"kind": "body_links", "markdown": md_body_links, "docx": doc_body_links})

refs = [int(x) for x in document.xpath("//w:footnoteReference/@w:id", namespaces=NS)]
md_refs = [int(x) for x in re.findall(r"\[\^(\d+)\]", body)]
if refs != md_refs:
    differences.append({"kind": "footnote_references", "markdown": md_refs, "docx": refs})

result = {
    "commit": "937363a5709afeeb679131495417665045fca63d",
    "body_paragraphs_markdown": len(md_paras),
    "body_paragraphs_docx": len(doc_paras),
    "native_footnotes": len(doc_notes),
    "markdown_footnotes": len(md_notes),
    "footnote_reference_count": len(refs),
    "footnote_reference_order_matches": refs == md_refs,
    "body_hyperlinks": len(doc_body_links),
    "footnote_hyperlinks": sum(len(v) for v in doc_note_links.values()),
    "all_body_note_text_and_link_targets_match": not differences,
    "normalization": "Markdown heading/emphasis/backtick/link syntax removed; line breaks and whitespace normalized; footnote IDs retained in body comparisons.",
    "differences": differences,
    "sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in ["README.md", "Genesis_Pin_Working_Hypothesis.docx"]},
}
(ROOT / "CURRENT_PAIR_CHECK.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(result, indent=2, ensure_ascii=False))
raise SystemExit(bool(differences))
