"""This script builds the Documents library that the app shows.

It copies the downloaded course files (Word files turned into PDF) into the app,
and splits the captured course-page notes into one readable document each.
Run it with:  python3 -I generators/build_documents.py <project folder>
"""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

# This table names every downloaded file, the subject it belongs to and a clean title.
DOWNLOADED_FILES = [
    ("resource-71-AL_AND_ML_10.8.2026_DETAIL_NOTES.docx", "intro_ai", "AI and ML - Detail Notes"),
    ("resource-102-AI_INTELLIGENT_AGENTS_18.8.2026.pdf", "intro_ai", "AI Intelligent Agents"),
    ("resource-107-AI_AND_SUBFIELDS_DETAILED_FINAL1234.pdf", "intro_ai", "AI and its Subfields"),
    ("resource-133-comparing.docx", "intro_ai", "Comparing Programming, ML and Search"),
    ("resource-134-knowledge_representation_FINAL.docx", "intro_ai", "Knowledge Representation and Reasoning"),
    ("resource-214-ARTIFICIAL_INTELLIGENCE_APPLICATIONS.docx", "intro_ai", "Artificial Intelligence Applications"),
    ("resource-169-Simple_Chatbot_Tutorial.pdf", "intro_ai", "Build a Simple Local AI Chatbot"),
    ("resource-170-LLM_Learned_Numbers.pdf", "intro_ai", "The Numbers Behind Language Models"),
    ("resource-171-AI_Engineering_Terms.pdf", "intro_ai", "Common Terms Used in AI Engineering"),
]

# This table links each captured notes file to its subject.
NOTES_FILES = [
    ("comm-notes.txt", "communication"),
    ("ethics-notes.txt", "ethics"),
    ("python-notes.txt", "python"),
    ("discrete-notes.txt", "discrete_math"),
]

SUBJECT_NAMES = {
    "communication": "Communication for Engineers",
    "ethics": "AI Ethics and Law",
    "python": "Python Programming",
    "intro_ai": "Introduction to AI",
    "discrete_math": "Discrete Mathematics",
}

# The phone voice stops on very long text, so long paragraphs are cut near this size.
MAX_SPOKEN_CHARS = 1500


# This function turns a Word file into a PDF with LibreOffice and returns the PDF path.
def convert_to_pdf(source: Path, out_folder: Path) -> Path:
    subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(out_folder), str(source)],
        check=True, capture_output=True,
    )
    return out_folder / (source.stem + ".pdf")


# This function cuts one long paragraph into pieces at sentence ends.
def split_long(paragraph: str) -> list[str]:
    if len(paragraph) <= MAX_SPOKEN_CHARS:
        return [paragraph]
    pieces, current = [], ""
    for sentence in re.split(r"(?<=[.!?])\s+", paragraph):
        if current and len(current) + len(sentence) > MAX_SPOKEN_CHARS:
            pieces.append(current)
            current = ""
        current = f"{current} {sentence}".strip()
    if current:
        pieces.append(current)
    return pieces


# This function turns raw text into a list of tidy paragraphs.
# PDF text is joined between blank lines; notes text keeps each line as a paragraph.
def to_paragraphs(text: str, join_lines: bool) -> list[str]:
    blocks = re.split(r"\n\s*\n", text) if join_lines else text.split("\n")
    paragraphs = []
    for block in blocks:
        tidy = re.sub(r"\s+", " ", block).strip()
        if tidy and not re.fullmatch(r"[\W\d_]{0,3}", tidy):
            paragraphs.extend(split_long(tidy))
    return paragraphs


# This function makes a short file-safe name from a title.
def slug(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]


# This function builds the entries for the downloaded files and copies their PDFs.
def downloaded_documents(project: Path, pdf_folder: Path, work: Path) -> list[dict]:
    documents = []
    for file_name, subject, title in DOWNLOADED_FILES:
        source = project / "files" / file_name
        pdf = source if source.suffix == ".pdf" else convert_to_pdf(source, work)
        pdf_name = slug(title) + ".pdf"
        shutil.copyfile(pdf, pdf_folder / pdf_name)
        text = (project / "text" / (file_name + ".txt")).read_text(encoding="utf-8")
        documents.append({
            "id": slug(title), "title": title, "subjectId": subject,
            "source": f"Downloaded file ({source.suffix[1:].upper()})",
            "pdf": f"assets/docs/{pdf_name}", "paragraphs": to_paragraphs(text, join_lines=True),
        })
    return documents


# This table gives clean titles to the captured course pages, by their raw heading.
NOTES_TITLES = {
    "Reports for Engineers Engineering Reports in AI-20260921.zip": "Engineering Reports in AI (report pack)",
    "Engineering Reports Engineering Reports in AI - Explained.docx": "Engineering Reports in AI - Explained",
    "Presentation Skills Oral Communication and Presentation Skills for AI Engineers.docx": "Oral Communication and Presentation Skills",
    "Foundations of Professional Communication Foundations of Professional Communication.docx": "Foundations of Professional Communication",
    "PITCH PRESENTATION GUIDELINES": "Pitch Presentation Guidelines",
    "Accountability & Transparency of AI Group Activity Accountability Transparency in AI - Graded.docx": "Accountability and Transparency in AI",
    "AI Ethics AI_Law_and_Ethics_Module.md": "AI Law and Ethics Module",
    "AI Ethics AI_Law_and_Ethics_Student_Workbook.docx": "AI Law and Ethics Student Workbook",
    "Engineering Reports in AI AI_Engineering_Report_Template_Blank.docx": "AI Engineering Report Template",
    "Engineering Reports in AI Sample_AI_Engineering_Report.docx": "Sample AI Engineering Report",
    "Engineering Reports in AI Technical_Writing_Handout.docx": "Technical Writing Handout",
    "Bias Fairness & IInclusion Unit3_Bias_Fairness_Inclusion.docx": "Unit 3 - Bias, Fairness and Inclusion",
    "Privacy & Data Protection - Workbook Privacy_Detective_AI_Data_Protection_Booklet.docx": "Privacy and Data Protection Booklet",
    "PY-U1_Basic Python Program Structure_ 13.08.26 PY-U1_Basic Python Program Structure_ 13.08.26.docx": "Unit 1 - Basic Python Program Structure",
    "PY-U1_Introduction_to_Programming_11.08.26 & 13.08.26 PY-U1_Introduction_to_Programming_11.08.26.docx": "Unit 1 - Introduction to Programming",
    "PY-U1_Input and output operations_13.08.26 PY-U1_Input and output operations_13.08.26.docx": "Unit 1 - Input and Output Operations",
    "PY-U2_Variables and Data Type PY-U2_String and Indexing 3.docx": "Unit 2 - Strings and Indexing",
    "PY-U2_Variables and Numeric Data Type 2 PY-U2_Variables and Numeric Data Type 2.docx": "Unit 2 - Variables and Numeric Data Types",
    "PY-U3_-_Decision_Structures": "Unit 3 - Decision Structures (book)",
    "PY-U2 Variables and Data Types Cont 4 PY-U2 Variables and Data Types Cont 4.docx": "Unit 2 - Variables and Data Types (continued)",
    "AIL1002 - Unit 3: Decision Structures & Python Programming": "Unit 3 - Decision Structures and Python Programming",
    "set theory set theory notes.docx": "Set Theory Notes",
    "Relations and Functions – Beginner Real-World Examples (Relations_and_Functions_Beginner_Real_World_Examples.docx)": "Relations and Functions - Real-World Examples",
    "COUNTING PRINCIPLES - PERMUTATION, COMBINATION (permutation and combination.docx)": "Counting Principles (first part only)",
}

# These headings are submission records or capture notes, not documents to read.
SKIPPED_HEADINGS = ("Group Activity: Pitch", "Relations and Functions – Scenario-Based", "NOTE FROM CAPTURE")


# This function turns a captured section heading into a readable title.
def notes_title(heading: str) -> str:
    raw = re.sub(r"^\[[\w-]+\]\s*", "", heading).strip()
    return NOTES_TITLES.get(raw, raw)


# This function splits one captured notes file into a document per course page.
def notes_documents(notes_file: Path, subject: str) -> list[dict]:
    documents = []
    sections = re.split(r"^######## ", notes_file.read_text(encoding="utf-8"), flags=re.M)
    for section in sections:
        heading, _, body = section.partition("\n")
        raw = re.sub(r"^\[[\w-]+\]\s*", "", heading)
        if not body.strip() or raw.startswith(SKIPPED_HEADINGS):
            continue
        title = notes_title(heading)
        documents.append({
            "id": f"{subject}-{len(documents) + 1}-{slug(title)}", "title": title,
            "subjectId": subject, "source": "Course page notes", "pdf": None,
            "paragraphs": to_paragraphs(body, join_lines=False),
        })
    return documents


# This function builds the whole library and writes documents.json for the app.
def main(project: Path) -> None:
    out_folder = project / "app" / "assets" / "docs"
    shutil.rmtree(out_folder, ignore_errors=True)
    out_folder.mkdir(parents=True)
    work = Path(sys.argv[2]) if len(sys.argv) > 2 else out_folder / "_work"
    work.mkdir(parents=True, exist_ok=True)
    documents = downloaded_documents(project, out_folder, work)
    for file_name, subject in NOTES_FILES:
        documents += notes_documents(project / "text" / file_name, subject)
    if work.parent == out_folder:
        shutil.rmtree(work)
    library = {"subjects": SUBJECT_NAMES, "documents": documents}
    (out_folder / "documents.json").write_text(json.dumps(library, ensure_ascii=False), encoding="utf-8")
    print(f"{len(documents)} documents written to {out_folder}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
