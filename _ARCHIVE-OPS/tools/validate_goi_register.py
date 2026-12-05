#!/usr/bin/env python3
"""Independent validation of the live GOI register against the 30 dossiers.

The live doctrine at
``A.C.T Universe Document/A.C.T .md Document/ACT_GOI_Registry_and_External_Threat_Doctrine.md``
carries a 30-entry register. Every row must be backed by a dossier file in
``A.C.T Universe Document/A.C.T GOI Document/GOI_MD/`` and every field in the
row must match the dossier it points at.

This script does not read the register through the same helper that built it.
It parses the register table out of the Markdown, parses each dossier's
registry table out of its own Markdown, and compares them field by field. A
row that disagrees with its dossier, a dossier that no row points at, a
designation that does not match its filename, a number that is not unique, or
a row outside the issued set is a failure.

Nothing is invented here. Every comparison is between two files on disk.

Usage:  python3 validate_goi_register.py [--verbose]
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC = ROOT / "A.C.T Universe Document/A.C.T .md Document"
GOI_MD = ROOT / "A.C.T Universe Document/A.C.T GOI Document/GOI_MD"
LIVE_MD = DOC / "ACT_GOI_Registry_and_External_Threat_Doctrine.md"

ISSUED = {"001", "014", "027"} | {"%03d" % n for n in range(48, 75)}
RESERVED = (
    ["%03d" % n for n in range(2, 14)]
    + ["%03d" % n for n in range(15, 27)]
    + ["%03d" % n for n in range(28, 48)]
)

# The register table columns, in order.
COLS = ["No.", "Designation", "Common Name", "Nature", "Alignment",
        "Threat (0-5)", "A.C.T Posture"]
# The standing-field table columns.
SCOLS = ["No.", "Reach", "Anomalous Capability", "Secrecy Risk"]
# The jurisdiction table columns.
JCOLS = ["No.", "Site Jurisdiction", "Clearance Required"]

# Dossier registry field -> register column.
FIELD_MAP = {
    "GOI DESIGNATION": "Designation",
    "COMMON NAME": "Common Name",
    "NATURE CLASS": "Nature",
    "ALIGNMENT CLASS": "Alignment",
    "THREAT LEVEL": "Threat (0-5)",
    "A.C.T POSTURE": "A.C.T Posture",
}
STANDING_MAP = {
    "REACH CLASS": "Reach",
    "ANOMALOUS CAPABILITY": "Anomalous Capability",
    "SECRECY RISK": "Secrecy Risk",
}
JURIS_MAP = {
    "SITE JURISDICTION": "Site Jurisdiction",
    "CLEARANCE REQUIRED": "Clearance Required",
}


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(text: str) -> list[list[list[str]]]:
    """Every pipe table in a document, as a list of rows of cells."""
    out = []
    cur = []
    for line in text.split("\n"):
        if line.startswith("|"):
            cur.append(cells(line))
        else:
            if cur:
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    # Drop the separator row from each table.
    clean = []
    for t in out:
        rows = [r for r in t if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
        if rows:
            clean.append(rows)
    return clean


def find_table(tabs, header):
    for t in tabs:
        if t and t[0] == header:
            return t
    return None


def parse_register(text: str) -> tuple[dict, dict, dict]:
    """Return the three register tables keyed by registry number."""
    tabs = tables(text)
    reg = find_table(tabs, COLS)
    stand = find_table(tabs, SCOLS)
    jur = find_table(tabs, JCOLS)
    for name, t in (("register", reg), ("standing", stand), ("jurisdiction", jur)):
        if t is None:
            raise SystemExit("MISSING TABLE: %s" % name)
    regd = {r[0]: dict(zip(COLS, r)) for r in reg[1:]}
    standd = {r[0]: dict(zip(SCOLS, r)) for r in stand[1:]}
    jurd = {r[0]: dict(zip(JCOLS, r)) for r in jur[1:]}
    return regd, standd, jurd


def parse_dossier(text: str) -> dict:
    """Return the dossier's registry fields, keyed by field name."""
    fields = {}
    for t in tables(text):
        if not t:
            continue
        head = [h.upper() for h in t[0]]
        if head[:2] != ["REGISTRY FIELD", "CURRENT VALUE"]:
            continue
        for r in t[1:]:
            if len(r) >= 2:
                fields[r[0].strip().upper()] = r[1].strip()
    return fields


def normalise(value: str) -> str:
    """Compare values ignoring case, spacing, and list separators."""
    v = value.strip().strip(".").strip()
    v = v.replace("/", " ").replace(",", " ")
    v = re.sub(r"\s+", " ", v)
    return v.upper()


def main(argv) -> int:
    verbose = "--verbose" in argv
    problems = []
    notes = []

    live = LIVE_MD.read_text(encoding="utf-8")
    reg, stand, jur = parse_register(live)

    # 1. The register must hold exactly the thirty issued numbers.
    if sorted(reg) != sorted(ISSUED):
        only_reg = sorted(set(reg) - set(ISSUED))
        only_iss = sorted(set(ISSUED) - set(reg))
        problems.append("register numbers differ from the issued set: "
                        "extra=%s missing=%s" % (only_reg, only_iss))
    if len(reg) != 30:
        problems.append("register holds %d rows, expected 30" % len(reg))
    for tname, t in (("standing", stand), ("jurisdiction", jur)):
        if sorted(t) != sorted(ISSUED):
            problems.append("%s table numbers differ from the issued set" % tname)

    # 2. Every dossier on disk must be pointed at by exactly one row.
    dossiers = sorted(p for p in GOI_MD.glob("*.md") if p.is_file())
    dossiers = [p for p in dossiers if not p.name.startswith("00_")
                and p.name != "README.md"]
    by_designation = {}
    for p in dossiers:
        m = re.match(r"GOI-([A-Z]{2})-([A-Z])-(\d{3})-", p.name)
        if not m:
            notes.append("dossier filename does not carry a designation: %s" % p.name)
            continue
        des = "GOI-%s-%s-%s" % m.groups()
        if des in by_designation:
            problems.append("two dossiers share designation %s" % des)
        by_designation[des] = p

    pointed = {r["Designation"] for r in reg.values()}
    for des in sorted(set(by_designation) - pointed):
        problems.append("dossier not pointed at by any register row: %s (%s)"
                        % (des, by_designation[des].name))
    for des in sorted(pointed - set(by_designation)):
        problems.append("register row points at a missing dossier: %s" % des)

    # 3. Field-by-field comparison of every row against its dossier.
    checked = 0
    for num in sorted(reg):
        row = reg[num]
        des = row["Designation"]
        p = by_designation.get(des)
        if p is None:
            continue
        fields = parse_dossier(p.read_text(encoding="utf-8"))
        if not fields:
            problems.append("%s: no registry field table found" % p.name)
            continue
        for dfield, rcol in FIELD_MAP.items():
            if dfield not in fields:
                problems.append("%s: dossier has no %s field" % (p.name, dfield))
                continue
            dval, rval = fields[dfield], row[rcol]
            if normalise(dval) != normalise(rval):
                problems.append("%s: register %s=%r but dossier %s=%r"
                                % (p.name, rcol, rval, dfield, dval))
            else:
                checked += 1
        # The standing and jurisdiction tables.
        for table, cols, mapping in ((stand, SCOLS, STANDING_MAP),
                                      (jur, JCOLS, JURIS_MAP)):
            if num not in table:
                problems.append("%s: number %s missing from the %s table"
                                % (p.name, num, "standing" if table is stand else "jurisdiction"))
                continue
            for dfield, rcol in mapping.items():
                dval = fields.get(dfield)
                if dval is None:
                    problems.append("%s: dossier has no %s field" % (p.name, dfield))
                    continue
                if normalise(dval) != normalise(table[num][rcol]):
                    problems.append("%s: register %s=%r but dossier %s=%r"
                                    % (p.name, rcol, table[num][rcol], dfield, dval))
                else:
                    checked += 1
        # The designation must end in the register number.
        if not des.endswith("-" + num):
            problems.append("%s: designation does not end in register number %s"
                            % (p.name, num))

    # 4. The reserved numbers must be listed in the doctrine.
    for num in RESERVED:
        if num in reg:
            problems.append("reserved number %s appears in the register" % num)
    for num in ISSUED:
        if num in RESERVED:
            problems.append("issued number %s also listed as reserved" % num)

    # 5. The reserved section must name the ranges and the next number.
    body = live
    for token in ("002", "013", "015", "026", "028", "047", "075"):
        if token not in body:
            problems.append("reserved/next-number token %s not named in the doctrine" % token)

    # 6. Threat values must be on the 0-5 scale.
    for num, row in reg.items():
        if row["Threat (0-5)"] not in {"0", "1", "2", "3", "4", "5"}:
            problems.append("%s: threat %r is not on the 0-5 scale"
                            % (num, row["Threat (0-5)"]))

    # 7. Every dossier must name the scale it uses.
    for p in dossiers:
        fields = parse_dossier(p.read_text(encoding="utf-8"))
        if "THREAT SCALE IN USE" not in fields:
            problems.append("%s: dossier does not name the threat scale" % p.name)
        elif "0-5" not in fields["THREAT SCALE IN USE"]:
            problems.append("%s: threat scale %r does not name the 0-5 range"
                            % (p.name, fields["THREAT SCALE IN USE"]))

    # 8. The reference roster in the Complete Designation and Class Reference
    #    must agree with the live register. This section used to carry only
    #    the six records that existed when it was written, which left the
    #    corpus making two different claims about how many groups are filed.
    ref_md = DOC / "ACT_Complete_Designation_and_Class_Reference.md"
    ref_tx = DOC.parent / "A.C.T .txt Document/ACT_Complete_Designation_and_Class_Reference.txt"
    for path in (ref_md, ref_tx):
        if not path.exists():
            problems.append("missing reference document: %s" % path.name)
            continue
        text = path.read_text(encoding="utf-8")
        anchor = text.find("II-4 Registry Numbering")
        if anchor < 0:
            problems.append("%s: no II-4 section" % path.name)
            continue
        segment = text[anchor:anchor + 6000]
        listed = re.findall(r"GOI-[A-Z]{2}-[A-Z]-(\d{3})", segment)
        expected = sorted(ISSUED)
        if sorted(listed) != expected:
            problems.append(
                "%s: II-4 roster lists %d records, the live register holds %d"
                % (path.name, len(set(listed)), len(expected))
            )
        for num in RESERVED:
            if num in listed:
                problems.append("%s: II-4 roster lists reserved number %s"
                                % (path.name, num))

    print("GOI register validation")
    print("  register rows      : %d" % len(reg))
    print("  dossiers on disk   : %d" % len(dossiers))
    print("  reserved numbers   : %d" % len(RESERVED))
    print("  fields compared    : %d" % checked)
    print("  problems           : %d" % len(problems))
    for n in notes[:10]:
        print("  NOTE: %s" % n)
    for pr in problems:
        print("  FAIL: %s" % pr)
    if verbose:
        for num in sorted(reg):
            r = reg[num]
            print("  %s %-16s %-34s %-11s %-9s T%s %s"
                  % (num, r["Designation"], r["Common Name"], r["Nature"],
                     r["Alignment"], r["Threat (0-5)"], r["A.C.T Posture"]))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
