#!/usr/bin/env python3
"""Check the zh-tw conversion against its zh-cn source and the fonts actually used.

This verifies data integrity, not translation quality or in-game rendering.
Requires PyYAML and fonttools. Run before manually editing the generated draft;
after human review, adapt the source-preservation checks to the intended changes.
"""
import json
from pathlib import Path

from fontTools.ttLib import TTFont
import yaml

import l10n


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ROOT / "assets_dev/languages"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    source_files = l10n.load_language("zh-cn")
    target_files = l10n.load_language("zh-tw")
    require(source_files.keys() == target_files.keys(), "Domain files changed")
    summary = {}
    characters = set()
    for domain, (header, entries) in target_files.items():
        require("Language: zh-tw\n" in header, f"Wrong language header in {domain}")
        require("nplurals=1; plural=0;" in header, f"Wrong plural rule in {domain}")
        source = source_files[domain][1]
        require(len(source) == len(entries), f"Entry count changed in {domain}")
        active = translated = 0
        keys = set()
        for before, after in zip(source, entries):
            require((before.key, before.plural, before.flags, before.obsolete, before.references) ==
                    (after.key, after.plural, after.flags, after.obsolete, after.references),
                    f"English identity or metadata changed: {domain}: {before.msgid[:80]}")
            require(all(comment in after.translator for comment in before.translator), "Lost attribution")
            require(len(before.msgstr) == len(after.msgstr), "Plural count changed")
            require([bool(value) for value in before.msgstr] == [bool(value) for value in after.msgstr],
                    "Blank translation changed")
            if after.obsolete:
                continue
            require(after.key not in keys, f"Duplicate active key in {domain}: {after.msgid[:80]}")
            keys.add(after.key)
            active += 1
            if after.translated():
                translated += 1
                require(any("OpenCC s2twp" in line and "review" in line for line in after.translator),
                        "Missing conversion review mark")
                for value in after.msgstr:
                    require(not l10n.mismatch(after.msgid, value) or
                            (after.plural and not l10n.mismatch(after.plural, value)),
                            f"Placeholder or control-code mismatch: {domain}: {after.msgid[:80]}")
                    characters.update(character for character in value if ord(character) >= 32)
        summary[domain] = {"active": active, "translated_drafts": translated, "missing": active - translated}
    coverage = l10n.font_coverage("zh-tw")
    # These two specialized faces never draw general dialogue/UI sentences.
    general = {name: points for name, points in coverage.items()
               if name not in ("combat_numbers", "menu_language_names")}
    require(len(general) == 16, f"Expected all 16 general UI faces, got {len(general)}")
    for name, points in general.items():
        missing = sorted(character for character in characters if ord(character) not in points)
        require(not missing, f"Font {name} lacks: {''.join(missing)}")
    name_font = ROOT / "assets_dev/engine/fonts/truetype/menu_language_names.ttf"
    with TTFont(name_font) as font:
        name_points = set(font.getBestCmap())
    listed = set((name_font.parent / "menu_language_names.charset.txt").read_text(encoding="utf-8"))
    for descriptor in sorted(LANGUAGES.glob("*/language.yml")):
        data = yaml.safe_load(descriptor.read_text(encoding="utf-8"))
        for key in ("name", "english_name"):
            require(all(ord(character) in name_points and character in listed for character in data[key]),
                    f"Language name cannot render: {descriptor}: {key}")
    summary["checks"] = {"identity_metadata_placeholders": "PASS", "general_font_faces": len(general),
                         "translated_characters": len(characters), "language_names": "PASS",
                         "human_review": "PENDING", "runtime_visual_tests": "NOT_RUN"}
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
