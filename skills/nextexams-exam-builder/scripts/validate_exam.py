#!/usr/bin/env python3
"""Check an exam (the arguments of the Next Exams MCP tool exam_create or exam_update) before sending it.

  python validate_exam.py exam.json
  python validate_exam.py exam.json --update      # exam_update arguments (exam_id required, title optional)

Checks what the tool refuses (the JSON Schema of exam_create, in ../references/exam-create.schema.json,
and the rules behind it) and warns about settings that are allowed but rarely meant: a scheduled
release with no date, results "after close" with no closing time, an exam window that ends before it
starts, the same question twice, a draw rule with no filter.

It cannot check ids: question_id and subject_id must come from question_list and subject_list on
the site. Exit code 0 = no errors (warnings may be printed), 1 = errors. Standard library only.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "references", "exam-create.schema.json")
TYPES = {"mcq_single", "mcq_multiple", "true_false", "short_answer", "essay", "ordering", "matching", "emq", "cloze",
         "image_choice", "range", "hotspot", "image_marking", "graph", "puzzle", "speaking"}
WHEN = re.compile(r"^\d{4}-\d{2}-\d{2}( \d{2}:\d{2}(:\d{2})?)?$")


def check_schema(value, schema, path, errors):
    t = schema.get("type")
    kinds = {"object": dict, "array": list, "string": str, "boolean": bool}
    if t == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"{path}: must be a whole number.")
            return
    elif t == "number":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"{path}: must be a number.")
            return
    elif t in kinds and not isinstance(value, kinds[t]):
        errors.append(f"{path}: must be {'an' if t[0] in 'aeio' else 'a'} {t}.")
        return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: must be one of {', '.join(map(str, schema['enum']))}.")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: at least {schema['minimum']}.")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: at most {schema['maximum']}.")
    if isinstance(value, str) and "maxLength" in schema and len(value) > schema["maxLength"]:
        errors.append(f"{path}: at most {schema['maxLength']} characters.")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}.{key}: required.")
        for key, v in value.items():
            if key in props:
                check_schema(v, props[key], f"{path}.{key}", errors)
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}.{key}: unknown field.")
    if isinstance(value, list) and "items" in schema:
        for i, v in enumerate(value):
            check_schema(v, schema["items"], f"{path}[{i}]", errors)


def when(value):
    if not value:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            pass
    return None


def main():
    ap = argparse.ArgumentParser(description="Check exam_create / exam_update arguments.")
    ap.add_argument("file")
    ap.add_argument("--update", action="store_true", help="The file holds exam_update arguments.")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    exam = json.load(open(args.file, encoding="utf-8"))
    schema = json.load(open(SCHEMA, encoding="utf-8"))
    errors, warnings = [], []

    if args.update:
        schema = dict(schema, required=["exam_id"])
        schema["properties"] = dict(schema["properties"], exam_id={"type": "integer", "minimum": 1},
                                    if_match={"type": "string"}, dry_run={"type": "boolean"})
    else:
        schema["properties"] = dict(schema["properties"], dry_run={"type": "boolean"})
    check_schema(exam, schema, "exam", errors)
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1

    for key in ("open_from", "open_until", "release_at"):
        v = exam.get(key)
        if v and not WHEN.match(v):
            errors.append(f'exam.{key}: write "YYYY-MM-DD HH:MM" in the user\'s time zone (got "{v}").')
    start, end = when(exam.get("open_from")), when(exam.get("open_until"))
    if start and end and end <= start:
        errors.append("exam.open_until is not after open_from: nobody could start the exam.")
    release = exam.get("result_release")
    if release == "scheduled" and not exam.get("release_at"):
        warnings.append("result_release is scheduled but release_at is empty: results stay hidden until a date is set.")
    if release == "after_close" and not exam.get("open_until"):
        warnings.append("result_release is after_close but open_until is empty: results are released only once the exam closes, and it never does.")
    if exam.get("attempt_mode") == "practice" and (exam.get("time_limit_minutes") or exam.get("max_attempts")):
        warnings.append("attempt_mode practice ignores time_limit_minutes and max_attempts.")
    if exam.get("access_type") in ("restricted", "pass", "code", "access_level"):
        warnings.append(f"access_type {exam['access_type']}: the rest of the rule (the viewing level, the access code, the cohorts, groups or users, or the pass plan that includes the exam) is set in Next Exams, not over MCP.")

    seen = {}
    sections = exam.get("sections") or []
    draws = 0
    fixed = 0
    for i, s in enumerate(sections):
        qs, rules = s.get("questions") or [], s.get("draw_rules") or []
        name = s.get("title") or f"section {i + 1}"
        if qs and rules:
            errors.append(f"sections[{i}] ({name}): a section holds either fixed questions or draw rules. Put the draw rules in a section of their own.")
        if not qs and not rules and not s.get("id"):
            warnings.append(f"sections[{i}] ({name}) is empty.")
        for q in qs:
            qid = q["question_id"]
            if qid in seen:
                errors.append(f"question {qid} is in {seen[qid]} and again in {name}: a question can be placed once per exam.")
            seen[qid] = name
            fixed += 1
        for j, r in enumerate(rules):
            draws += r["draw_count"]
            if r.get("question_type") and r["question_type"] not in TYPES:
                errors.append(f"sections[{i}].draw_rules[{j}].question_type: unknown type {r['question_type']}.")
            if not any(r.get(k) for k in ("subject_id", "difficulty", "question_type")):
                warnings.append(f"sections[{i}].draw_rules[{j}] has no subject, difficulty or type: it draws from the whole bank.")
    if not sections and not args.update:
        warnings.append("No sections: the exam is created empty. Add questions with exam_update or in the Exam Studio.")

    for w in warnings:
        print("WARNING: " + w)
    for e in errors:
        print("ERROR: " + e)
    print(f"\n{len(sections)} section(s), {fixed} fixed question(s), {draws} drawn per attempt. "
          + ("OK to send." if not errors else f"{len(errors)} error(s)."))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
