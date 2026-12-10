# 更新記錄 / Changelog

本專案的所有重要改動都記錄在這裏。
All notable changes to this project are recorded here.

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
