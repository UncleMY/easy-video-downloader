# 影片下載器 / Video Downloader

[中文說明](#影片下載器) · [English](#video-downloader)

---

# 影片下載器

在電腦上貼上影片連結，即可下載公開影片或音訊。程式只在你的電腦上執行，一般情況下不必登入任何帳戶。

![影片下載器主畫面](docs/screenshot-main.png)

![下載完成畫面](docs/screenshot-done.png)

## 功能

- 支援[抖音](https://www.douyin.com/)、[TikTok](https://www.tiktok.com/)、[YouTube](https://www.youtube.com/)、[Facebook](https://www.facebook.com/) 及 [X](https://x.com/)（前稱 Twitter）的公開影片。
- 下載的抖音影片為原始、無浮水印的版本。
- 亦可下載抖音圖集（以資料夾儲存，每張圖片獨立存檔）。
- 可選擇最高畫質、較小的 720p，或「QuickTime 兼容 H.264」模式（方便在 Mac 的 QuickTime 播放，最高 1080p）。
- 可只下載音訊，儲存為 MP3。
- 一次可貼上多條連結，逐行處理。

需要登入才能觀看的內容（例如私人影片、只限朋友的貼文），本工具無法下載。關於被 X 標為敏感內容的帖子，請見下方「選用功能」說明。

## 系統需求

- 已安裝 [Python](https://www.python.org/downloads/) 3.10 或更新版本（第一次啟動時，程式會自動安裝其餘元件）。
- 作業系統：
  - **macOS：** 已在配備 Apple 晶片（Apple Silicon）的 Mac 上測試。
  - **Linux：** 已測試。
  - **Windows：已通過 GitHub Actions 自動測試（windows-latest，以 start.bat 啟動並成功下載影片）**

## 安裝方法

請先從本專案的 GitHub 頁面下載壓縮檔：按 **Code**，再按 **Download ZIP**。下載後解壓縮到任意資料夾（例如桌面）。

### 如何確認已安裝 Python

- **macOS 或 Linux：** 開啟「終端機」，輸入 `python3 --version` 後按 Enter。若顯示 `Python 3.10` 或更新版本，即可。
- **Windows：** 開啟「命令提示字元」或 PowerShell，輸入 `python --version` 後按 Enter。若顯示 `Python 3.10` 或更新版本，即可。

若未安裝，或版本過舊，請到 [Python 官方下載頁](https://www.python.org/downloads/) 安裝最新版本。在 Windows 安裝時，請勾選 **Add python.exe to PATH**（將 Python 加入系統路徑），否則啟動檔可能找不到 Python。

### macOS

1. 打開解壓縮後的資料夾。
2. 按兩下 `啟動影片下載器.command`。
3. 若系統顯示無法開啟，因為無法驗證開發者：按住 Control 鍵再按該檔案，選擇「打開」，並在提示中再次確認。此為 macOS 的安全機制，第一次開啟時需要這樣做。
4. 會出現一個終端機視窗。第一次啟動可能需要數分鐘，以便安裝所需元件。請保持該視窗開啟。
5. 約兩秒後，瀏覽器會自動打開 http://localhost:8000 。若未自動開啟，請在瀏覽器網址列自行輸入該網址。

### Linux

1. 打開解壓縮後的資料夾。
2. 按兩下 `start.sh`。若系統要求以「在終端機中執行」的方式開啟，請選擇該選項。也可以在終端機中進入該資料夾，執行：

   ```bash
   chmod +x start.sh
   ./start.sh
   ```

3. 第一次啟動可能需要數分鐘。請保持終端機視窗開啟。
4. 瀏覽器應會打開 http://localhost:8000 ；若沒有，請自行在瀏覽器輸入該網址。

若系統提示找不到 Python，可先安裝（以 Debian / Ubuntu 為例）：

```bash
sudo apt install python3 python3-venv python3-pip
```

### Windows

1. 打開解壓縮後的資料夾。
2. 按兩下 `start.bat`。
3. 若出現安全性提示，請選擇仍要執行。
4. 第一次啟動可能需要數分鐘。請保持黑色的命令視窗開啟，不要關閉。
5. 瀏覽器應會打開 http://localhost:8000 ；若沒有，請自行在瀏覽器輸入該網址。

> **Windows：已通過 GitHub Actions 自動測試（windows-latest，以 start.bat 啟動並成功下載影片）**

## 使用方法

1. 在抖音、TikTok、YouTube、Facebook 或 X 開啟要下載的影片，按「分享」，再選擇「複製連結」。
2. 回到影片下載器頁面，將連結貼到輸入框。可以一次貼上多條，每行一條。
3. 選擇格式：
   - **影片（最高畫質）：** 盡量下載最好的畫質。
   - **影片（QuickTime 兼容 H.264，最高 1080p）：** 較容易在 Mac 的 QuickTime 播放。
   - **影片（720p，檔案較小）：** 畫質較低，檔案較小。
   - **僅音訊（MP3）：** 只儲存聲音。
4. 按「開始下載」。完成後可按「播放」，或按「在 Finder 中顯示」（macOS）／「在資料夾中顯示」（Windows 與 Linux）。
5. 使用期間請不要關閉啟動時開啟的終端機或命令視窗。若要結束，可關閉該視窗，或在視窗中按 Control + C。下次使用時，再按兩下啟動檔即可。

檔案預設儲存在電腦的「下載」資料夾內的「影片下載」子資料夾（例如 macOS 與 Linux 為 `Downloads/影片下載`）。

![下載完成畫面](docs/screenshot-done.png)

## 選用功能：下載被 X 標為敏感內容的帖子

一般公開的 X 影片不必登入。若帖子被 X 標為敏感內容，頁面會顯示警告，並出現「仍然下載（使用瀏覽器的 X 登入）」按鈕。

若你按下該按鈕，程式會在你的電腦上，暫時讀取你所選擇之瀏覽器中，用於登入 X 的 **cookie**（cookie 是瀏覽器儲存在本機的一小段登入資料，用來辨識你已登入某個網站）。程式不會把這些資料另外存檔，也不會上傳到其他地方。

**請注意：使用自己的 X 登入資料下載敏感內容，該 X 帳號有可能被限制或封鎖。** 若不想承擔此風險，請不要按「仍然下載」。

在 macOS 上，若要讀取 Safari 或 Chrome 的登入資料，需要先在「系統設定 → 私隱與安全性 → 完全磁碟取用權限」中，允許「終端機」（因為啟動檔是在終端機中執行）。使用 Chrome、Edge、Brave 等瀏覽器時，系統也可能詢問是否允許讀取「鑰匙圈」，請按「允許」。下載完成後，若希望收回權限，可再將「終端機」的完全磁碟取用權限關閉。

## 常見問題

**下載的抖音影片會有浮水印嗎？**  
不會。本工具下載的是抖音原始的無浮水印版本。

**可以下載 Facebook 或 X 的影片嗎？**  
可以下載公開的影片。需要登入才能觀看的影片（例如私人或只限朋友）則無法下載。被 X 標為敏感內容的帖子，請見上一節。

**可以下載抖音圖集嗎？**  
可以。圖集會以資料夾形式儲存，每張圖片獨立存檔。

**為什麼有些影片無法下載？**  
私密影片、已刪除的影片，以及需要登入或年齡驗證的影片均無法下載。網絡不穩或平台暫時限制時，請稍後再試。YouTube 有時會要求確認「不是機械人」，稍後再試，或改用已在瀏覽器登入的方式，通常可以解決。

**會使用我的帳戶資料嗎？**  
一般不會。本工具只在你的電腦上執行，以訪客身份讀取公開影片。只有當 X 帖子被標為敏感內容，而你按下「仍然下載」時，才會如上一節所述，臨時讀取你選擇的瀏覽器中 X 的登入資料。

**檔案儲存在哪裡？**  
在「下載」資料夾中的「影片下載」子資料夾。可在頁面上方按「開啟資料夾」。

**按兩下啟動檔沒有反應，或提示找不到 Python，怎麼辦？**  
請依上文「如何確認已安裝 Python」檢查，並在必要時重新安裝 Python。在 Windows 請確認安裝時已勾選 Add python.exe to PATH。在 macOS，若系統阻擋啟動檔，請使用 Control + 按一下 →「打開」。

**下載的影片可以作什麼用途？**  
僅限個人觀看及學習。轉發、重新上載或作商業用途前，請先取得原作者授權，並遵守各平台條款。

## 免責聲明

本工具僅供個人學習使用。請尊重原作者的著作權，並遵守各影片平台的使用條款。使用本工具下載、儲存或使用任何內容前，應自行確認已獲得合法授權。

本專案與抖音（Douyin）、TikTok、YouTube、Facebook 或 X（Twitter）均無任何隸屬、合作或官方關係，亦未獲得上述平台授權或背書。

本軟體依「現況」提供，不對下載結果、可用性、安全性或是否符合任何用途作出保證。因使用本工具而導致的任何損失、帳戶限制或法律責任，須由使用者自行承擔。

完整說明亦見 [DISCLAIMER.md](DISCLAIMER.md)。本專案以 [MIT License](LICENSE) 授權。

---

# Video Downloader

Paste a video link on your computer to download a public video or its audio. The program runs only on your computer. For ordinary public videos, you do not need to sign in.

![Main window of the video downloader](docs/screenshot-main.png)

![A finished download in the list](docs/screenshot-done.png)

## What it does

- Downloads public videos from [Douyin](https://www.douyin.com/), [TikTok](https://www.tiktok.com/), [YouTube](https://www.youtube.com/), [Facebook](https://www.facebook.com/), and [X](https://x.com/) (formerly Twitter).
- Douyin videos are saved in the original version, without a watermark.
- Douyin photo carousels can also be saved (as a folder of individual images).
- You can choose the best quality, a smaller 720p file, or **H.264 compatible with QuickTime** (easier to play in QuickTime on a Mac, up to 1080p).
- You can download audio only, as an MP3 file.
- You can paste several links at once, one per line.

Videos that require an account to watch (for example private videos, or posts limited to friends) cannot be downloaded. For X posts marked as sensitive, see “Optional feature” below.

## Requirements

- [Python](https://www.python.org/downloads/) 3.10 or later (the first time you start the app, it installs the remaining components for you).
- Operating systems:
  - **macOS:** Tested on a Mac with Apple silicon.
  - **Linux:** Tested.
  - **Windows: passed automated testing on GitHub Actions (windows-latest; started with start.bat and downloaded a video successfully)**

## Install and start

Download a ZIP file from this project’s GitHub page: click **Code**, then **Download ZIP**. Unzip it into any folder (for example your desktop).

### Check whether Python is installed

- **macOS or Linux:** Open Terminal, type `python3 --version`, and press Enter. You should see `Python 3.10` or later.
- **Windows:** Open Command Prompt or PowerShell, type `python --version`, and press Enter. You should see `Python 3.10` or later.

If Python is missing or too old, install the current version from the [official Python downloads page](https://www.python.org/downloads/). On Windows, tick **Add python.exe to PATH** during setup, otherwise the starter file may not find Python.

### macOS

1. Open the unzipped folder.
2. Double-click `啟動影片下載器.command`.
3. If macOS says the file cannot be opened because the developer cannot be verified: Control-click the file, choose **Open**, and confirm. This is Gatekeeper, macOS’s safety check; you typically only need to do this the first time.
4. A Terminal window will open. The first launch may take a few minutes while components are installed. Leave that window open.
5. After about two seconds, your browser should open http://localhost:8000 . If it does not, type that address into the browser yourself.

### Linux

1. Open the unzipped folder.
2. Double-click `start.sh`. If your desktop asks whether to run it in a terminal, choose that option. You can also open a terminal in the folder and run:

   ```bash
   chmod +x start.sh
   ./start.sh
   ```

3. The first launch may take a few minutes. Leave the terminal window open.
4. Your browser should open http://localhost:8000 ; if it does not, enter that address yourself.

If Python is missing, install it first (Debian / Ubuntu example):

```bash
sudo apt install python3 python3-venv python3-pip
```

### Windows

1. Open the unzipped folder.
2. Double-click `start.bat`.
3. If Windows shows a security prompt, choose to run it anyway.
4. The first launch may take a few minutes. Leave the black command window open; do not close it.
5. Your browser should open http://localhost:8000 ; if it does not, enter that address yourself.

> **Windows: passed automated testing on GitHub Actions (windows-latest; started with start.bat and downloaded a video successfully)**

## How to use

1. On Douyin, TikTok, YouTube, Facebook, or X, open the video, tap **Share**, and copy the link.
2. In the downloader page, paste the link into the box. You can paste several links, one per line.
3. Choose a format:
   - **Best quality video**
   - **H.264 video compatible with QuickTime** (up to 1080p; easier to play in QuickTime on a Mac)
   - **720p video** (smaller file)
   - **Audio only (MP3)**
4. Click **Start download**. When it finishes, you can play the file or show it in the folder (Finder on macOS).
5. Do not close the Terminal or command window while you are using the app. To quit, close that window, or press Control+C in it. Next time, just double-click the starter file again.

Files are saved in a `影片下載` folder inside your Downloads folder.

![A finished download in the list](docs/screenshot-done.png)

## Optional feature: X posts marked as sensitive

Ordinary public videos on X do not require a sign-in. If a post is marked sensitive, the page shows a warning and a button: **Download anyway (use the X sign-in in your browser)**.

If you click that button, the program reads, on your computer only, the **cookie** that your chosen browser uses to sign in to X. A cookie is a small piece of sign-in data that a browser stores on your computer so a website can recognise that you are already signed in. The program does not save this data to another file, and it does not upload it anywhere.

**Warning: downloading sensitive content with your own X sign-in may get that X account restricted or banned.** If you do not want to take that risk, do not click the button.

On macOS, reading Safari or Chrome sign-in data requires **Full Disk Access** for Terminal (the starter file runs in Terminal). Open **System Settings → Privacy & Security → Full Disk Access** and enable Terminal. Chrome, Edge, or Brave may also ask for permission to use the Keychain; choose Allow. When you have finished, you can turn Full Disk Access for Terminal back off if you prefer.

## Frequently asked questions

**Do Douyin videos have a watermark?**  
No. The file is the original version, without a watermark.

**Can I download Facebook or X videos?**  
Yes, if they are public. Videos that require a sign-in (private, or friends only) cannot be downloaded. For X posts marked sensitive, see the previous section.

**Can I download a Douyin photo carousel?**  
Yes. It is saved as a folder, with each image in its own file.

**Why do some videos fail?**  
Private videos, deleted videos, and videos that need a sign-in or age check cannot be downloaded. If the network is unstable or the platform is temporarily blocking requests, try again later. YouTube sometimes asks to confirm you are not a bot; waiting and trying again, or using a signed-in browser, often helps.

**Does this use my account?**  
Usually not. The tool runs on your computer and reads public videos as a guest. Your browser’s X sign-in data is read only if a post is marked sensitive and you click **Download anyway**, as described above.

**Where are the files saved?**  
In a `影片下載` subfolder of your Downloads folder. You can also click **Open folder** on the page.

**Nothing happens when I double-click the starter, or it says Python was not found.**  
Follow “Check whether Python is installed” above, and reinstall Python if needed. On Windows, make sure **Add python.exe to PATH** was ticked. On macOS, if the starter is blocked, Control-click the file and choose **Open**.

**What may I use the files for?**  
Personal viewing and study only. Get permission from the original author, and follow each platform’s terms, before you repost, re-upload, or use the files commercially.

## Disclaimer

This tool is for personal study only. Please respect the copyright of the original authors and the terms of service of each video platform. Before you download, store, or use any content, you are responsible for confirming that you have the legal right to do so.

This project is not affiliated with, endorsed by, or associated with Douyin, TikTok, YouTube, Facebook, or X (Twitter). It is not an official product of those platforms.

The software is provided “as is”, without warranty of any kind, including fitness for a particular purpose, availability, or security. You use it at your own risk. You are solely responsible for any loss, account restriction, or legal liability that may arise from your use of this tool.

See also [DISCLAIMER.md](DISCLAIMER.md). This project is released under the [MIT License](LICENSE).
