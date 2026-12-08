"""This script joins the per-subject key point files into one file for the app.

Run it with:  python3 -I generators/build_keypoints.py <project folder>
"""

import json
import sys
from pathlib import Path

# The subjects in exam-timetable order, with their question bank files.
SUBJECTS = [
    ("communication", "communication.json"),
    ("ethics", "ethics.json"),
    ("python", "python.json"),
    ("intro_ai", "intro_ai.json"),
    ("discrete_math", "discrete_math.json"),
]

KINDS = {"definition", "key fact", "formula", "compare", "watch out", "code"}


# This function reads the subject name and topic names from its question bank.
def bank_names(project: Path, bank_file: str) -> tuple[str, dict]:
    bank = json.loads((project / "app" / "assets" / "banks" / bank_file).read_text(encoding="utf-8"))
    return bank["name"], {topic["id"]: topic["name"] for topic in bank["topics"]}


# This function checks one point and returns it with only the fields the app uses.
def clean_point(point: dict, where: str) -> dict:
    kind = point.get("kind", "").strip().lower()
    if kind not in KINDS:
        raise ValueError(f"{where}: unknown kind '{kind}'")
    if not point.get("term") or not point.get("text"):
        raise ValueError(f"{where}: a point is missing its term or text")
    return {
        "kind": kind,
        "term": point["term"].strip(),
        "text": point["text"].strip(),
        "code": (point.get("code") or "").rstrip(),
        "source": (point.get("source") or "").strip(),
    }


# This function builds one subject entry, with topics named as in the question bank.
def subject_entry(project: Path, subject_id: str, bank_file: str) -> dict:
    name, topic_names = bank_names(project, bank_file)
    drafted = json.loads((project / "generators" / "keypoints" / f"{subject_id}.json").read_text(encoding="utf-8"))
    topics = []
    for topic in drafted["topics"]:
        topic_id = topic["topicId"]
        if topic_id not in topic_names:
            raise ValueError(f"{subject_id}: unknown topic '{topic_id}'")
        points = [clean_point(point, f"{subject_id}/{topic_id}") for point in topic["points"]]
        topics.append({"topicId": topic_id, "name": topic_names[topic_id], "points": points})
    return {"subjectId": subject_id, "name": name, "topics": topics}


# This function writes the joined file and prints how many points each subject has.
def main(project: Path) -> None:
    subjects = [subject_entry(project, subject_id, bank) for subject_id, bank in SUBJECTS]
    out_folder = project / "app" / "assets" / "keypoints"
    out_folder.mkdir(parents=True, exist_ok=True)
    (out_folder / "keypoints.json").write_text(
        json.dumps({"subjects": subjects}, ensure_ascii=False), encoding="utf-8")
    for subject in subjects:
        counts = ", ".join(f"{t['topicId']} {len(t['points'])}" for t in subject["topics"])
        print(f"{subject['subjectId']}: {counts}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
