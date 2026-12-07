#!/usr/bin/env python3
"""Check a question file before importing it into Next Exams (Configuration -> Import).

Reads the file the way Next Exams 6.4 and later read it (CSV, Aiken, GIFT, Moodle XML, QTI 2.x),
lists every question it would import with its type, and names what the import would skip or
refuse, with the same messages the import preview shows:

  python validate_import.py questions.gift
  python validate_import.py questions.csv --map mapping.json   # CSV columns named otherwise
  python validate_import.py export.xml --format moodlexml       # force a format
  python validate_import.py questions.txt --json                # machine-readable report

mapping.json maps Next Exams fields to your column names, as on the "Map fields" step:
  {"stem": "Question", "question_type": "Type", "correct": "Answer", "option1": "A", ...}
A column already named like the field (stem, correct, option1 ...) needs no mapping.

Exit code 0 = every question can be imported (warnings may still be printed),
1 = a question is refused, a block is skipped, or nothing could be read. Standard library only.
"""
import argparse
import csv
import html
import io
import json
import re
import sys
import xml.etree.ElementTree as ET

FORMATS = ["csv", "aiken", "gift", "moodlexml", "qti"]
VISUAL = {"image_choice", "range", "hotspot", "image_marking", "graph", "puzzle"}


# ---------------------------------------------------------------------------------------------
# Shared helpers (ImportHelper::titleFrom, quizPath)
# ---------------------------------------------------------------------------------------------

def title_from(stem):
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", stem)).strip()
    return text[:80]


def quiz_path(path):
    """`$course$/top/Notes/A//B` -> `Notes/A//B` (Moodle contexts and `top` dropped, `//` kept)."""
    text = html.unescape(re.sub(r"<[^>]*>", "", path))
    parts = [p.replace("//", "/").strip() for p in re.split(r"(?<!/)/(?!/)", text)]
    parts = [p for p in parts if p != "" and p != "top" and not re.match(r"^\$\w+\$$", p)]
    return "/".join(p.replace("/", "//") for p in parts)


def detect_format(content, filename=""):
    trimmed = content.lstrip()
    if trimmed.startswith("<"):
        low = content.lower()
        if "assessmentitem" in low or "questestinterop" in low or "imsqti" in low:
            return "qti"
        return "moodlexml"
    if re.search(r"^ANSWER\s*:", content, re.I | re.M):
        return "aiken"
    if re.search(r"\{[^}]*[=~][^}]*\}", content) or "::" in content:
        return "gift"
    if ".csv" in filename.lower() or "," in content:
        return "csv"
    return "aiken"


def row(stem, title="", **kw):
    r = {"title": title or title_from(stem), "stem": stem, "default_points": 1.0, "explanation": "",
         "quiz": "", "options": [], "answer_key": {}, "question_type": ""}
    r.update(kw)
    return r


# ---------------------------------------------------------------------------------------------
# CSV
# ---------------------------------------------------------------------------------------------

def parse_csv(content, mapping):
    lines = re.split(r"\r\n|\r|\n", content.strip())
    if len(lines) < 2:
        return [], ["CSV has no data rows."]
    headers = next(csv.reader([lines[0]]))
    index = {h: i for i, h in enumerate(headers)}
    rows, warnings = [], []

    def col(field):
        return index.get(mapping.get(field, field))

    for n, line in enumerate(lines[1:]):
        if line.strip() == "":
            continue
        cells = next(csv.reader([line]))

        def get(field, default=""):
            i = col(field)
            return cells[i].strip() if i is not None and i < len(cells) else default

        qtype = get("question_type").lower() or "mcq_single"
        stem = get("stem")
        if stem == "":
            warnings.append(f"Row {n + 2}: missing stem — skipped.")
            continue
        try:
            points = float(get("points", "1") or 1)
        except ValueError:
            points = 0.0
        r = row(stem, get("title"), question_type=qtype, default_points=points or 1.0,
                explanation=get("explanation"), quiz=quiz_path(get("quiz")))
        if qtype in ("mcq_single", "mcq_multiple", "true_false"):
            correct = get("correct").upper()
            correct_set = [c.strip() for c in correct.split(",") if c.strip()]
            for i in range(1, 9):
                text = get(f"option{i}")
                if text == "":
                    continue
                letter = chr(64 + i)
                r["options"].append({"option_text": text, "is_correct": 1 if letter in correct_set or str(i) in correct_set else 0})
            if qtype == "true_false":
                true = correct in ("A", "1", "T", "TRUE")
                for o in r["options"]:
                    if o["is_correct"]:
                        t = o["option_text"].lower()
                        true = "true" in t or "yes" in t
                        break
                r["answer_key"] = {"correct": true}
                r["options"] = [{"option_text": "True", "is_correct": int(true)}, {"option_text": "False", "is_correct": int(not true)}]
        elif qtype == "short_answer":
            r["answer_key"] = {"accepted": [a.strip() for a in get("accepted").split("|") if a.strip()]}
        for field, key in (("options_json", "options"), ("answer_key", "answer_key")):
            raw = get(field)
            if raw:
                try:
                    value = json.loads(raw)
                    if isinstance(value, (list, dict)):
                        r[key] = value
                    else:
                        raise ValueError
                except ValueError:
                    r.setdefault("_warnings", []).append(f"{field} was not valid JSON and was ignored.")
        rows.append(r)
    return rows, warnings


# ---------------------------------------------------------------------------------------------
# Aiken
# ---------------------------------------------------------------------------------------------

def parse_aiken(content):
    rows, skipped = [], 0
    for block in re.split(r"\n\s*\n", content.strip()):
        lines = [l.strip() for l in re.split(r"\r\n|\r|\n", block) if l.strip() != ""]
        if len(lines) < 3:
            continue
        stem, options, answer = "", {}, ""
        for line in lines:
            m = re.match(r"^ANSWER\s*:\s*([A-Z])", line, re.I)
            if m:
                answer = m.group(1).upper()
                continue
            m = re.match(r"^([A-Z])[.)]\s*(.+)$", line)
            if m:
                options[m.group(1).upper()] = m.group(2)
            else:
                stem = line if stem == "" else stem + " " + line
        if stem == "" or len(options) < 2 or answer == "":
            skipped += 1
            continue
        rows.append(row(stem, question_type="mcq_single",
                        options=[{"option_text": t, "is_correct": int(k == answer)} for k, t in options.items()]))
    warnings = [f"{skipped} block(s) could not be read and were skipped."] if skipped else []
    return rows, warnings


# ---------------------------------------------------------------------------------------------
# GIFT
# ---------------------------------------------------------------------------------------------

def parse_gift(content):
    content = re.sub(r"^\s*//.*$", "", content, flags=re.M)
    rows, warnings, skipped, category = [], [], 0, ""
    for block in re.split(r"\n\s*\n", content.strip()):
        block = block.strip()
        cats = re.findall(r"^\s*\$CATEGORY:\s*(.+)$", block, re.I | re.M)
        if cats:
            category = quiz_path(cats[-1].strip())
            block = re.sub(r"^\s*\$CATEGORY:.*$", "", block, flags=re.I | re.M).strip()
        if block == "" or "{" not in block:
            continue
        title = ""
        m = re.match(r"^::(.+?)::(.*)$", block, re.S)
        if m:
            title, block = m.group(1).strip(), m.group(2).strip()
        m = re.match(r"^(.*?)\{(.*)\}\s*$", block, re.S)
        if not m:
            skipped += 1
            continue
        stem, body = m.group(1).strip(), m.group(2).strip()
        r = row(stem, title, quiz=category)
        if body == "":
            r["question_type"] = "essay"
            rows.append(r)
            continue
        if body.startswith("#"):
            nm = re.match(r"^#\s*(-?\d+(?:\.\d+)?)\s*(?::\s*(\d+(?:\.\d+)?))?\s*(?:#.*)?$", body, re.S)
            if nm:
                r["question_type"] = "short_answer"
                r["answer_key"] = {"accepted": [nm.group(1)], "numeric": True,
                                   "tolerance": float(nm.group(2)) if nm.group(2) else None}
                rows.append(r)
            else:
                warnings.append(f'GIFT numerical question "{r["title"]}": only one answer with an optional tolerance ({{#3.14:0.01}}) is read — skipped.')
            continue
        if "->" in body:
            warnings.append(f'GIFT matching question "{r["title"]}" is not supported — skipped.')
            continue
        upper = body.upper()
        if upper in ("T", "TRUE", "F", "FALSE"):
            true = upper in ("T", "TRUE")
            r["question_type"] = "true_false"
            r["answer_key"] = {"correct": true}
            r["options"] = [{"option_text": "True", "is_correct": int(true)}, {"option_text": "False", "is_correct": int(not true)}]
            rows.append(r)
            continue
        opts, accepted, correct = [], [], 0
        for sign, text in re.findall(r"([=~])([^=~]+)", body):
            text = re.sub(r"^%[-0-9.]+%", "", text.strip())
            feedback = ""
            if "#" in text:
                text, feedback = [p.strip() for p in text.split("#", 1)]
            if text == "":
                continue
            if sign == "=":
                correct += 1
                accepted.append(text)
            opts.append({"option_text": text, "is_correct": int(sign == "="), "feedback": feedback})
        if not any(o["is_correct"] == 0 for o in opts):
            r["question_type"] = "short_answer"
            r["answer_key"] = {"accepted": accepted}
        else:
            r["question_type"] = "mcq_multiple" if correct > 1 else "mcq_single"
            r["options"] = opts
        rows.append(r)
    if skipped:
        warnings.append(f"{skipped} block(s) could not be read and were skipped.")
    return rows, warnings


# ---------------------------------------------------------------------------------------------
# Moodle XML
# ---------------------------------------------------------------------------------------------

def text_of(el, path):
    found = el.find(path)
    return (found.text or "") if found is not None else ""


def moodle_cloze(stem):
    blanks, why = [], [""]
    typed = {"SHORTANSWER": True, "SA": True, "MW": True, "SHORTANSWER_C": False, "SAC": False, "MWC": False}

    def repl(m):
        if why[0]:
            return m.group(0)
        code = m.group(2).upper()
        numeric = code in ("NUMERICAL", "NM")
        if not numeric and code not in typed:
            why[0] = f"has a {code} gap (a list to pick from); NextExams blanks are typed"
            return m.group(0)
        accepted = []
        for answer in re.split(r"(?<!\\)~", m.group(3)):
            fraction = 0.0
            if answer.startswith("="):
                fraction, answer = 100.0, answer[1:]
            else:
                f = re.match(r"^%(-?[\d.]+)%", answer)
                if f:
                    fraction, answer = float(f.group(1)), answer[len(f.group(0)):]
            answer = re.split(r"(?<!\\)#", answer)[0]
            answer = html.unescape(re.sub(r"<[^>]*>", "", re.sub(r"\\(.)", r"\1", answer, flags=re.S))).strip()
            if fraction < 100 or answer in ("", "*"):
                continue
            if numeric and ":" in answer:
                value, tol = [p.strip() for p in answer.split(":", 1)]
                try:
                    tol_f = float(tol)
                except ValueError:
                    tol_f = 0.0
                if tol_f != 0.0:
                    why[0] = f"has a numerical gap with a tolerance ({answer}); a blank compares the exact text"
                    return m.group(0)
                answer = value
            if numeric:
                try:
                    float(answer)
                except ValueError:
                    why[0] = f"has a numerical gap whose answer is not a number ({answer})"
                    return m.group(0)
            accepted.append(answer)
        if not accepted:
            why[0] = "has a gap with no fully correct answer"
            return m.group(0)
        blanks.append({"accepted": list(dict.fromkeys(accepted))})
        return f"[[{len(blanks)}]]"

    out = re.sub(r"\{(\d*):([A-Za-z_]+):((?:\\.|[^}\\])*)\}", repl, stem, flags=re.S)
    if why[0]:
        return None, why[0]
    if not blanks:
        return None, "has no gaps"
    return {"stem": out, "blanks": blanks}, ""


def parse_moodle(content):
    try:
        root = ET.fromstring(content.encode("utf-8"))
    except ET.ParseError as e:
        return [], [f"Could not parse Moodle XML. ({e})"]
    rows, warnings, category = [], [], ""
    questions = [root] if root.tag == "question" else root.findall("question")
    for q in questions:
        mtype = q.get("type", "")
        if mtype == "category":
            category = quiz_path(text_of(q, "category/text"))
            continue
        if mtype == "description":
            warnings.append(f'Moodle description "{text_of(q, "name/text").strip()}" is text between questions, not a question — skipped.')
            continue
        title = text_of(q, "name/text").strip()
        stem = text_of(q, "questiontext/text").strip()
        if stem == "":
            warnings.append(f'Moodle question "{title}" has no question text — skipped without a word in the preview.')
            continue
        try:
            points = float(text_of(q, "defaultgrade") or 1) or 1.0
        except ValueError:
            points = 1.0
        r = row(stem, title, default_points=points, explanation=text_of(q, "generalfeedback/text").strip(), quiz=category)
        answers = q.findall("answer")
        frac = lambda a: float(a.get("fraction", "0") or 0)
        if mtype == "multichoice":
            single = (text_of(q, "single") or "true").strip().lower() != "false"
            for a in answers:
                r["options"].append({"option_text": text_of(a, "text").strip(), "is_correct": int(frac(a) > 0),
                                     "feedback": text_of(a, "feedback/text").strip()})
            correct = sum(o["is_correct"] for o in r["options"])
            r["question_type"] = "mcq_single" if single and correct <= 1 else "mcq_multiple"
        elif mtype == "truefalse":
            true = False
            for a in answers:
                if frac(a) > 0:
                    true = text_of(a, "text").strip().lower() in ("true", "t", "1")
            r["question_type"] = "true_false"
            r["answer_key"] = {"correct": true}
            r["options"] = [{"option_text": "True", "is_correct": int(true)}, {"option_text": "False", "is_correct": int(not true)}]
        elif mtype in ("shortanswer", "numerical"):
            accepted = [text_of(a, "text").strip() for a in answers if frac(a) > 0 and text_of(a, "text").strip() != ""]
            r["question_type"] = "short_answer"
            r["answer_key"] = {"accepted": accepted}
            if mtype == "numerical":
                r["answer_key"]["numeric"] = True
        elif mtype == "essay":
            r["question_type"] = "essay"
        elif mtype == "matching":
            for sub in q.findall("subquestion"):
                left = text_of(sub, "text").strip()
                right = html.unescape(re.sub(r"<[^>]*>", "", text_of(sub, "answer/text"))).strip()
                if left and right:
                    r["options"].append({"option_text": left, "is_correct": 1, "match_key": right})
            if len(r["options"]) < 2:
                warnings.append(f'Moodle matching question "{title}" has fewer than two pairs — skipped.')
                continue
            r["question_type"] = "matching"
        elif mtype == "ordering":
            items = [text_of(a, "text").strip() for a in answers if text_of(a, "text").strip()]
            if len(items) < 2:
                warnings.append(f'Moodle ordering question "{title}" has fewer than two items — skipped.')
                continue
            r["question_type"] = "ordering"
            r["options"] = [{"option_text": t, "is_correct": 1} for t in items]
        elif mtype == "cloze":
            cloze, why = moodle_cloze(stem)
            if cloze is None:
                warnings.append(f'Moodle cloze question "{title}" {why} — skipped.')
                continue
            r["question_type"] = "cloze"
            r["stem"] = cloze["stem"]
            r["answer_key"] = {"blanks": cloze["blanks"]}
        elif mtype in ("gapselect", "ddwtos"):
            warnings.append(f'Moodle "{mtype}" question "{title}" picks words from a list; NextExams fill-in-the-blank questions are typed — skipped.')
            continue
        elif mtype in ("ddimageortext", "ddmarker"):
            warnings.append(f'Moodle "{mtype}" question "{title}" (drag onto an image) cannot be imported; rebuild it as a hotspot or image question — skipped.')
            continue
        else:
            warnings.append(f'Unsupported Moodle type "{mtype}" ({title}) — skipped.')
            continue
        rows.append(r)
    return rows, warnings


# ---------------------------------------------------------------------------------------------
# QTI 2.x
# ---------------------------------------------------------------------------------------------

def local(el):
    return el.tag.rsplit("}", 1)[-1]


def find_all(el, name):
    return [e for e in el.iter() if local(e) == name]


def all_text(el):
    return "".join(el.itertext()).strip()


def parse_qti(content):
    try:
        root = ET.fromstring(content.encode("utf-8"))
    except ET.ParseError as e:
        return [], [f"Could not parse QTI XML. ({e})"]
    items = find_all(root, "assessmentItem")
    if not items:
        return [], ["No QTI 2.x question (assessmentItem) found. QTI 1.2 files (questestinterop) are not supported."]
    rows, warnings = [], []
    for item in items:
        title = (item.get("title") or "").strip()
        decls = {}
        for rd in find_all(item, "responseDeclaration"):
            correct = [(v.text or "").strip() for cr in find_all(rd, "correctResponse") for v in find_all(cr, "value")]
            keys = [me.get("mapKey", "") for me in find_all(rd, "mapEntry")]
            decls[rd.get("identifier", "")] = {"correct": correct, "mapKeys": keys, "baseType": rd.get("baseType", "identifier"),
                                              "mapping": bool(find_all(rd, "mapping"))}
        bodies = find_all(item, "itemBody")
        body = bodies[0] if bodies else None
        meta = None
        for m in find_all(item, "nxMeta"):
            try:
                value = json.loads(m.text or "")
                meta = value if isinstance(value, dict) and value.get("question_type") else None
            except ValueError:
                meta = None
            break
        stem = title
        if body is not None:
            stems = [e for e in body.iter() if " nx-stem " in " " + " ".join((e.get("class") or "").split()) + " "]
            prompts = find_all(body, "prompt")
            stem = all_text(stems[0]) if stems else all_text(prompts[0]) if prompts else all_text(body)
        r = row(stem or title or "Imported question", title)
        parsed = qti_structure(body, decls) if body is not None else None
        if parsed is None and meta and meta["question_type"] in VISUAL:
            parsed = {"question_type": meta["question_type"], "options": [], "answer_key": {}}
        if parsed is None:
            warnings.append(f'QTI item "{title or "?"}": unsupported interaction — skipped.')
            continue
        r.update(parsed)
        if meta:
            r["question_type"] = meta["question_type"]
            r["answer_key"] = meta.get("answer_key") if isinstance(meta.get("answer_key"), dict) else {}
        rows.append(r)
    return rows, warnings


def qti_structure(body, decls):
    choices = find_all(body, "choiceInteraction")
    order = find_all(body, "orderInteraction")
    match = find_all(body, "matchInteraction")
    entries = find_all(body, "textEntryInteraction")
    ext = find_all(body, "extendedTextInteraction")
    upload = find_all(body, "uploadInteraction")
    if order:
        rid = order[0].get("responseIdentifier", "")
        by_id = {sc.get("identifier", ""): all_text(sc) for sc in find_all(order[0], "simpleChoice")}
        seq = [by_id[i] for i in decls.get(rid, {}).get("correct", []) if i in by_id] or list(by_id.values())
        return {"question_type": "ordering", "options": [{"option_text": t, "is_correct": 1} for t in seq], "answer_key": {}}
    if match:
        rid = match[0].get("responseIdentifier", "")
        sets = find_all(match[0], "simpleMatchSet")
        lefts = {c.get("identifier", ""): all_text(c) for c in find_all(sets[0], "simpleAssociableChoice")} if sets else {}
        rights = {c.get("identifier", ""): all_text(c) for c in find_all(sets[1], "simpleAssociableChoice")} if len(sets) > 1 else {}
        pairs = dict(p.split() for p in decls.get(rid, {}).get("correct", []) if len(p.split()) == 2)
        opts = [{"option_text": t, "is_correct": 1, "match_key": rights.get(pairs.get(l, ""), pairs.get(l, ""))} for l, t in lefts.items()]
        return {"question_type": "matching", "options": opts, "answer_key": {}}
    if entries:
        gaps = re.search(r"\[\[\d+\]\]", ET.tostring(body, encoding="unicode")) is not None
        def accepted(rid):
            d = decls.get(rid, {"correct": [], "mapKeys": []})
            return list(dict.fromkeys(v for v in d["correct"] + d["mapKeys"] if v.strip()))
        if len(entries) == 1 and not gaps:
            rid = entries[0].get("responseIdentifier", "")
            key = {"accepted": accepted(rid)}
            if decls.get(rid, {}).get("baseType", "string").lower() in ("float", "integer"):
                key["numeric"] = True
            return {"question_type": "short_answer", "options": [], "answer_key": key}
        return {"question_type": "cloze", "options": [], "answer_key": {"blanks": [{"accepted": accepted(e.get("responseIdentifier", ""))} for e in entries]}}
    if len(choices) > 1:
        bank = [sc.get("identifier", "") for sc in find_all(choices[0], "simpleChoice")]
        stems = []
        for ci in choices:
            prompt = find_all(ci, "prompt")
            correct = decls.get(ci.get("responseIdentifier", ""), {}).get("correct", [""])
            if prompt and correct and correct[0] in bank:
                stems.append({"text": all_text(prompt[0]), "answer": bank.index(correct[0])})
        opts = [{"option_text": all_text(sc), "is_correct": 0} for sc in find_all(choices[0], "simpleChoice")]
        return {"question_type": "emq", "options": opts, "answer_key": {"stems": stems}}
    if len(choices) == 1:
        ci = choices[0]
        correct_ids = decls.get(ci.get("responseIdentifier", ""), {}).get("correct", [])
        opts = [{"option_text": all_text(sc), "is_correct": int(sc.get("identifier", "") in correct_ids)} for sc in find_all(ci, "simpleChoice")]
        labels = [o["option_text"].lower() for o in opts]
        if len(opts) == 2 and "true" in labels and "false" in labels:
            true = any(o["is_correct"] and o["option_text"].lower() == "true" for o in opts)
            return {"question_type": "true_false", "options": [{"option_text": "True", "is_correct": int(true)}, {"option_text": "False", "is_correct": int(not true)}], "answer_key": {"correct": true}}
        multiple = int(ci.get("maxChoices", "1") or 1) != 1 or sum(o["is_correct"] for o in opts) > 1
        return {"question_type": "mcq_multiple" if multiple else "mcq_single", "options": opts, "answer_key": {}}
    if ext:
        return {"question_type": "essay", "options": [], "answer_key": {}}
    if upload and "audio" in (upload[0].get("type") or "").lower():
        return {"question_type": "speaking", "options": [], "answer_key": {}}
    return None


# ---------------------------------------------------------------------------------------------
# What the preview refuses (ImportController::validateRow)
# ---------------------------------------------------------------------------------------------

def validate_row(r):
    t = r.get("question_type", "")
    opts = r.get("options") or []
    correct = sum(1 for o in opts if o.get("is_correct"))
    key = r.get("answer_key") or {}
    plain = lambda s: re.sub(r"<[^>]*>", "", str(s or "")).strip()
    if t == "mcq_single" and correct != 1:
        return "MCQ (single) needs exactly one correct option."
    if t == "mcq_multiple" and correct < 1:
        return "MCQ (multiple) needs at least one correct option."
    if t == "short_answer" and not [a for a in key.get("accepted", []) if a not in ("", "0", 0, None, False)]:  # PHP empty()
        return "Short answer needs at least one accepted answer."
    if t == "ordering" and len([o for o in opts if plain(o.get("option_text"))]) < 2:
        return "Ordering needs at least two items."
    if t == "matching" and len([o for o in opts if plain(o.get("option_text")) and str(o.get("match_key", "")).strip()]) < 2:
        return "Matching needs at least two complete pairs."
    if t == "emq":
        if len(opts) < 2:
            return "EMQ needs at least two options."
        if not [s for s in key.get("stems", []) if isinstance(s, dict)]:
            return "EMQ needs at least one stem."
    if t == "cloze" and not [b for b in key.get("blanks", []) if isinstance(b, dict)]:
        return "Cloze needs at least one blank."
    if t in VISUAL and t != "image_choice" and not key:
        return "This question type needs its answer key: import it from a NextExams QTI or CSV export."
    known = {"mcq_single", "mcq_multiple", "true_false", "short_answer", "essay", "ordering", "matching", "emq", "cloze", "speaking"} | VISUAL
    if t not in known:
        return f'Unknown question type "{t}".'
    if plain(r.get("stem")) == "":
        return "Missing stem."
    return ""


def main():
    ap = argparse.ArgumentParser(description="Check a question file before importing it into Next Exams.")
    ap.add_argument("file")
    ap.add_argument("--format", choices=FORMATS, help="Force a format instead of detecting it.")
    ap.add_argument("--map", help="CSV: a JSON file mapping Next Exams fields to your column names.")
    ap.add_argument("--json", action="store_true", help="Print the report as JSON.")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    with open(args.file, "rb") as fh:
        raw = fh.read()
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    try:
        content = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("ERROR: the file is not UTF-8. Save it as UTF-8 (in Excel: CSV UTF-8).")
        return 1
    fmt = args.format or detect_format(content, args.file)
    mapping = json.load(open(args.map, encoding="utf-8")) if args.map else {}

    if fmt == "csv":
        rows, warnings = parse_csv(content, mapping)
        if ";" in content.splitlines()[0] and "," not in content.splitlines()[0]:
            warnings.append("The first row is separated by semicolons. Next Exams reads commas only: save as CSV UTF-8 (comma delimited).")
    elif fmt == "aiken":
        rows, warnings = parse_aiken(content)
    elif fmt == "gift":
        rows, warnings = parse_gift(content)
    elif fmt == "moodlexml":
        rows, warnings = parse_moodle(content)
    else:
        rows, warnings = parse_qti(content)

    if fmt != "qti":
        speaking = [r for r in rows if r.get("question_type") == "speaking"]
        if speaking:
            rows = [r for r in rows if r.get("question_type") != "speaking"]
            warnings.append(f"{len(speaking)} speaking question(s) skipped: only a NextExams QTI export carries a speaking question.")
    if fmt == "gift" and re.search(r"\\[=~{}#]", content):
        warnings.append("The file uses GIFT escapes (\\= \\~ \\{ \\} \\#). Next Exams does not read them; maths with these characters imports wrongly. Use Moodle XML for maths.")
    if not rows and not warnings:
        warnings.append(f"Nothing could be read as {fmt.upper()}. Check that the file really is in this format, and that each question has all of its required parts.")

    report = []
    for r in rows:
        report.append({"type": r["question_type"], "title": r["title"], "category": r.get("quiz", ""),
                       "error": validate_row(r), "notes": r.get("_warnings", [])})
    errors = [x for x in report if x["error"]]
    skipped = [w for w in warnings if "skipped" in w or "Nothing could be read" in w or "Could not parse" in w or "No QTI 2.x" in w or "no data rows" in w]

    if args.json:
        print(json.dumps({"format": fmt, "questions": report, "warnings": warnings}, ensure_ascii=False, indent=2))
    else:
        print(f"Format: {fmt}")
        for i, x in enumerate(report, 1):
            cat = f"  [{x['category']}]" if x["category"] else ""
            status = f"  ERROR: {x['error']}" if x["error"] else ""
            print(f"{i:>4}. {x['type']:<13} {x['title'][:70]}{cat}{status}")
            for n in x["notes"]:
                print(f"        note: {n}")
        for w in warnings:
            print(f"WARNING: {w}")
        ok = len(report) - len(errors)
        print(f"\n{ok} question(s) can be imported, {len(errors)} refused, {len(skipped)} skip warning(s).")
    return 1 if errors or skipped or not report else 0


if __name__ == "__main__":
    sys.exit(main())
