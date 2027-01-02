#!/usr/bin/env python3
"""Fail the build if devotional catalogue text is structurally incomplete."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "src/Diya.Presentation/Resources/Raw"
HANUMAN = json.loads((RAW / "hanuman-content.json").read_text(encoding="utf-8"))
DURGA = json.loads((RAW / "durga-content.json").read_text(encoding="utf-8"))
ALL = HANUMAN + DURGA
errors = []

def fail(message):
    errors.append(message)

def book(catalogue, book_id):
    matches = [item for item in catalogue if item.get("Id") == book_id]
    if len(matches) != 1:
        fail(f"{book_id}: expected exactly one catalogue entry, found {len(matches)}")
        return {}
    return matches[0]

def text_of(item):
    chapters = item.get("Chapters") or []
    if len(chapters) != 1:
        fail(f"{item.get('Id')}: expected one complete text chapter, found {len(chapters)}")
        return ""
    text = chapters[0].get("HindiText") or ""
    if not text.strip():
        fail(f"{item.get('Id')}: Hindi text is empty")
    if r"\n" in text:
        fail(f"{item.get('Id')}: literal backslash-n found; expected real line breaks")
    if "\ufffd" in text:
        fail(f"{item.get('Id')}: Unicode replacement character found")
    return text.replace("\r\n", "\n").replace("\r", "\n")

def devanagari_numbers(values):
    mapping = str.maketrans("०१२३४५६७८९", "0123456789")
    return [int(value.translate(mapping)) for value in values]

# Every published catalogue item must be uniquely identified and contain readable text.
ids = [item.get("Id") for item in ALL]
if len(ids) != len(set(ids)):
    fail("Duplicate book IDs found across devotional catalogues")
for item in ALL:
    text_of(item)
if any(item.get("Id") == "durga-stuti" for item in DURGA):
    fail("Incomplete selected-verse Sarva Mangala Stuti must not be published as a complete text")

# Sundarkand: all 60 numbered प्रसंग and the closing doha/soratha 60.
sundar = text_of(book(HANUMAN, "sundarkand"))
prasangs = devanagari_numbers(re.findall(r"॥\s*प्रसंग\s*([0-9०-९]+)\s*॥", sundar))
if prasangs != list(range(1, 61)):
    fail(f"Sundarkand: expected प्रसंग 1–60 in order; found {len(prasangs)} markers")
if not re.search(r"60\s*[।॥]{1,2}\s*$", sundar.strip()):
    fail("Sundarkand: expected closing doha/soratha numbered 60")

# Bajrang Baan: one opening doha, 35 chaupais (70 lines), one closing doha.
bajrang = text_of(book(HANUMAN, "bajrang-baan"))
if bajrang.count("॥ दोहा ॥") != 2:
    fail("Bajrang Baan: expected opening and closing doha labels")
try:
    section = bajrang.split("॥ चौपाई ॥", 1)[1].rsplit("॥ दोहा ॥", 1)[0]
    chaupai_lines = [line.strip() for line in section.splitlines() if line.strip()]
    if len(chaupai_lines) != 70:
        fail(f"Bajrang Baan: expected 70 chaupai lines (35 couplets), found {len(chaupai_lines)}")
except IndexError:
    fail("Bajrang Baan: chaupai section or closing doha is missing")

# Sankat Mochan Ashtak: eight verse blocks plus a closing doha.
ashtak = text_of(book(HANUMAN, "hanuman-ashtak"))
blocks = [block.strip() for block in re.split(r"\n\s*\n", ashtak) if block.strip()]
if len(blocks) != 10:  # title + 8 ashtak verses + doha
    fail(f"Hanuman Ashtak: expected title + 8 verses + closing doha; found {len(blocks)} blocks")
if "॥ दोहा ॥" not in ashtak or "जय जय जय कपि सूर" not in ashtak:
    fail("Hanuman Ashtak: closing doha is missing or incomplete")

# Hanuman Aarti: complete selected edition with opening refrain and closing verse.
hanuman_aarti = text_of(book(HANUMAN, "hanuman-aarti"))
aarti_lines = [line.strip() for line in hanuman_aarti.splitlines() if line.strip()]
if len(aarti_lines) != 13 or not aarti_lines[0].startswith("आरती कीजै हनुमान") or not aarti_lines[-1].endswith("परमपद पावै॥"):
    fail(f"Hanuman Aarti: expected the selected 13-line edition and its closing line; found {len(aarti_lines)} lines")

# Durga Chalisa: all forty numbered chaupais in order and its closing invocation.
durga_chalisa = text_of(book(DURGA, "durga-chalisa"))
durga_numbers = devanagari_numbers(re.findall(r"॥\s*([0-9०-९]+)\s*॥", durga_chalisa))
if durga_numbers != list(range(1, 41)):
    fail(f"Durga Chalisa: expected numbered verses 1–40 in order; found {len(durga_numbers)} markers")
if "देवीदास शरण निज जानी" not in durga_chalisa or "॥ श्री दुर्गामाता की जय ॥" not in durga_chalisa:
    fail("Durga Chalisa: closing prayer/invocation is missing")

# Durga Aarti: selected full 13-stanza version.
durga_aarti = text_of(book(DURGA, "durga-aarti"))
durga_aarti_lines = [line.strip() for line in durga_aarti.splitlines() if line.strip()]
if len(durga_aarti_lines) != 14:  # heading + 13 stanzas
    fail(f"Durga Aarti: expected heading + 13 stanzas; found {len(durga_aarti_lines)} non-empty lines")
if not durga_aarti_lines[-1].startswith("श्री अम्बे जी की आरती"):
    fail("Durga Aarti: final stanza is missing")

# Durga Saptashloki: exactly seven ordered shlokas.
saptashloki = text_of(book(DURGA, "durga-saptashloki"))
sapt_numbers = devanagari_numbers(re.findall(r"॥\s*([0-9०-९]+)\s*॥", saptashloki))
if sapt_numbers != list(range(1, 8)):
    fail(f"Durga Saptashloki: expected shlokas 1–7 in order; found {len(sapt_numbers)} markers")

# Hanuman Chalisa is maintained in the initial catalogue seed in Home.razor.
home = (ROOT / "src/Diya.Presentation/Components/Pages/Home.razor").read_text(encoding="utf-8")
start = home.find('new("hanuman-chalisa"')
end = home.find('new("ramcharitmanas"', start)
if start < 0 or end < 0:
    fail("Hanuman Chalisa seed entry not found in Home.razor")
else:
    chalisa = home[start:end]
    chalisa_numbers = devanagari_numbers(re.findall(r"॥\s*([0-9०-९]+)\s*॥", chalisa))
    if chalisa_numbers != list(range(1, 41)):
        fail(f"Hanuman Chalisa: expected all 40 chaupais in order; found {len(chalisa_numbers)} markers")
    if chalisa.count("॥ दोहा ॥") != 2:
        fail("Hanuman Chalisa: expected opening and closing doha labels")
    if "पवनतनय संकट हरन" not in chalisa or "हृदय बसहु सुर भूप" not in chalisa:
        fail("Hanuman Chalisa: closing doha is missing or incomplete")

# Reader search must cover devotional chapter text, not only catalogue titles.
home_source = (ROOT / "src/Diya.Presentation/Components/Pages/Home.razor").read_text(encoding="utf-8")
if "Matches(chapter.HindiText, query)" not in home_source:
    fail("Library search must include Hindi devotional chapter text")
if "FindMatchingChapterIndex(book, searchText.Trim())" not in home_source:
    fail("Opening a search result must navigate to the matching chapter")

# Chapter completion must be stored locally and exposed as an explicit reader action.
for required in ("completedChapters", "ToggleChapterRead", "CompletedChapters", "CompletedChapterCount"):
    if required not in home_source:
        fail(f"Chapter reading progress is missing required implementation: {required}")
if "Mark as read" not in home_source or "पढ़ लिया चिह्नित करें" not in home_source:
    fail("Chapter completion action must have English and Hindi labels")

if errors:
    print("DEVOTIONAL CONTENT VALIDATION FAILED:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print(f"DEVOTIONAL CONTENT VALIDATION PASSED: {len(ALL)} published JSON texts + Hanuman Chalisa.")
