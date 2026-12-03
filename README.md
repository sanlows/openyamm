# OpenYAMM

繁體中文（預設） · [English](README.en.md) · [繁體語系使用與維護說明](README.zh-TW.md)

本儲存庫是 [pjasicek/openyamm](https://github.com/pjasicek/openyamm) 的繁體中文 fork。
新增的遊戲繁體語系目前是自動轉換初版，仍待人工校訂與遊戲內驗收。

OpenYAMM 的全名是 Open Yet Another Might and Magic，是以現代 C++ 重新實作《魔法門 VI、VII、VIII》
的專案。它受到 MMMerge 啟發，採用最初源自《魔法門 VIII》的引擎。

專案使用原版遊戲資料，搭配高畫質美術、3D 怪物、全新介面、現代渲染與操作體驗改進。

![翡翠島的船隻與水面倒影](res/showcase/world-emerald-island.webp)

## 開發狀態

依上游 README 的說明，OpenYAMM 可遊玩《魔法門 VI、VII、VIII》，並支援在不同遊戲的大陸之間旅行。
支援 Windows、Linux、Android、macOS 與 iOS 建置。

各遊戲共用戰鬥、法術、對話、任務、物品欄、隊伍狀態與存讀檔系統。專案持續開發中，
目前仍在改善玩法相容性、細節、工具與編輯器。

上游 README 將《魔法門 IX》重製描述為開發中的第四塊大陸，並註明尚未包含於發行版。
這段狀態與目前儲存庫的部分內容已有時間落差，實際可玩內容請以指定版本的發行說明為準；
詳見[研究紀錄](devdocs/ZH_TW_RESEARCH.md)。

## 功能特色

- 各遊戲的怪物與 NPC 採用 3D 動畫
- 高畫質材質、物品、裝備、肖像與介面背景
- 混合地形、草地、全新天空、雨雪天候
- 水面反射、光照貼圖、陰影與 3D 裝飾物
- 全新的法術與命中特效
- 全新的 HUD、選單、物品欄、對話與日誌畫面
- 即時與回合制戰鬥，並可替各隊員設定戰鬥指令
- 敵人血條、浮動傷害數字與隊伍恢復狀態指示
- 上游提供英文、捷克文、德文、西班牙文、法文、波蘭文、俄文及簡體中文介面；本 fork 另增繁體中文初版
- 可選用 MAW 規則
- Android 觸控操作與情境動作

## 遊戲截圖

### 世界場景

**新索匹格（New Sorpigal）**

![從高處俯瞰新索匹格](res/showcase/world-new-sorpigal.webp)

**暮色中的匕首創傷島（Dagger Wound Island）**

![紅色晚霞下的棕櫚樹與島上小屋](res/showcase/world-dagger-wound.webp)

**冰凍高地（Frozen Highlands）的降雪**

![雪花飄落在冰凍高地的小鎮](res/showcase/world-frozen-highlands.webp)

<details>
<summary>更多世界場景</summary>

**自由港（Free Haven）**

![自由港與港灣](res/showcase/world-free-haven.webp)

**暗影尖塔（Shadowspire）**

![灰色天空下的暗影尖塔城鎮](res/showcase/world-shadowspire.webp)

**渡鴉海岸（Ravenshore）與水晶**

![渡鴉海岸中央的紅色水晶](res/showcase/world-ravenshore.webp)

</details>

### 戰鬥

**龍沙地（Dragonsand）的紅龍與巨龍**

![火球在飛行的紅龍旁爆炸，地面上另有一頭巨龍](res/showcase/combat-dragon.webp)

**布拉卡達沙漠（Bracada Desert）中對兩名泰坦施放流星雨**

![石拱門前的兩名泰坦受到流星攻擊](res/showcase/combat-titans.webp)

**閃電穿過哥布林群**

![閃電擊中哥布林與哥布林薩滿，畫面顯示血條與傷害數字](res/showcase/combat-goblins.webp)

### 遊戲介面

**物品欄**

![大法師的物品欄與角色裝備畫面](res/showcase/ui-inventory.webp)

**法術書**

![法術書中的火系魔法頁面](res/showcase/ui-spellbook.webp)

**戰鬥指令**

![戰鬥指令視窗中的焚化術指令及其條件](res/showcase/ui-battle-orders.webp)

<details>
<summary>更多介面截圖</summary>

**建立隊伍**

![建立隊伍畫面中的屬性、技能與角色裝備預覽](res/showcase/menu-party-creation.webp)

**主選單**

![遊戲主選單](res/showcase/menu-main.webp)

**選擇起始大陸**

![可選擇恩洛斯、安塔加里奇、賈達姆及切迪安作為起始大陸](res/showcase/menu-continents.webp)

**隊伍速覽**

![隊伍速覽顯示等級、生命、魔力、攻擊與技能](res/showcase/ui-quick-reference.webp)

**隊伍攜帶的卷軸**

![從底部工具列開啟的卷軸清單](res/showcase/ui-scrolls.webp)

**休息**

![含沙漏圖示的休息畫面](res/showcase/ui-rest.webp)

**對話**

![魔法門 VIII 開場時與 S'ton 的對話](res/showcase/ui-dialogue.webp)

</details>

### 《魔法門 IX》重製（持續開發中）

**Thjorgard**

![Thjorgard 市政廳前的石板廣場](res/showcase/mm9-thjorgard.webp)

**Thjorgard 的骷髏戰士**

![Thjorgard 街道上的骷髏戰士遭到火球攻擊](res/showcase/combat-mm9-skeletons.webp)

**Drangheim 的旅店**

![Drangheim 旅店吧檯後方的老闆](res/showcase/mm9-drangheim-inn.webp)

### Android

<details>
<summary>Android 截圖</summary>

**觸控操作**

![Android 版在新索匹格使用觸控操作的遊戲畫面](res/showcase/android-gameplay.webp)

**商店互動**

![觸控選取目標與商店互動按鈕](res/showcase/android-shop.webp)

**NPC 互動**

![NPC 目標反白與對話按鈕](res/showcase/android-npc.webp)

</details>

## 遊戲素材

開發素材由下列目錄載入：

```text
assets_dev/
```

預設的開發目錄配置如下：

```text
assets_dev/
  engine/             共用資料表、腳本與呈現資源
  worlds/mm6/         各世界專屬的地圖與呈現資源
  worlds/mm7/
  worlds/mm8/
```

執行時使用的內容可打包為 ZIP，放在：

```text
assets/
```

引擎保留實用的原始素材格式，例如 TXT 遊戲資料表、BMP 類型美術、WAV 音效、MP3/FLAC 音樂與
OGV 影片。執行時不再使用舊式封裝檔與影片容器格式。

上游將執行素材與預先建置的 Android 精靈圖設定直接存入 Git，因此一般完整複製的儲存庫可使用
`assets_dev` 建置並啟動，CI 也能在不重新編碼材質或使用 Git LFS 的情況下打包 Android。
無損精靈圖來源、生物原始素材庫、原始擷取資料與編輯器素材則屬可選的本機製作資料。
詳見[素材儲存與可選檢視工具](tools/ASSET_STORAGE.md)。
上游 README 註明 MM9 世界資料保留於本機，未納入可攜式 checkout；實際內容請依版本確認。

## 建置方式

引擎使用 C++20、SDL3、bgfx、PhysicsFS、FFmpeg 與 Lua。遊戲資料表採用 Tab 分隔文字，
場景與介面配置採用 YAML。

macOS 與 iPhone/iPad 原生建置（Metal 渲染、`.app` 套件、iOS 觸控介面）請參考
[macOS 與 iOS 建置說明](BUILDING-APPLE.md)。

需求：

- CMake 3.22 或更新版本
- 支援 C++20 的編譯器
- Git 與 Python 3.11 或更新版本
- 作業平台所需的原生建置工具

CMake 會取得並建置專案依賴套件，包括 Lua 5.4，無須另外安裝系統 Lua 開發套件。

設定與建置（以下保留上游指令）：

```sh
cmake -S . -B build
cmake --build build --target openyamm -j25
```

在此儲存庫協作時，另請遵循 [AGENTS.md](AGENTS.md) 的資源限制與建置規範。
實際並行數應配合電腦資源調整。

執行：

```sh
./build/game/openyamm
```

建置並執行測試：

```sh
cmake --build build --target openyamm_unit_tests -j25
./build/tests/openyamm_unit_tests
```

地圖編輯器 Map Studio（`openyamm-studio/`）使用獨立的建置目錄，詳見其
[README](openyamm-studio/README.md)：

```sh
openyamm-studio/build.sh
```

## 畫面驗證

可重現的畫面驗證流程請參考[桌面執行與原生截圖巡覽](tools/RUN_GAME.md)。
遊戲可透過 bgfx 直接儲存包含 HUD 的 PNG 截圖，支援 Wayland 與 X11。
可使用除錯主控台指令 `screenshot [name]`、啟動時擷取設定，或 YAML 巡覽檔，
在一次執行中擷取多個攝影機視角。MM6/MM7/MM8 的水面預設視角位於
[`tools/screenshot_tours/`](tools/screenshot_tours/)。

## 發行版本與更新

以下描述的是**上游的發行流程**；本 fork 尚未提供自己的安裝包或更新服務。

上游推送 `vX.Y` 標籤後，會在核准後由
[Packages 工作流程](https://github.com/pjasicek/openyamm/actions/workflows/packages.yml)
建置、檢查、簽署並發布至 `https://jasicek.net/openyamm/` 與 GitHub Releases。
詳見[發行說明](packaging/RELEASE.md)與[增量更新設計](packaging/UPDATER_PLAN.md)。
依上游設定，每次推送至 `main` 也會建置並檢查相同套件，但不發布。
fork 的工作流程仍取決於自己的啟用狀態與設定。

玩家下載小型啟動套件，例如 `OpenYAMM-X.Y-windows-x64.zip`、
`OpenYAMM-X.Y-linux-x64.tar.gz`（需要 glibc 2.35 或更新版本，其餘依賴已連結至遊戲），
或 Android APK。首次啟動會下載遊戲內容，之後自動更新時只下載有變動的內容包。

Windows 與 Linux 的存檔、`settings.ini` 和 `openyamm.log` 位於解壓縮後的遊戲目錄，
更新不會修改它們；Android 則儲存在應用程式的外部儲存空間。
`settings.ini` 只記錄玩家修改過的值，其餘設定採用遊戲預設值，也會隨之後版本的預設值更新。
讀取存檔畫面可從其他安裝目錄匯入存檔，並開啟資料目錄。
每次執行會重新寫入 `openyamm.log`，記錄遊戲輸出，方便在沒有主控台時診斷啟動失敗或當機；
無介面的命令不保留記錄檔。

## 常用 CMake 選項

```text
OPENYAMM_BUILD_TOOLS=ON       建置素材與資料工具
OPENYAMM_BUILD_TESTS=ON       建置單元測試
OPENYAMM_DEV_ASSETS_DIR=...   指定開發素材目錄
OPENYAMM_USE_SYSTEM_SDL3=ON   使用系統已安裝的 SDL3 套件
```

## 儲存庫目錄配置

```text
engine/              共用執行系統
game/                遊戲應用程式與玩法系統
core/                遊戲與 Map Studio 共用程式碼（地圖格式、場景、碰撞、地圖建置）
tools/               素材處理、共用檢視應用程式與開發工具
tests/               單元測試與回歸測試
assets_dev/          開發素材根目錄
assets_cooked/android/sprites_new/  預先建置的 Android 生物 GPU 資源包
assets_source/       可選的製作素材庫（本機；部分二進位檔可使用 LFS）
assets_editor_dev/   可選的本機編輯器素材根目錄
level_generation/    可選的本機生成專案（上游 README 標示為不納入 Git）
reference/           本機行為與資料參考（不納入 Git 或 LFS）
res/                 README 截圖
```

## 授權

除另有聲明外，OpenYAMM 的原創程式碼、建置腳本、測試與文件採用
**GNU 通用公共授權條款第 3 版或更新版本**（`GPL-3.0-or-later`）。
Copyright (C) 2026 Petr Jasicek (pjasicek)。

完整授權條款請見 [LICENSE](LICENSE)，署名及適用範圍請見 [COPYRIGHT](COPYRIGHT)。
散布者必須保留適用的著作權聲明，並依 GPL 要求提供對應原始碼。OpenYAMM 不提供擔保。
本中文說明不取代授權條款原文。

第三方依賴保留各自的授權。原版《魔法門》素材、匯入遊戲資料，以及其轉換或修復版本，
不在 OpenYAMM 程式碼授權的涵蓋範圍內；散布這些內容需取得各權利人的適當授權。

## 致謝

OpenYAMM 建立在《魔法門》社群多年的開發與研究成果之上，特別感謝：

- OpenEnroth 開發團隊
- Rodril 與所有 MMMerge 貢獻者

本 fork 的簡體譯文來源、繁體轉換及字型署名另見[繁體語系說明](README.zh-TW.md)。
