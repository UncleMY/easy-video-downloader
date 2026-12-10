**繁體中文** · [简体中文](README.zh-CN.md) · [English](README.en.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# 影片下載器 Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)

在電腦上貼上影片連結，即可下載抖音、TikTok、YouTube、Bilibili、Facebook 及 X 的公開影片或音訊。程式只在你的電腦上執行，一般情況下不必登入任何帳戶。

介面提供繁體中文、简体中文、English、日本語、Deutsch、Português 及 हिन्दी，預設為繁體中文，可在頁面右上角切換。

### [⬇️ 下載影片下載器（ZIP）](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)

亦可前往 [Releases 頁面](https://github.com/UncleMY/easy-video-downloader/releases/latest) 查看所有版本。

![影片下載器主畫面](docs/screenshot-main.png)

## 快速開始

### Windows

1. 安裝 [Python](https://www.python.org/downloads/windows/) 3.10 或更新版本。安裝時請務必勾選 **Add python.exe to PATH**。（已安裝者可略過）
2. [下載 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)，然後解壓縮。
3. 按兩下 `start.bat`。瀏覽器會自動開啟 http://localhost:8000 。

### macOS

1. 從 [Python 官方網站](https://www.python.org/downloads/macos/) 安裝 Python 3.10 或更新版本。（macOS 內建的 Python 通常為 3.9，版本太舊。）
2. [下載 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)，然後解壓縮。
3. 按兩下 `啟動影片下載器.command`。瀏覽器會自動開啟 http://localhost:8000 。若第一次開啟時被系統阻擋，請參閱下文「[macOS 第一次開啟](#macos-第一次開啟)」。

### Linux

1. 安裝 Python 及虛擬環境套件，例如 Debian / Ubuntu：`sudo apt install python3 python3-venv python3-pip`
2. [下載 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)，然後解壓縮。
3. 在該資料夾中執行 `./start.sh`。瀏覽器會開啟 http://localhost:8000 。

第一次啟動時，程式會自動安裝其餘元件，可能需要數分鐘。使用期間請保持終端機或命令視窗開啟。若電腦未安裝 Python 3.10 或更新版本，啟動檔會顯示提示及 Python 下載連結，然後停止，不會作出其他更改。

## ⚠️ 選用功能：下載被 X 標為敏感內容的帖子

> [!CAUTION]
> **使用自己的 X 登入資料下載敏感內容，該 X 帳號有可能被限制或封鎖。** 若不想承擔此風險，請不要按「仍然下載」。
>
> 一般公開的 X 影片不必登入。若帖子被 X 標為敏感內容，頁面會顯示警告，並出現「仍然下載（使用瀏覽器的 X 登入）」按鈕。
>
> 若你按下該按鈕，程式會在你的電腦上，暫時讀取你所選瀏覽器中用於登入 X 的 **cookie**（cookie 是瀏覽器儲存在本機的一小段登入資料，用來辨識你已登入某個網站）。程式不會把這些資料另行存檔，也不會上傳到任何地方。
>
> 在 macOS 上，若要讀取 Safari 或 Chrome 的登入資料，須先在「系統設定 → 私隱與安全性 → 完全磁碟取用權限」中允許「終端機」（因為啟動檔在終端機中執行）。使用 Chrome、Edge、Brave 等瀏覽器時，系統亦可能詢問是否允許讀取「鑰匙圈」，請按「允許」。完成後，如欲收回權限，可再關閉「終端機」的完全磁碟取用權限。

## 功能

- 支援[抖音](https://www.douyin.com/)、[TikTok](https://www.tiktok.com/)、[YouTube](https://www.youtube.com/)、[Bilibili](https://www.bilibili.com/)、[Facebook](https://www.facebook.com/) 及 [X](https://x.com/)（前稱 Twitter）的公開影片。
- 抖音影片為原始、無浮水印的版本。
- 可下載抖音圖集（以資料夾儲存，每張圖片獨立存檔）。
- 可選擇最高畫質，或「QuickTime 兼容 H.264」（方便在 Mac 的 QuickTime 播放，預設選項）。最高解像度可在「⚙ 設定」中限制（4K 至 480p）。
- 可只下載音訊，儲存為 MP3。
- 一次可貼上多條連結，每行一條。
- 介面提供 7 種語言，選擇後會自動記住。
- 影片標題中的簡體字會自動轉為繁體字，並用作檔案名稱。

需要登入才能觀看的內容（例如私人影片、只限朋友的貼文）無法下載。

## 新功能與進階設定（1.1 版）

以下功能自 1.1.0 起提供。主畫面保持簡單：貼上連結、選格式、按「開始下載」。較少用的選項都收在格式選單旁的「⚙ 設定」內，設定後會自動記住。

- **停止、暫停與繼續：** 下載中可隨時暫停，之後由停下的位置繼續；停止則會刪除未完成的暫存檔。
- **逐項刪除：** 每個項目的「⋯」選單可選擇「只從記錄移除」，或「刪除檔案…」（先確認，檔案會移到垃圾桶／資源回收筒，仍可還原）。
- **重試：** 失敗或已停止的項目可按「重試」，不必重新貼上連結。
- **Bilibili：** 支援單集影片及多集（分 P）影片。
- **選擇集數：** Bilibili 多集影片及 YouTube 播放清單會彈出集數清單，可勾選、全選或全不選。
- **進度：** 顯示百分比、下載速度、剩餘時間及檔案大小；硬碟空間可能不足時，會在下載前提示。
- **重複下載提示：** 若已下載過同一條影片，會詢問要略過還是再下載一次。
- **字幕（選用）：** YouTube 及 Bilibili 如有字幕，可同時儲存為 `.srt` 檔。
- **「⚙ 設定」：** 最高解像度（不限、4K、1440p、1080p、720p、480p）、儲存位置、字幕、Bilibili 登入。
- **自動更新下載元件：** 程式啟動後，會在背景自動更新 yt-dlp（負責下載的元件），失敗亦不影響下載。

![設定畫面](docs/screenshot-settings.png)

### Bilibili 與登入

不登入時，Bilibili 一般最高只提供 480p 至 720p。若要下載 1080p 或以上，可在「⚙ 設定」開啟「使用瀏覽器的 Bilibili 登入」。

> [!CAUTION]
> **開啟 Bilibili 登入後，你的 Bilibili 帳號有機會被限制。** 若不想承擔此風險，請保持關閉。
>
> 開啟後，每次下載 Bilibili 影片時，程式會在你的電腦上，暫時讀取你所選瀏覽器中 Bilibili 的 **cookie**（瀏覽器儲存在本機的登入資料）。程式不會另行儲存這些資料，也不會上傳到任何地方，亦不會寫入本專案的檔案內。macOS 及各瀏覽器的權限提示，與上文 X 的情況相同。

各版本的改動請見 [CHANGELOG.md](CHANGELOG.md)。設定及下載記錄儲存在你的用戶資料夾內的 `.easy-video-downloader` 資料夾，更新程式時不會遺失。

## 系統需求及測試狀態

- Python 3.10 或更新版本。
- 每次更新均會在 GitHub Actions 上自動測試：啟動程式並實際下載一段抖音影片，同時檢查在沒有 Python 的電腦上，啟動檔能否正確顯示提示。
  - **Windows：** 已通過自動測試（windows-latest，包括以 `start.bat` 啟動並成功下載影片）。
  - **macOS：** 已通過自動測試（macos-latest），並已在配備 Apple 晶片的 Mac 上實際使用。
  - **Linux：** 已通過自動測試（ubuntu-latest）。
- 自動測試亦涵蓋設定、停止及刪除檔案，並會下載一段 Bilibili 影片；在 GitHub 的測試主機上，Bilibili 會拒絕一般的 yt-dlp 連線，因此只驗證了備用路線（官方網頁介面）。一般的 yt-dlp 路線及 Bilibili 登入（1080p 或以上）尚未經過自動測試。

## 詳細說明

### macOS 第一次開啟

若系統顯示無法打開檔案，因為無法驗證開發者：

1. 按住 Control 鍵再按 `啟動影片下載器.command`，選擇「打開」，然後在提示中再按「打開」。
2. 若沒有「打開」選項（macOS 15 或更新版本），請到「系統設定 → 私隱與安全性」，在頁面下方找到該檔案的提示，按「仍要打開」（Open Anyway），然後再按兩下檔案。

這是 macOS 的安全機制，通常只需在第一次開啟時處理。

### Windows

若出現安全性提示，請選擇「執行」或「仍要執行」。請保持黑色的命令視窗開啟，不要關閉。

### Linux

亦可在檔案管理員中按兩下 `start.sh`，並選擇「在終端機中執行」。若提示沒有執行權限，請先執行 `chmod +x start.sh`。

## 使用方法

1. 在抖音、TikTok、YouTube、Bilibili、Facebook 或 X 開啟影片，按「分享」，再選「複製連結」。
2. 將連結貼到影片下載器的輸入框。可一次貼上多條，每行一條。
3. 選擇格式（QuickTime 兼容 H.264、最高畫質或僅音訊 MP3），然後按「開始下載」。如需限制解像度，請先按「⚙ 設定」。
4. 完成後可按「播放」，或按「在 Finder 中顯示」（macOS）／「在資料夾中顯示」（Windows 及 Linux）。
5. 如需切換介面語言，請使用頁面右上角的語言選單。
6. 結束時，關閉終端機或命令視窗，或在視窗中按 Control + C。下次使用時，再按兩下啟動檔即可。

檔案儲存在「下載」資料夾內的「影片下載」子資料夾（例如 `Downloads/影片下載`）。無論介面使用哪種語言，此資料夾名稱均不會改變。

![下載完成畫面](docs/screenshot-done.png)

## 常見問題

**下載的抖音影片會有浮水印嗎？**  
不會。本工具下載的是抖音原始的無浮水印版本。

**可以下載 Facebook 或 X 的影片嗎？**  
可以下載公開的影片。需要登入才能觀看的影片（例如私人或只限朋友）則無法下載。被 X 標為敏感內容的帖子，請參閱上文「選用功能」。

**為什麼有些影片無法下載？**  
私密影片、已刪除的影片，以及需要登入或年齡驗證的影片均無法下載。網絡不穩或平台暫時限制時，請稍後再試。

**會使用我的帳戶資料嗎？**  
一般不會。本工具只在你的電腦上執行，以訪客身份讀取公開影片。只有當 X 帖子被標為敏感內容，而你按下「仍然下載」時，才會如上文所述，暫時讀取你所選瀏覽器中 X 的登入資料。

**按兩下啟動檔後顯示找不到 Python，怎麼辦？**  
請依「快速開始」第 1 步安裝 Python 3.10 或更新版本，然後再按兩下啟動檔。在 Windows 上，安裝時須勾選 **Add python.exe to PATH**。

**下載的影片可以作什麼用途？**  
僅限個人觀看及學習。轉發、重新上載或作商業用途前，請先取得原作者授權，並遵守各平台條款。

## 免責聲明及授權

本工具僅供個人學習使用。請尊重原作者的著作權，並遵守各影片平台的使用條款。本專案與抖音、TikTok、YouTube、Bilibili、Facebook 或 X 均無任何隸屬或官方關係。本軟體依「現況」提供，不作任何保證；因使用本工具而導致的任何損失、帳戶限制或法律責任，須由使用者自行承擔。

完整內容請參閱 [DISCLAIMER.md](DISCLAIMER.md)。本專案以 [MIT License](LICENSE) 授權。
