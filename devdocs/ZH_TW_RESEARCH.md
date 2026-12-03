# OpenYAMM 繁體中文化研究與驗證紀錄

日期：2026-12-03（Asia/Taipei）。這是指定版本的研究快照。

## 帳號、fork 與版本

- 透過已連接的 GitHub 個人資料確認使用者為 `sanlows`。
- GitHub 連接工具未提供建立 fork 的操作，Chrome 當時未登入；使用者完成 fork 後再次驗證。
- GitHub REST 公開中繼資料確認 `sanlows/openyamm` 的 `fork=true`，
  `parent` 及 `source` 都是 `pjasicek/openyamm`，預設分支為 `main`。
- 連接工具回報對 fork 具有 `push` 及 `admin` 權限；Git 寫入預檢成功。
- 本次基準：`3acccf9447faefb8a5b8b8f6e6a2e6739eb34252`。
- 本地 `origin` 指向 `https://github.com/sanlows/openyamm.git`，
  `upstream` 指向 `https://github.com/pjasicek/openyamm.git`。
- 變更提交到自己的 fork，未向上游提交 PR，也未變更上游設定。

## README 與維護狀態

README 將專案定位為以 C++ 重建 MM6–MM8 的現代引擎，整合跨世界玩法，支援桌面與行動平台，
搭配高畫質素材、3D 角色、現代 UI、即時／回合制戰鬥與 MAW。
它提供建置方式、素材配置、發行／增量更新、測試和授權資訊。

README 的世界狀態存在時間落差：其 MM9 尚未發行說明與 checkout 中的 MM9、Xeen、Hesper
翻譯及程式資料並不完全一致。不能僅依 README 判定實際安裝可玩的世界；需對照指定發行版與素材。
儲存庫也不是一般網站或套件型應用，完整建置涉及原生工具鏈與大量遊戲資料。

## 授權與素材邊界

`COPYRIGHT` 明定原創程式碼、建置腳本、測試及文件（另有聲明除外）為
GPL-3.0-or-later，Copyright (C) 2026 Petr Jasicek (pjasicek)。
`LICENSE` 保留 GPL 原文，未以中文翻譯取代。其他貢獻者保留其著作權。
散布修改程式應保留適用聲明並遵守對應原始碼提供義務。

第三方依賴各有授權，例如 cgltf 與 Map Studio 的 musl 數學常式採 MIT。
LXGW WenKai 採 SIL OFL 1.1；本次複製的是上游已附授權的未修改字型，
並保留 `lxgwwenkai_ofl.txt`。語言名稱子集依上游工具重新產生並維持 OFL 要求的更名。

程式碼 GPL 不涵蓋原版 Might and Magic 素材、匯入遊戲資料、轉換腳本或修復／放大美術。
上游存有素材不等於本次研究驗證了每個素材的散布權。此 fork 保留原歷史，
本次新增內容限於翻譯、文件、工具及既有 OFL 字型，不新增原版遊戲的聲音、影片或圖片。

簡體翻譯來源與許可依據：`zh-cn/language.yml` 記載考拉粑粑、
`jimmyownd-hash/EET-CHN-Voiceover` 及上游收到的提供許可；
`devdocs/LOCALIZATION.md` 詳載後續譯者補丁與匯入。繁體包保留條目原有來源與註解，
另標示 OpenCC 自動轉換。這項來源查核不擴張原有第三方資料的授權範圍。

## 程式架構

| 層次 | 責任與中文化關係 |
|---|---|
| `engine/` | 共享執行系統、渲染、音效、資產掛載；Localization / TextCatalog 負責語系查找與 PO 載入 |
| `game/` | UI、戰鬥、隊伍、任務、存讀檔；顯示階段透過 tr/trn/localize 翻譯 |
| `core/` | 遊戲與 Map Studio 共用的地圖格式、場景、碰撞及地圖編譯 |
| `openyamm-studio/` | 獨立建置的地圖編輯器；本次未中文化其介面 |
| `assets_dev/engine/` | 合併共用資料、規則、介面、腳本；英文資料不被翻譯包取代 |
| `assets_dev/worlds/` | 各世界地圖、事件與呈現，翻譯依 world/map context 查找 |
| `tools/`、`tests/` | 素材建置、PO 維護、打包、單元與情境測試 |

原生技術包括 C++20、CMake、SDL3、bgfx、PhysicsFS、FFmpeg、Lua；資料表 TSV、場景/UI YAML。
世界與命名 mod 為掛載內容，應保留共享玩法系統，不為中文化分支複製遊戲引擎。

## i18n 機制與可行性

既有語系有 `cs`、`de`、`es`、`es-419`、`fr`、`pl`、`ru`、`zh-cn`，沒有 `zh-tw`。
引擎從 `languages/<id>/language.yml` 動態發現語系，不需要為繁體新增 C++ 列舉。
英文整句為鍵，PO 的 `msgctxt` 區分世界、地圖或控制項；存檔及腳本保留英文識別值。
缺漏或不匹配的譯文回退英文。複數規則來自 PO header；中文使用 `nplurals=1; plural=0;`。

語系包可覆蓋字型、音效、影片、帶字圖片，但不覆蓋遊戲資料表、事件腳本或 UI 佈局。
上游以 `tools/l10n.py` 抽取、更新、報告並檢查佔位符與控制碼。
`tools/packaging/packs.yml`、`runtime_packs.py` 已支援動態語系文字與可選字型分包；
本次不修改發行服務或更新網址。

結論：技術上可行，主要工作是譯文、術語、字型字元表與視覺驗收，毋須改寫引擎。
簡繁轉換只能建立初稿；台灣玩家慣用的地名／角色名／法術名、語意歧義、謎題和輸入答案仍需人工處理。
LXGW WenKai 可繪製本次繁體字元，但不代表其所有字形都已依台灣字形標準驗收。

## 本次變更

1. 新增 `zh-tw/language.yml`、八個 PO 檔及完整中文字型描述、字元表與 OFL 聲明。
2. 使用 `opencc-python-reimplemented==0.1.7`、`s2twp` 只轉換 `msgstr`；
   不改英文鍵值、context、reference、複數、fuzzy/obsolete 狀態或原譯者註解。
3. 所有非空轉換譯文新增 `machine translation (OpenCC s2twp, Traditional Chinese conversion), review`。
4. 新增繁體使用／建置／授權／維護說明，英文 README 僅新增入口連結。
5. 重新產生共用的語言名稱字型與字元表，讓英文介面也能顯示「繁體中文」。
6. 新增可重現的草稿產生工具與針對此轉換的資料完整性檢查。

## 驗證結果

`tools/l10n.py report zh-tw` 依目前模板統計：
**34,455 / 34,695（99% 取整）已填、240 缺漏、0 fuzzy；34,455 筆全部待人工審閱。**
這是模板覆蓋率，不是譯文品質、實際顯示比例或所有 PO 條目總數。
每個 PO 檔另有下列活躍條目；`engine-pending` 等非模板條目也保留，計數口徑與 report 不同。

| PO domain | 活躍條目 | 非空草稿 | 空白 |
|---|---:|---:|---:|
| engine-pending | 1564 | 1564 | 0 |
| engine | 18287 | 18281 | 6 |
| hesper | 828 | 820 | 8 |
| mm6 | 513 | 496 | 17 |
| mm7 | 218 | 215 | 3 |
| mm8 | 199 | 199 | 0 |
| mm9 | 7130 | 6927 | 203 |
| xeen | 7521 | 7518 | 3 |

- `tools/check_zh_tw.py` 通過：八個檔案的英文識別、條目數、複數、引用、旗標、
  原有譯者註解、空白狀態及佔位符／控制碼保持一致，無同檔重複活躍鍵。
- 16 個一般介面字型均能顯示全部 3,734 個譯文字元；生成字元表含英文回退需求共 3,849 字元。
- 語言名稱字型及字元表涵蓋所有已宣告語系的名稱；字型產生工具成功。
- 上游 `l10n.py check zh-tw` 回傳 1，僅列出兩個已知的廣泛字型檢查警告：
  `combat_numbers` 缺 3,630 字、`menu_language_names` 缺 3,625 字。
  它將一般內文與這兩個專用字型比較；本次未壓掉警告，而以用途限定的檢查補充。
- Python 工具語法檢查通過。Git whitespace 檢查僅回報複製的 OFL 原文第 22 行既有尾端空白；
  為保留字型授權原文不修改該行。其餘新增內容通過空白檢查。
  不改 `LICENSE`、`COPYRIGHT`、`zh-cn` 或遊戲邏輯。
- 上游照明檢查執行回報 0，但此處為 sparse checkout，未下載世界照明素材，
  **不能當成完整世界素材的照明驗證**；本次沒有改動照明相關檔案。

## 未完成與驗收界線

- 34,455 筆模板譯文需繁體人工審閱；240 筆空白包含上游刻意保留的內容，不能無差別填滿。
- 缺漏回退、PO 載入、語言切換與重啟流程僅查核上游機制，未執行本 fork 的遊戲內測試。
- 未完成按鈕寬度、換行、對話、物品、任務日誌、謎題答案及 Android 觸控介面的實機視覺驗收。
- 未改圖片文字、語音、字幕素材或 Map Studio 的獨立介面。
- 本機未找到 CMake，Python 為 3.10.4；本次翻譯工具可執行，但不符合 README 的完整建置環境。
  未執行 C++ 建置、原生單元測試或遊戲情境測試；沒有發行安裝包、APK 或宣稱 CI 通過。
- 保留上游更新機制；尚未建立 fork 專用發行服務。手動裝入官方版本的檔案可能被更新覆蓋。

## 複驗與後續維護

在完整 checkout 安裝 PyYAML、fonttools 及指定版本 OpenCC Python 套件，執行：

```sh
python tools/check_zh_tw.py
python tools/l10n.py report zh-tw
python tools/l10n.py check zh-tw
python tools/language_names_font.py
git diff --check
```

初次建立草稿可執行 `python tools/create_zh_tw.py`；已存在時會拒絕覆寫。
`--replace-draft` 會丟棄人工校訂，不是日常更新方式。
開始人工校訂後需按實際修改調整 conversion 對照檢查；日常維護沿用上游 extract/update/check。

## 直接來源

- [上游 README（本次基準）](https://github.com/pjasicek/openyamm/blob/3acccf9447faefb8a5b8b8f6e6a2e6739eb34252/README.md)
- [COPYRIGHT](https://github.com/pjasicek/openyamm/blob/3acccf9447faefb8a5b8b8f6e6a2e6739eb34252/COPYRIGHT)
- [LICENSE](https://github.com/pjasicek/openyamm/blob/3acccf9447faefb8a5b8b8f6e6a2e6739eb34252/LICENSE)
- [Localization 設計與譯文來源](https://github.com/pjasicek/openyamm/blob/3acccf9447faefb8a5b8b8f6e6a2e6739eb34252/devdocs/LOCALIZATION.md)
- [GitHub fork 中繼資料](https://api.github.com/repos/sanlows/openyamm)
- [OpenCC Python 重實作](https://pypi.org/project/opencc-python-reimplemented/0.1.7/)
