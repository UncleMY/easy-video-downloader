**繁體中文** · [简体中文](README.zh-CN.md) · [English](README.en.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# 影片下載器 Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue) [![installers](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml)

在電腦上貼上影片連結，即可下載抖音、TikTok、YouTube、Bilibili、Facebook 及 X 的公開影片或音訊。程式只在你的電腦上執行，一般情況下不必登入任何帳戶。

介面提供繁體中文、简体中文、English、日本語、Deutsch、Português 及 हिन्दी，預設為繁體中文，可在頁面右上角切換。

<p align="center">
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-windows-setup.exe"><img src="docs/btn-windows.png" height="72" alt="⬇ Windows 一鍵下載"></a>&nbsp;&nbsp;
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac.dmg"><img src="docs/btn-mac.png" height="72" alt="⬇ Mac 一鍵下載"></a>
</p>

舊款 Intel 晶片的 Mac 請下載 [Intel 版](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac-intel.dmg)。不確定？按畫面左上角蘋果標誌 →「關於這部 Mac」：「晶片」寫 Apple M1、M2 等就用上面的按鈕；寫 Intel 就用 Intel 版。

### 三個步驟就用得

**Windows**

1. 按上面的「Windows 一鍵下載」。如瀏覽器提示此檔案不常見，請選「保留」。
2. 按兩下下載好的 `easy-video-downloader-windows-setup.exe`，程式會自動安裝，不需要管理員密碼。
3. 如出現藍色的「Windows 已保護您的電腦」，按「其他資訊」→「仍要執行」（見下圖）。安裝完成後程式會自動開啟，桌面亦會出現「影片下載器」圖示。

<img src="docs/help-windows.png" width="760" alt="示意圖：Windows SmartScreen 先按「其他資訊」，再按「仍要執行」">

**Mac**

1. 按上面的「Mac 一鍵下載」。
2. 按兩下下載好的 `easy-video-downloader-mac.dmg`，把「Easy Video Downloader」拖到「應用程式」資料夾，然後在「應用程式」中按兩下開啟。
3. 第一次開啟時 macOS 會阻擋：按「完成」，再到「系統設定 → 私隱與安全性」，按「仍要打開」並輸入密碼（見下圖）。只需做一次。

<img src="docs/help-mac.png" width="760" alt="示意圖：macOS 先按「完成」，再到「私隱與安全性」按「仍要打開」">

<sub>上面兩幅是示意圖，不是真實截圖；實際畫面會因系統版本而略有不同。這兩個提示是因為本程式沒有付費的開發者簽署，並非程式有問題。</sub>

開啟後，瀏覽器會自動顯示下載頁面（http://localhost:8000），同時會出現一個小視窗；按小視窗的「結束程式」或關閉它，即可結束。

> [!TIP]
> 如果覺得好用，歡迎按本頁右上角的 ⭐ **Star** 支持，讓更多人找到這個工具。不按 Star 亦可以照常下載及使用。

其他下載：[原始碼 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)（Linux 或想用 Python 執行，見下文「[進階：用原始碼執行](#advanced)」）· [所有版本（Releases）](https://github.com/UncleMY/easy-video-downloader/releases)

![影片下載器主畫面](docs/screenshot-main.png)

## ⚠️ 選用功能：下載被 X 標為敏感內容的帖子

> [!CAUTION]
> **使用自己的 X 登入資料下載敏感內容，該 X 帳號有可能被限制或封鎖。** 若不想承擔此風險，請不要按「仍然下載」。
>
> 一般公開的 X 影片不必登入。若帖子被 X 標為敏感內容，頁面會顯示警告，並出現「仍然下載（使用瀏覽器的 X 登入）」按鈕。
>
> 若你按下該按鈕，程式會在你的電腦上，暫時讀取你所選瀏覽器中用於登入 X 的 **cookie**（cookie 是瀏覽器儲存在本機的一小段登入資料，用來辨識你已登入某個網站）。程式不會把這些資料另行存檔，也不會上傳到任何地方。
>
> 在 macOS 上，若要讀取 Safari 或 Chrome 的登入資料，須先在「系統設定 → 私隱與安全性 → 完全磁碟取用權限」中允許程式：安裝版請允許「Easy Video Downloader」；用原始碼執行時請允許「終端機」。使用 Chrome、Edge、Brave 等瀏覽器時，系統亦可能詢問是否允許讀取「鑰匙圈」，請按「允許」。完成後，如欲收回權限，可再關閉相關的完全磁碟取用權限。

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
- **選擇集數：** Bilibili 多集影片及 YouTube 播放清單會彈出集數清單，可勾選、全選或全不選；每集顯示大約大小，並顯示所選總大小及剩餘空間。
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

## 使用方法

1. 在抖音、TikTok、YouTube、Bilibili、Facebook 或 X 開啟影片，按「分享」，再選「複製連結」。
2. 將連結貼到影片下載器的輸入框。可一次貼上多條，每行一條。
3. 選擇格式（QuickTime 兼容 H.264、最高畫質或僅音訊 MP3），然後按「開始下載」。如需限制解像度，請先按「⚙ 設定」。
4. 完成後可按「播放」，或按「在 Finder 中顯示」（macOS）／「在資料夾中顯示」（Windows 及 Linux）。
5. 如需切換介面語言，請使用頁面右上角的語言選單。
6. 結束時：安裝版請按小視窗的「結束程式」或關閉小視窗；用原始碼執行時，請關閉終端機或命令視窗，或在視窗中按 Control + C。下次使用時，再開啟程式即可。

檔案儲存在「下載」資料夾內的「影片下載」子資料夾（例如 `Downloads/影片下載`）。無論介面使用哪種語言，此資料夾名稱均不會改變。

![下載完成畫面](docs/screenshot-done.png)

## 常見問題

**為什麼 Windows 或 macOS 會顯示安全警告？**  
因為本程式沒有購買付費的開發者簽署，系統無法辨認發行者，所以第一次開啟時會提示。請依上文「三個步驟就用得」處理，只需做一次。程式的原始碼全部公開，安裝檔由 GitHub Actions 自動建立。

**如何更新到新版本？**  
再按一次本頁頂部的下載按鈕，下載後照樣安裝即可（Mac 請先結束程式，再把新版拖到「應用程式」並選擇「取代」）。設定及下載記錄會保留。負責下載的元件 yt-dlp 會在程式開啟後自動更新。

**如何解除安裝？**  
Windows：「設定 → 應用程式」，找到「Easy Video Downloader」並解除安裝。Mac：結束程式後，把「應用程式」中的「Easy Video Downloader」拖到垃圾桶。如要一併刪除設定及記錄，可刪除用戶資料夾內的 `.easy-video-downloader` 資料夾；已下載的影片不會被刪除。

**下載的抖音影片會有浮水印嗎？**  
不會。本工具下載的是抖音原始的無浮水印版本。

**可以下載 Facebook 或 X 的影片嗎？**  
可以下載公開的影片。需要登入才能觀看的影片（例如私人或只限朋友）則無法下載。被 X 標為敏感內容的帖子，請參閱上文「選用功能」。

**為什麼有些影片無法下載？**  
私密影片、已刪除的影片，以及需要登入或年齡驗證的影片均無法下載。網絡不穩或平台暫時限制時，請稍後再試。

**會使用我的帳戶資料嗎？**  
一般不會。本工具只在你的電腦上執行，以訪客身份讀取公開影片。只有當 X 帖子被標為敏感內容，而你按下「仍然下載」時，才會如上文所述，暫時讀取你所選瀏覽器中 X 的登入資料。

**按兩下啟動檔後顯示找不到 Python，怎麼辦？**  
這只會在「進階：用原始碼執行」時出現。一般用戶請改用上文的一鍵安裝版，不需要 Python。如要用原始碼執行，請安裝 Python 3.10 或更新版本；在 Windows 上，安裝時須勾選 **Add python.exe to PATH**。

**下載的影片可以作什麼用途？**  
僅限個人觀看及學習。轉發、重新上載或作商業用途前，請先取得原作者授權，並遵守各平台條款。

## 系統需求及測試狀態

- **安裝版：** Windows 10 或 11（64 位元）；macOS 11 或更新版本（Apple 晶片或 Intel 晶片，請下載對應版本）。不需要另行安裝 Python。
- **原始碼版：** Python 3.10 或更新版本（Windows、macOS 或 Linux）。
- 每次發佈前均會在 GitHub Actions 上自動測試：
  - **Windows 安裝版：** 在 windows-latest 上靜默安裝、檢查開始功能表捷徑、開啟程式（包括小視窗）、實際下載抖音、Bilibili 及 TikTok 影片、測試 yt-dlp 自動更新，最後解除安裝。
  - **macOS 安裝版：** 在 macos-latest（Apple 晶片）及 macos-15-intel（Intel）上掛載 DMG、複製到「應用程式」、開啟程式（包括小視窗）、實際下載影片，並測試 yt-dlp 自動更新。
  - **原始碼版：** 已在 Windows、macOS 及 Linux 上通過自動測試（包括以 `start.bat` 啟動，以及未安裝 Python 時的提示），並已在配備 Apple 晶片的 Mac 上實際使用。
- 自動測試亦涵蓋設定、停止及刪除檔案，並會下載一段 Bilibili 影片；在 GitHub 的測試主機上，Bilibili 會拒絕一般的 yt-dlp 連線，因此只驗證了備用路線（官方網頁介面）。一般的 yt-dlp 路線及 Bilibili 登入（1080p 或以上）尚未經過自動測試。
- 自動測試無法模擬第一次開啟時的系統安全提示（macOS「仍要打開」、Windows SmartScreen），上文的步驟及示意圖是按系統的一般行為撰寫。

<a id="advanced"></a>

## 進階：用原始碼執行（需要 Python）

一般用戶請使用上文的一鍵安裝版。以下方法適合 Linux 用戶，或想自行修改程式的用戶。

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

### 詳細說明

#### macOS 第一次開啟

若系統顯示無法打開檔案，因為無法驗證開發者：

1. 按住 Control 鍵再按 `啟動影片下載器.command`，選擇「打開」，然後在提示中再按「打開」。
2. 若沒有「打開」選項（macOS 15 或更新版本），請到「系統設定 → 私隱與安全性」，在頁面下方找到該檔案的提示，按「仍要打開」（Open Anyway），然後再按兩下檔案。

這是 macOS 的安全機制，通常只需在第一次開啟時處理。

#### Windows

若出現安全性提示，請選擇「執行」或「仍要執行」。請保持黑色的命令視窗開啟，不要關閉。

#### Linux

亦可在檔案管理員中按兩下 `start.sh`，並選擇「在終端機中執行」。若提示沒有執行權限，請先執行 `chmod +x start.sh`。

## 免責聲明及授權

本工具僅供個人學習使用。請尊重原作者的著作權，並遵守各影片平台的使用條款。本專案與抖音、TikTok、YouTube、Bilibili、Facebook 或 X 均無任何隸屬或官方關係。本軟體依「現況」提供，不作任何保證；因使用本工具而導致的任何損失、帳戶限制或法律責任，須由使用者自行承擔。

完整內容請參閱 [DISCLAIMER.md](DISCLAIMER.md)。本專案以 [MIT License](LICENSE) 授權。

安裝版附帶的第三方元件（包括以 GPL-3.0 授權的 FFmpeg）及其授權，請參閱 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
