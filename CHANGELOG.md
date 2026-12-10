# 更新記錄 / Changelog

本專案的所有重要改動都記錄在這裏。
All notable changes to this project are recorded here.

## v1.2.2 — 2026-12-10

### 中文

**新增**
- 選擇集數視窗會顯示每集的大小，例如「1:15:31 · 2.0 GB」。大小按目前選擇的格式及解像度計算；只能估計時（例如按位元率 × 長度計算）會標示「約」，網站沒有提供大小時顯示「大小未知」，不會自行猜測。
- 「已選 x / y」下方會顯示所選集數的總大小及儲存資料夾的剩餘空間，例如「共約 3.4 GB · 剩餘 120 GB」，勾選改變時即時更新。總大小超過剩餘空間時會以紅色顯示，並提示少選幾集；按「下載所選」後原有的空間檢查保持不變。
- 大小在背景逐集計算（最多同時兩集），先計算畫面上看得見的集數；清單可即時使用，未計算完成的集數顯示「計算中…」。
- YouTube 播放清單：貼上帶有 `list=` 的連結（`watch?v=…&list=…` 或 `playlist?list=…`）會開啟同一個選集視窗，列出清單內每一條影片的名稱、長度及大小，預設全部勾選。如只想要貼上的那一條，可按「只下載貼上的這一條」。
- 自動產生的清單（例如合輯 `list=RD…`、稍後觀看 `WL`、喜歡的影片 `LL`）不會開啟選集視窗，照舊只下載貼上的影片。私人或已刪除的影片會自動略過；播放清單無法讀取時，改為只下載貼上的影片。

### English

**Added**
- The episode picker shows each item's size, for example “1:15:31 · 2.0 GB”, based on the chosen format and resolution. Estimates (for example bitrate × duration) are marked “about”; when a site gives no size, it shows “Size unknown” instead of guessing.
- Below “x of y selected”, the picker shows the total size of the ticked items and the free space in the save folder, for example “About 3.4 GB in total · 120 GB free”, updated as you tick. If the total is larger than the free space it turns red with a hint to select fewer items. The existing space check after pressing “Download selected” still runs.
- Sizes are worked out in the background, one item at a time (at most two at once), visible rows first. The list can be used straight away; rows still being checked show “Checking…”.
- YouTube playlists: a link with `list=` (`watch?v=…&list=…` or `playlist?list=…`) opens the same picker with every video in the playlist, with title, duration and size, all ticked by default. To get only the video you pasted, press “Download only the pasted video”.
- Auto-generated lists (mixes `list=RD…`, Watch later `WL`, Liked videos `LL`) do not open the picker; the link downloads the single video as before. Private or deleted videos are skipped; if the playlist cannot be read, the pasted video is downloaded on its own.

## v1.2.1 — 2026-12-10

### 中文

**修正**
- 修正在 macOS 上（使用 python.org 版 Python 執行原始碼時）貼上 Bilibili 連結會出現「CERTIFICATE_VERIFY_FAILED」而無法讀取影片的問題。原因是下載元件 yt-dlp 在子程序中執行，沒有使用系統的憑證；現在程式啟動時會把憑證檔設為 certifi 提供的憑證（`SSL_CERT_FILE`），並在安裝版中一併附帶。程式本身的連線在系統憑證驗證失敗時，亦會改用 certifi 憑證再試一次。
- 修正帶有語言前綴（例如 `/zh-Hans/`）及追蹤參數（例如 `spm_id_from`、`vd_source`）的 Bilibili 連結被當作一般網頁處理的問題。現在會先整理成標準連結；手機版（m.bilibili.com）、b23.tv 短連結、合集及活動頁（帶 `bvid`）、番劇連結亦會整理。多集影片（例如分成第一季、第二季、第三季）會列出各集供選擇；連結已指定第幾集（`p=`）時只下載該集。

**改進**
- 讀取影片資料失敗時，下載記錄不再一直顯示「正在讀取影片資料…」，而是顯示連結，並以「無法讀取影片資料」及一句淺白的原因說明。常見原因（憑證驗證失敗、連不上網站、網站拒絕連線、需要登入或年齡驗證、不支援的連結）有七種語言的說明，技術資料收在「詳情」內，需要時才展開。
- 改善網站相容性。

### English

**Fixed**
- Fixed Bilibili links failing with “CERTIFICATE_VERIFY_FAILED” on macOS when running from source with the python.org build of Python. The cause was that yt-dlp runs in a child process that did not use the system certificates. At start-up the app now points `SSL_CERT_FILE` (and related variables) at the certifi bundle, and the installers include it. The app's own connections also retry with the certifi bundle if the system certificate check fails.
- Fixed Bilibili links with a language prefix (such as `/zh-Hans/`) and tracking parameters (such as `spm_id_from` and `vd_source`) being treated as an ordinary web page. Links are now cleaned up first; mobile (m.bilibili.com) links, b23.tv short links, collection and festival pages (with `bvid`) and bangumi links are handled too. Videos with several parts (for example Season 1, 2 and 3) list their parts to choose from; if the link names a part (`p=`), only that part is downloaded.

**Improved**
- When reading a video's information fails, the card no longer stays on “Reading video information…”. It shows the link, “Could not read the video information” and a plain reason. Common causes (certificate check failed, cannot reach the site, site refused the connection, sign-in or age verification needed, unsupported link) are explained in all seven languages, and the technical text is tucked behind “Details”.
- Improved site compatibility.

## v1.2.0 — 2026-12-10

### 中文

**新增**
- Windows 及 macOS 一鍵安裝版，不需要安裝 Python：
  - Windows：`easy-video-downloader-windows-setup.exe`，只安裝給目前用戶（不需要管理員權限），建立開始功能表及桌面捷徑，可在「設定 → 應用程式」解除安裝。
  - macOS：`easy-video-downloader-mac.dmg`（Apple 晶片）及 `easy-video-downloader-mac-intel.dmg`（Intel），把程式拖到「應用程式」即可。
  - 已附帶 Python、所需元件及 FFmpeg。
- 開啟後自動顯示下載頁面，並顯示一個小視窗，可「開啟下載頁面」或「結束程式」；結束時會停止仍在進行的下載並刪除暫存檔。如程式已開啟，再開一次只會打開下載頁面。
- 安裝版亦會自動更新 yt-dlp：從 PyPI 下載官方檔案，核對 SHA-256 並測試成功後，才存放到用戶資料夾的 `.easy-video-downloader/yt-dlp` 並開始使用。
- 新增自動測試：在 GitHub Actions 上建立安裝檔，實際安裝或掛載、開啟程式、下載影片、測試 yt-dlp 更新，Windows 版最後解除安裝。
- 新增 `THIRD-PARTY-NOTICES.md`，列出安裝版附帶的第三方元件及授權（FFmpeg 為 GPL-3.0）。

**更改**
- README（7 種語言）頂部加入 Windows 及 Mac 下載按鈕、三個安裝步驟及第一次開啟時的安全提示示意圖；用原始碼執行的方法移到「進階」部分。
- 說明截圖改為顯示一般的儲存位置 `~/Downloads/影片下載`。

**已知限制**
- 安裝檔沒有付費的開發者簽署，第一次開啟時 Windows SmartScreen 及 macOS 會顯示警告，須按 README 的步驟處理一次。
- macOS 版分為 Apple 晶片及 Intel 兩個檔案，沒有通用（Universal）版本。
- 自動更新的 yt-dlp 若日後需要較新的相依元件，可能要等下一個安裝版才能使用。
- 安裝版沒有附帶 Playwright；抖音訪客憑證的後備取得方法只在原始碼版提供。

### English

**Added**
- One-click installers for Windows and macOS; no Python needed:
  - Windows: `easy-video-downloader-windows-setup.exe` installs for the current user only (no administrator rights), adds Start menu and desktop shortcuts, and can be uninstalled from Settings → Apps.
  - macOS: `easy-video-downloader-mac.dmg` (Apple silicon) and `easy-video-downloader-mac-intel.dmg` (Intel); drag the app to Applications.
  - Python, the required components and FFmpeg are bundled.
- The download page opens automatically, and a small window offers “Open download page” and “Quit”. Quitting stops running downloads and deletes their temporary files. Opening the app again while it is running just opens the download page.
- The installed app also keeps yt-dlp up to date: it downloads the official file from PyPI, checks its SHA-256, tests it, and only then stores it in `.easy-video-downloader/yt-dlp` in your user folder and starts using it.
- New automated tests on GitHub Actions build the installers, install or mount them, open the app, download videos, test the yt-dlp update and, on Windows, uninstall at the end.
- New `THIRD-PARTY-NOTICES.md` lists the third-party components bundled with the installers and their licences (FFmpeg is GPL-3.0).

**Changed**
- The READMEs (7 languages) now start with Windows and Mac download buttons, three installation steps and illustrations of the first-launch security prompts; running from source moved to an “Advanced” section.
- The documentation screenshots now show the neutral save folder `~/Downloads/影片下載`.

**Known limits**
- The installers have no paid developer signature, so Windows SmartScreen and macOS warn on first launch; follow the README steps once.
- macOS comes as two files, Apple silicon and Intel; there is no Universal build.
- If a future yt-dlp needs newer dependencies, the self-updated copy may only work after the next installer release.
- Playwright is not bundled; the fallback way of getting the Douyin guest token is only available when running from source.

## v1.1.0 — 2026-12-10

### 中文

**新增**
- 支援 Bilibili 單集及多集（分 P）影片；可選用瀏覽器的 Bilibili 登入以下載 1080p 或以上（有帳號被限制的風險，預設關閉）。
- 下載中可停止、暫停及繼續；停止會刪除未完成的暫存檔。
- 可逐項刪除：只從記錄移除，或刪除檔案（先確認，檔案移到垃圾桶／資源回收筒）。
- 失敗或已停止的項目可一鍵重試。
- 顯示進度百分比、速度、剩餘時間及檔案大小；硬碟空間可能不足時會預先警告。
- 重複下載提示；Bilibili 多集影片及 YouTube 播放清單可選擇要下載的集數。
- 可選擇同時儲存 `.srt` 字幕（YouTube、Bilibili）。
- 新增「⚙ 設定」：最高解像度、儲存位置、字幕、Bilibili 登入；設定與記錄儲存在用戶資料夾的 `.easy-video-downloader`。
- 程式啟動後在背景自動更新 yt-dlp。
- 新增離線單元測試，並擴充自動測試：設定、停止、刪除及 Bilibili。

**更改**
- 啟動檔不再每次執行 `pip install --upgrade yt-dlp`，改為背景更新，啟動更快。
- 格式選單改為「QuickTime 兼容 H.264／最高畫質／僅音訊」，解像度改在設定中限制。
- README（7 種語言）及截圖已更新。

**已知限制**
- 在 GitHub 測試主機上，Bilibili 拒絕一般的 yt-dlp 連線，自動測試只驗證了備用路線（官方網頁介面）；一般的 yt-dlp 路線及 Bilibili 登入尚未經過自動測試。
- 同時最多進行 3 個下載；重新啟動程式後，下載清單會清空（下載記錄與設定保留）。
- Windows 及 macOS 的「選擇資料夾」視窗未經自動測試；抖音下載無法暫停。

### English

**Added**
- Bilibili support for single and multi-part videos; optional use of your browser’s Bilibili sign-in for 1080p and higher (your account could be restricted, so it is off by default).
- Stop, pause and resume downloads; stopping deletes unfinished temporary files.
- Delete items one at a time: remove from the list only, or delete the file (with confirmation; the file goes to the Trash or Recycle Bin).
- One-click retry for failed or stopped items.
- Progress percentage, speed, time left and file size; a warning before downloading if free disk space may not be enough.
- Duplicate-download warning; episode picker for multi-part Bilibili videos and YouTube playlists.
- Optional `.srt` subtitles (YouTube, Bilibili).
- New “⚙ Settings”: maximum resolution, save folder, subtitles, Bilibili sign-in. Settings and history are stored in `.easy-video-downloader` in your user folder.
- yt-dlp now updates itself in the background after the program starts.
- Offline unit tests, and extended automated tests: settings, stop, delete and Bilibili.

**Changed**
- The starters no longer run `pip install --upgrade yt-dlp` every time; the update happens in the background, so startup is faster.
- The format menu is now “H.264 for QuickTime / best quality / audio only”; the resolution cap moved to Settings.
- READMEs (7 languages) and screenshots updated.

**Known limits**
- On GitHub’s test machines Bilibili rejects ordinary yt-dlp connections, so automated tests verified only the fallback route (Bilibili’s public web interface). The ordinary yt-dlp route and Bilibili sign-in have not been tested automatically.
- At most 3 downloads run at once; the download list is cleared when the program restarts (history and settings are kept).
- The folder-picker windows on Windows and macOS are not tested automatically; Douyin downloads cannot be paused.

## v1.0.0 — 2026-11-17

### 中文
- 首個正式版本。
- 支援抖音、TikTok、YouTube、Facebook 及 X 的公開影片及音訊下載。
- 介面提供 7 種語言（繁體中文、简体中文、English、日本語、Deutsch、Português、हिन्दी），預設為繁體中文，選擇後會自動記住。
- 若電腦未安裝 Python 3.10 或更新版本，啟動檔會顯示提示及下載連結。
- 已通過 GitHub Actions 在 Windows、macOS 及 Linux 上的自動測試。

### English
- First release.
- Downloads public videos and audio from Douyin, TikTok, YouTube, Facebook and X.
- The interface comes in 7 languages (繁體中文, 简体中文, English, 日本語, Deutsch, Português, हिन्दी). It opens in Traditional Chinese by default and remembers your choice.
- If Python 3.10 or later is not installed, the starter shows a message with the download link.
- Passed automated testing on GitHub Actions on Windows, macOS and Linux.
