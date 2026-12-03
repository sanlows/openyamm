# OpenYAMM 繁體中文版（初版，待校訂）

[繁體中文首頁](README.md) · [English / 上游原始說明](README.en.md) · [上游專案](https://github.com/pjasicek/openyamm) ·
[本 fork](https://github.com/sanlows/openyamm) · [研究與驗證紀錄](devdocs/ZH_TW_RESEARCH.md)

本 fork 新增獨立的 `zh-tw` 繁體中文語系。它以本次上游版本的 `zh-cn` 譯文為基礎，使用
OpenCC `s2twp` 轉換為台灣繁體用語，保留原譯者署名、來源註解及審閱狀態。
**這是自動轉換的初版，尚未逐句人工校訂或完成遊戲內視覺驗收。**

## 專案簡介

OpenYAMM（Open Yet Another Might and Magic）以現代 C++ 重新實作《魔法門 VI、VII、VIII》，
受到 MMMerge 啟發，使用原版遊戲資料，搭配高畫質美術、3D 怪物、現代渲染及新介面。
支援 Windows、Linux、Android、macOS、iOS；建置與遊戲內容仍持續開發。

功能包括 3D 怪物與 NPC、高畫質材質與裝備、草地與天候、水面反射與陰影、法術特效、
新的 HUD／物品欄／對話／日誌介面、即時與回合制戰鬥、隊員戰鬥指令、敵人血條與傷害數字，
以及可選的 MAW 規則和 Android 觸控操作。畫面範例請見英文 README。

上游 README 的 MM9「尚未發行」敘述與目前程式、語系及 Xeen 內容並不完全同步，
請以指定版本的實際發行說明為準；此文件不承諾所有世界內容均可由此 checkout 啟動。

## 啟用繁體中文

完整開發 checkout 的 `assets_dev/languages/zh-tw/` 包含文字與字型；遊戲啟動後，在設定的
Interface → Language 項目選擇「繁體中文」，並重新啟動遊戲。上游也支援在 `settings.ini` 指定：

```ini
[gameplay]
language=zh-tw
```

此 fork 尚未製作 Windows 安裝包、APK 或獨立更新服務。上游官方版本不會因這個 fork
自動取得 `zh-tw`，不要將本文件理解為官方版本已提供繁體中文下載。
若製作發行包，必須同時包含文字、字型及新產生的語言選單字型；請沿用上游打包工具。
上游自動更新可能覆蓋手動安裝的檔案，測試時請保留獨立安裝目錄與備份。

翻譯缺漏時沿用上游的英文回退。存檔、腳本、資料表仍使用英文識別值。
本次不新增中文配音、不轉換圖片中的文字，也不複製簡體語音或圖片覆蓋檔。

## 建置

需要 CMake 3.22+、C++20 編譯器、Git、Python 3.11+ 及平台原生建置工具。
使用 C++20、SDL3、bgfx、PhysicsFS、FFmpeg 與 Lua 5.4；CMake 會取得依賴套件。
資料表採用 TSV，場景與介面配置採用 YAML。

```sh
git clone https://github.com/sanlows/openyamm.git
cd openyamm
git remote add upstream https://github.com/pjasicek/openyamm.git
cmake -S . -B build
tools/heavy.sh 24 cmake --build build --target openyamm -j16
```

上面的 `heavy.sh` 是上游的 Bash 資源限制包裝器，適用於有 Bash 的環境；Windows 原生建置請依
平台工具鏈調整，不要把它當成 PowerShell 命令。執行檔通常位於 `build/game/`，多組態建置器可能另有
`Release/` 子目錄。macOS/iOS 請參考 [BUILDING-APPLE.md](BUILDING-APPLE.md)。
Map Studio 使用獨立建置樹，參見 [編輯器說明](openyamm-studio/README.md)。

```sh
tools/heavy.sh 24 cmake --build build --target openyamm_unit_tests -j16
./build/tests/openyamm_unit_tests
```

以上為完整環境的建置方式，本次尚未執行 C++ 建置或遊戲內測試。

## 架構與素材

| 路徑 | 用途 |
|---|---|
| `engine/` | 共用執行系統、渲染、音效、檔案與翻譯 |
| `game/` | 遊戲應用、UI、戰鬥、任務與存讀檔 |
| `core/` | 遊戲與 Map Studio 共用的地圖格式、碰撞、場景與地圖建置 |
| `openyamm-studio/` | 地圖編輯器 |
| `assets_dev/engine/` | 合併共用資料表、腳本及介面 |
| `assets_dev/worlds/` | 各世界地圖、事件及呈現資料 |
| `assets_dev/languages/` | 語系中繼資料、PO 翻譯與可選的素材覆蓋 |
| `tools/`、`tests/` | 素材工具、翻譯維護與測試 |

開發素材位於 `assets_dev/`，發行內容採 ZIP 分包；部分原始製作素材及世界內容屬可選資料，
不保證包含於精簡 checkout。原版遊戲資料及圖像的使用與散布權限需另行確認。

## 翻譯維護與驗證

使用上游 `tools/l10n.py`，不新增另一套翻譯框架。
每個英文 `msgid` 和 `msgctxt` 保持不變；繁體轉換只修改 `msgstr`。
所有有內容的轉換條目保留 `machine translation ... review` 註記，供上游 report 統計。

```sh
python -m pip install PyYAML fonttools opencc-python-reimplemented==0.1.7
python tools/l10n.py report zh-tw
python tools/l10n.py check zh-tw --charset assets_dev/languages/zh-tw/engine/fonts/truetype/lxgwwenkai.charset.txt
python tools/language_names_font.py
```

`check` 會將所有中文字拿去比較戰鬥數字專用字型及語言名稱專用字型，因此這兩個字型會報告缺字；
它們本來就不負責顯示一般內文。研究紀錄另外檢查一般介面字型與語言名稱實際所需字元。
切勿藉此忽略其他字型或佔位符錯誤。

新增或更新上游文字時，在完整 checkout 執行 `extract`、`update zh-tw` 後逐條翻譯與審閱。
`tools/create_zh_tw.py` 可從簡體包重建初稿；既有目錄預設拒絕覆寫。
`--replace-draft` 會捨棄繁體包中的人工修改及審閱結果，僅可在確定重新產生草稿時使用。

仍需人工確認角色／地名／技能術語、謎題和輸入答案、斷行、按鈕寬度、觸控版面及不同世界內容。
請勿把自動轉換覆蓋率視為正式譯文品質或完整遊戲驗收。

## 授權與致謝

原創程式碼、建置腳本、測試與文件（另有聲明者除外）採
**GNU GPL 第 3 版或更新版本（GPL-3.0-or-later）**。
Copyright (C) 2026 Petr Jasicek (pjasicek)。本 fork 保留 [LICENSE](LICENSE)、
[COPYRIGHT](COPYRIGHT)、英文文件及上游歷史。散布者應保留適用聲明並依 GPL 提供對應原始碼。
軟體不提供擔保。

第三方元件保留各自授權。原版《魔法門》素材、匯入資料及轉換／修復美術不由程式碼 GPL 授權涵蓋，
本次繁體轉換不重新授權它們。

簡體譯文來源：考拉粑粑、EET-CHN-Voiceover 相關貢獻者；上游記載其匯入來源與提供許可，
詳見 [zh-cn/language.yml](assets_dev/languages/zh-cn/language.yml) 及
[本地化設計與匯入紀錄](devdocs/LOCALIZATION.md)。繁體包沿用原註解與來源，待人工校訂。
字型使用未修改的 LXGW WenKai（SIL OFL 1.1），隨包附完整字型授權；
語言選單使用上游工具重新產生、依 OFL 更名的子集字型。
轉換工具 OpenCC 的 Python 重實作為生成依賴，不打包到遊戲。
亦感謝 OpenEnroth 團隊、Rodril 及所有 MMMerge 貢獻者。
