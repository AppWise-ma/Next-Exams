#!/usr/bin/env python3
"""Write a Next Exams import file from questions written as JSON.

The JSON is a list of questions (or {"questions": [...]}) in the shape the MCP tool
question_create takes (see ../references/question-create.schema.json), plus an optional
"category" path such as "Biology/Cells" for quizzes and subjects:

  [{"question_type": "mcq_single", "title": "Capital of France", "stem": "What is the capital of France?",
    "choices": [{"text": "Paris", "correct": true}, {"text": "Lyon", "feedback": "Not the capital."}],
    "explanation": "Paris has been the capital since 987.", "default_points": 1, "category": "Geography/Europe"}]

  python questions_to_import.py questions.json -o questions.xml            # Moodle XML (default)
  python questions_to_import.py questions.json -o questions.csv --to csv   # CSV

Moodle XML carries every type question_create knows (mcq_single, mcq_multiple, true_false,
short_answer with numeric and tolerance, essay, ordering, matching), with explanations, answer
feedback, points, tags and categories, and keeps maths and HTML. CSV carries mcq_single,
mcq_multiple, true_false, short_answer and essay as plain text, up to 6 choices.

Check the result with validate_import.py before importing. Standard library only.
"""
import argparse
import csv
import json
import sys
from xml.sax.saxutils import escape

TYPES = ["mcq_single", "mcq_multiple", "true_false", "short_answer", "essay", "ordering", "matching"]
CSV_TYPES = ["mcq_single", "mcq_multiple", "true_false", "short_answer", "essay"]


def cdata(text):
    return "<![CDATA[" + str(text).replace("]]>", "]]]]><![CDATA[>") + "]]>"


def check(q, n):
    """The same rules question_create and the import apply; returns a list of problems."""
    p = []
    t = q.get("question_type")
    where = f'Question {n} ("{q.get("title") or q.get("stem", "")[:40]}")'
    if t not in TYPES:
        return [f"{where}: question_type must be one of {', '.join(TYPES)}."]
    if not str(q.get("stem", "")).strip():
        p.append(f"{where}: stem is empty.")
    choices = q.get("choices") or []
    right = sum(1 for c in choices if c.get("correct"))
    if t == "mcq_single" and (right != 1 or len(choices) < 2):
        p.append(f"{where}: mcq_single needs at least two choices and exactly one correct.")
    if t == "mcq_multiple" and (right < 1 or len(choices) < 2):
        p.append(f"{where}: mcq_multiple needs at least two choices and at least one correct.")
    if t == "true_false" and not isinstance(q.get("correct_answer"), bool):
        p.append(f"{where}: true_false needs correct_answer true or false.")
    if t == "short_answer" and not [a for a in q.get("accepted_answers") or [] if str(a).strip()]:
        p.append(f"{where}: short_answer needs accepted_answers.")
    if t == "ordering" and len(q.get("items_in_order") or []) < 2:
        p.append(f"{where}: ordering needs at least two items_in_order.")
    if t == "matching" and len([x for x in q.get("pairs") or [] if x.get("prompt") and x.get("match")]) < 2:
        p.append(f"{where}: matching needs at least two complete pairs.")
    return p


def to_moodle(questions):
    out = ['<?xml version="1.0" encoding="UTF-8"?>', "<quiz>"]
    category = None
    for q in questions:
        cat = q.get("category") or ""
        if cat != category:
            category = cat
            if cat:
                out.append(f'  <question type="category"><category><text>$course$/top/{escape(cat)}</text></category></question>')
        t = q["question_type"]
        mtype = {"mcq_single": "multichoice", "mcq_multiple": "multichoice", "true_false": "truefalse", "essay": "essay",
                 "ordering": "ordering", "matching": "matching"}.get(t)
        if t == "short_answer":
            mtype = "numerical" if q.get("numeric") else "shortanswer"
        x = [f'  <question type="{mtype}">',
             f"    <name><text>{escape(q.get('title') or q['stem'][:80])}</text></name>",
             f'    <questiontext format="html"><text>{cdata(q["stem"])}</text></questiontext>']
        if q.get("explanation"):
            x.append(f'    <generalfeedback format="html"><text>{cdata(q["explanation"])}</text></generalfeedback>')
        x.append(f"    <defaultgrade>{q.get('default_points', 1)}</defaultgrade>")
        if "shuffle_options" in q:
            x.append(f"    <shuffleanswers>{1 if q['shuffle_options'] else 0}</shuffleanswers>")
        if t in ("mcq_single", "mcq_multiple"):
            choices = q["choices"]
            right = max(1, sum(1 for c in choices if c.get("correct")))
            x.append(f"    <single>{'true' if t == 'mcq_single' else 'false'}</single>")
            for c in choices:
                frac = round(100 / right, 5) if c.get("correct") else 0
                fb = f'<feedback format="html"><text>{cdata(c["feedback"])}</text></feedback>' if c.get("feedback") else ""
                x.append(f'    <answer fraction="{frac}" format="html"><text>{cdata(c["text"])}</text>{fb}</answer>')
        elif t == "true_false":
            true = q["correct_answer"]
            x.append(f'    <answer fraction="{100 if true else 0}"><text>true</text></answer>')
            x.append(f'    <answer fraction="{0 if true else 100}"><text>false</text></answer>')
        elif t == "short_answer":
            for a in q["accepted_answers"]:
                tol = f"<tolerance>{q['tolerance']}</tolerance>" if q.get("numeric") and q.get("tolerance") is not None else ""
                x.append(f'    <answer fraction="100"><text>{escape(str(a))}</text>{tol}</answer>')
            if q.get("case_sensitive"):
                print(f'note: "{q.get("title")}": case_sensitive is not read from Moodle XML; set it in the question editor after the import.', file=sys.stderr)
        elif t == "ordering":
            for i, item in enumerate(q["items_in_order"], 1):
                x.append(f'    <answer fraction="{i}" format="html"><text>{cdata(item)}</text></answer>')
        elif t == "matching":
            for pair in q["pairs"]:
                x.append(f'    <subquestion format="html"><text>{cdata(pair["prompt"])}</text><answer><text>{escape(pair["match"])}</text></answer></subquestion>')
        elif t == "essay" and (q.get("min_words") or q.get("max_words") or q.get("grading_notes")):
            print(f'note: "{q.get("title")}": word limits and grading notes are not carried by Moodle XML; set them in the question editor.', file=sys.stderr)
        if q.get("tags"):
            x.append("    <tags>" + "".join(f"<tag><text>{escape(tg)}</text></tag>" for tg in q["tags"]) + "</tags>")
        x.append("  </question>")
        out.extend(x)
    out.append("</quiz>")
    return "\n".join(out) + "\n"


def to_csv(questions, path):
    head = ["question_type", "title", "stem", "points", "option1", "option2", "option3", "option4", "option5", "option6",
            "correct", "accepted", "explanation", "quiz"]
    problems = []
    rows = []
    for n, q in enumerate(questions, 1):
        t = q["question_type"]
        if t not in CSV_TYPES:
            problems.append(f'Question {n}: {t} cannot go in a CSV file. Use --to moodle.')
            continue
        r = dict.fromkeys(head, "")
        r.update(question_type=t, title=q.get("title", ""), stem=q["stem"], points=q.get("default_points", 1),
                 explanation=q.get("explanation", ""), quiz=q.get("category", ""))
        if t in ("mcq_single", "mcq_multiple"):
            if len(q["choices"]) > 6:
                problems.append(f"Question {n}: a CSV file holds at most 6 choices. Use --to moodle.")
                continue
            for i, c in enumerate(q["choices"], 1):
                r[f"option{i}"] = c["text"]
            r["correct"] = ",".join(chr(64 + i) for i, c in enumerate(q["choices"], 1) if c.get("correct"))
        elif t == "true_false":
            r.update(option1="True", option2="False", correct="A" if q["correct_answer"] else "B")
        elif t == "short_answer":
            r["accepted"] = "|".join(str(a) for a in q["accepted_answers"])
            if q.get("numeric"):
                print(f"note: question {n}: a CSV file cannot mark a short answer as numeric; it is compared as text.", file=sys.stderr)
        for k in ("stem", "explanation", "title", "option1", "option2", "option3", "option4", "option5", "option6"):
            if "\n" in str(r[k]):
                r[k] = " ".join(str(r[k]).split("\n"))
        rows.append(r)
    if problems:
        return problems
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=head)
        w.writeheader()
        w.writerows(rows)
    return []


def main():
    ap = argparse.ArgumentParser(description="Write a Next Exams import file (Moodle XML or CSV) from questions in JSON.")
    ap.add_argument("json")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--to", choices=["moodle", "csv"], default="moodle")
    args = ap.parse_args()
    data = json.load(open(args.json, encoding="utf-8"))
    questions = data["questions"] if isinstance(data, dict) else data
    problems = [p for n, q in enumerate(questions, 1) for p in check(q, n)]
    if not problems and args.to == "csv":
        problems = to_csv(questions, args.output)
    elif not problems:
        with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(to_moodle(questions))
    if problems:
        print("\n".join("ERROR: " + p for p in problems))
        return 1
    print(f"Wrote {len(questions)} question(s) to {args.output}. Check it with validate_import.py, then import it on Configuration -> Import.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
