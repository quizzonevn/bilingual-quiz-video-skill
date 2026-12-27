#!/usr/bin/env python3
"""Validate a bilingual quiz question set before rendering.

Usage:
    python3 validate_questions.py set.json [--history published.json]

Checks structure, bilingual completeness, difficulty order (2 easy,
2 medium, 1 hard), correct-answer balance, and duplicates within the set
and against an optional history file. Exits non-zero on any error.
"""

import argparse
import json
import re
import sys
import unicodedata

LETTERS = ["A", "B", "C", "D"]
EXPECTED_DIFFICULTY = ["easy", "easy", "medium", "medium", "hard"]


def normalize(text):
    text = unicodedata.normalize("NFC", text or "").lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", text)).strip()


def load_questions(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if isinstance(data, dict):
        return data.get("questions", [])
    return data


def validate(questions, history):
    errors = []
    if len(questions) != 5:
        errors.append(f"expected 5 questions, got {len(questions)}")

    seen = {}
    for q in history:
        seen[normalize(q.get("question_vi"))] = "history"
        seen[normalize(q.get("question_en"))] = "history"

    correct_letters = []
    for i, q in enumerate(questions, start=1):
        label = f"Q{i}"
        for field in ("question_vi", "question_en", "explanation_vi",
                      "explanation_en", "difficulty", "correct"):
            if not str(q.get(field, "")).strip():
                errors.append(f"{label}: missing {field}")

        if i <= len(EXPECTED_DIFFICULTY) and \
                q.get("difficulty") != EXPECTED_DIFFICULTY[i - 1]:
            errors.append(
                f"{label}: difficulty {q.get('difficulty')!r}, "
                f"expected {EXPECTED_DIFFICULTY[i - 1]!r}")

        options = q.get("options", [])
        if len(options) != 4:
            errors.append(f"{label}: expected 4 options, got {len(options)}")
        for j, opt in enumerate(options):
            if not str(opt.get("vi", "")).strip() or \
                    not str(opt.get("en", "")).strip():
                errors.append(f"{label} option {LETTERS[j]}: "
                              "needs both vi and en text")

        correct = str(q.get("correct", "")).upper()
        if correct not in LETTERS:
            errors.append(f"{label}: correct must be A, B, C or D")
        else:
            correct_letters.append(correct)

        for lang in ("question_vi", "question_en"):
            key = normalize(q.get(lang))
            if key and key in seen:
                errors.append(f"{label}: duplicate of {seen[key]} ({lang})")
            elif key:
                seen[key] = label

    for i in range(len(correct_letters) - 2):
        if correct_letters[i] == correct_letters[i + 1] == \
                correct_letters[i + 2]:
            errors.append("correct answer repeats three times in a row "
                          f"({correct_letters[i]})")
            break

    return errors, correct_letters


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("set_file")
    parser.add_argument("--history", help="JSON file of published questions")
    args = parser.parse_args()

    questions = load_questions(args.set_file)
    history = load_questions(args.history) if args.history else []
    errors, letters = validate(questions, history)

    if errors:
        print("INVALID question set:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {len(questions)} questions, correct answers "
          f"{'/'.join(letters)}, no duplicates"
          + (f" vs {len(history)} history questions" if history else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
