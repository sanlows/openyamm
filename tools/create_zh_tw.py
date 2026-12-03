#!/usr/bin/env python3
"""Rebuild the unreviewed Traditional Chinese draft from the upstream zh-cn pack.

Requires opencc-python-reimplemented==0.1.7 and PyYAML. Only translated strings
are converted; English identities, contexts, references and review flags survive.
Run from any directory, then run l10n.py check/report and language_names_font.py.
"""
import argparse
import shutil
from pathlib import Path

from opencc import OpenCC

import l10n


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ROOT / "assets_dev/languages"
SOURCE = LANGUAGES / "zh-cn"
TARGET = LANGUAGES / "zh-tw"
MARK = "machine translation (OpenCC s2twp, Traditional Chinese conversion), review"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replace-draft", action="store_true", help="overwrite the existing zh-tw draft and reviews")
    arguments = parser.parse_args()
    if TARGET.exists() and not arguments.replace_draft:
        parser.error("zh-tw already exists; use --replace-draft only to discard its local edits and reviews")
    converter = OpenCC("s2twp")
    TARGET.mkdir(parents=True, exist_ok=True)
    l10n.write_text_file(TARGET / "language.yml", """# Traditional Chinese draft derived from the upstream zh-cn text pack.
# Original translation: 考拉粑粑 and EET-CHN-Voiceover contributors; see
# zh-cn/language.yml, devdocs/LOCALIZATION.md and README.zh-TW.md.
# Conversion: OpenCC s2twp; all converted translations require human review.
# Fonts: unchanged LXGW WenKai, SIL OFL; no dubbed audio or game images copied.
name: 繁體中文
english_name: Traditional Chinese
""")
    for source in sorted((SOURCE / "text").glob("*.po")):
        header, entries = l10n.parse_po(l10n.read_text(source))
        header = header.replace("Language: zh-cn\n", "Language: zh-tw\n")
        for entry in entries:
            entry.msgstr = [converter.convert(value) for value in entry.msgstr]
            if any(entry.msgstr) and MARK not in entry.translator:
                entry.translator.append(MARK)
        l10n.write_po(TARGET / "text" / source.name, header, entries)
    source_fonts = SOURCE / "engine/fonts/truetype"
    target_fonts = TARGET / "engine/fonts/truetype"
    target_fonts.mkdir(parents=True, exist_ok=True)
    for source in sorted(source_fonts.iterdir()):
        if source.suffix in (".yml", ".ttf") or source.name == "lxgwwenkai_ofl.txt":
            shutil.copyfile(source, target_fonts / source.name)
    print("Created zh-tw draft; generate its charset and rebuild the language-name font before use.")


if __name__ == "__main__":
    main()
