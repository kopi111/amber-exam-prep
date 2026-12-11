"""This script copies the "why this option is wrong" notes into each app bank as a whyWrong field."""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
BANKS = ['communication', 'ethics', 'python', 'intro_ai', 'discrete_math']


def merge(bank):
    """This function adds whyWrong to every question of one bank and fails on any gap."""
    bank_path = ROOT / 'app/assets/banks' / f'{bank}.json'
    data = json.loads(bank_path.read_text())
    notes = json.loads((ROOT / 'generators/why_wrong' / f'{bank}.json').read_text())
    for question in data['questions']:
        why = notes[question['id']]
        assert len(why) == 4 and why[question['answer']] == '', question['id']
        question['whyWrong'] = why
    bank_path.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    return len(data['questions'])


for name in BANKS:
    print(name, merge(name))
