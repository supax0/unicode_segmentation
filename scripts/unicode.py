#!/usr/bin/env python3
"""Writes src/tables.sn from the Unicode Character Database.

    python3 scripts/unicode.py DIRECTORY

DIRECTORY holds the files of https://www.unicode.org/Public/18.0.0/ucd/ under their own names.
"""
import re
import sys
from pathlib import Path

VERSION = "18.0.0"
UCD = Path(sys.argv[1])
PACKAGE = Path(__file__).resolve().parents[1]


def read(name):
    text = (UCD / name).read_text(encoding="utf-8")
    header = re.match(r"# \S+-(\d+\.\d+\.\d+)\.txt", text)
    if header and header[1] != VERSION:
        sys.exit(f"{name} is of Unicode {header[1]}, not {VERSION}")
    return text


def rows(name, missing=False):
    """(first, last, fields) of every line; with `missing`, those of the @missing lines, which give the defaults."""
    for line in read(name).splitlines():
        if missing:
            if not line.startswith("# @missing:"):
                continue
            line = line[len("# @missing:"):]
        fields = [field.strip() for field in line.partition("#")[0].split(";")]
        if fields[0]:
            first, _, last = fields[0].partition("..")
            yield int(first, 16), int(last or first, 16), fields[1:]


def ranges(values):
    """The sorted (first, last, value) triples of a {code point: value} map, without the zeros."""
    found = []
    for code, value in sorted(values.items()):
        if not value:
            continue
        if found and found[-1][1] == code - 1 and found[-1][2] == value:
            found[-1][1] = code
        else:
            found.append([code, code, value])
    return [number for triple in found for number in triple]


def table(name, numbers, comment=""):
    lines = ["    " + "، ".join(map(str, numbers[i:i + 15])) for i in range(0, len(numbers), 15)]
    return f"{comment}عام ليكن {name}: متجه ط32 = [\n" + "،\n".join(lines) + "\n];\n"


def write(path, *parts):
    header = f"// Written by scripts/unicode.py from the Unicode {VERSION} character database; do not edit by hand.\n"
    (PACKAGE / path).write_text(header + "\n".join(parts), encoding="utf-8")


LOOKUP = """// The value of a code point in a sorted table of (first, last, value), or `otherwise` outside its ranges.
عام عرف قيمة_النطاق(النطاقات: &متجه ط32، المحرف: ط32، البديل: ط32): ط32 {
    ليكن البداية: متغير عدد = 0;
    ليكن النهاية: متغير عدد = الطول(*النطاقات) / 3;
    طالما (البداية < النهاية) {
        ليكن الوسط: عدد = (البداية + النهاية) / 2;
        إذا (المحرف < (*النطاقات)[الوسط * 3]) {
            النهاية := الوسط;
        } وإلا إذا (المحرف > (*النطاقات)[الوسط * 3 + 1]) {
            البداية := الوسط + 1;
        } وإلا {
            أرجع (*النطاقات)[الوسط * 3 + 2];
        };
    }
    أرجع البديل;
}
"""


GRAPHEME = ("CR", "LF", "Control", "L", "V", "T", "LV", "LVT", "Extend", "ZWJ", "SpacingMark", "Prepend",
            "Regional_Indicator")
WORD = ("CR", "LF", "Newline", "Extend", "Format", "ZWJ", "WSegSpace", "ALetter", "Hebrew_Letter", "Numeric", "Katakana",
        "ExtendNumLet", "MidLetter", "MidNum", "MidNumLet", "Single_Quote", "Double_Quote", "Regional_Indicator")
SENTENCE = ("CR", "LF", "Sep", "Extend", "Format", "Sp", "Lower", "Upper", "OLetter", "Numeric", "ATerm", "STerm", "Close",
            "SContinue")
CONJUNCT = ("Consonant", "Extend", "Linker")


def classes(name, names, pick=lambda fields: fields[0]):
    values = {}
    for first, last, fields in rows(name):
        found = pick(fields)
        if found:
            values.update(dict.fromkeys(range(first, last + 1), names.index(found) + 1))
    return ranges(values)


def numbered(title, names):
    text = f"{title}: " + ", ".join(f"{name} {i}" for i, name in enumerate(names, 1)) + "; 0 outside every range."
    lines = [""]
    for word in text.split():
        if len(lines[-1]) + len(word) > 105:
            lines.append("")
        lines[-1] += " " + word
    return "".join(f"//{line}\n" for line in lines)


write(
    "src/tables.sn", LOOKUP,
    table("نطاقات_فصل_العناقيد", classes("auxiliary/GraphemeBreakProperty.txt", GRAPHEME),
          numbered("Grapheme_Cluster_Break", GRAPHEME)),
    table("نطاقات_وصل_هندي", classes("DerivedCoreProperties.txt", CONJUNCT,
                                      lambda fields: fields[1] if fields[0] == "InCB" else None),
          numbered("Indic_Conjunct_Break", CONJUNCT)),
    table("نطاقات_تصويرية_موسعة", classes("emoji/emoji-data.txt", ("Extended_Pictographic",),
                                           lambda fields: fields[0] if fields[0] == "Extended_Pictographic" else None),
          "// Extended_Pictographic: 1 in every range.\n"),
    table("نطاقات_فصل_الكلمات", classes("auxiliary/WordBreakProperty.txt", WORD), numbered("Word_Break", WORD)),
    table("نطاقات_فصل_الجمل", classes("auxiliary/SentenceBreakProperty.txt", SENTENCE),
          numbered("Sentence_Break", SENTENCE)),
)
