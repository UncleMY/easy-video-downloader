[繁體中文](README.md) · [简体中文](README.zh-CN.md) · **English** · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)

Paste a video link on your computer to download a public video, or just its audio, from Douyin, TikTok, YouTube, Bilibili, Facebook and X. The program runs only on your computer. For ordinary public videos, you do not need to sign in to anything.

The interface is available in 繁體中文, 简体中文, English, 日本語, Deutsch, Português and हिन्दी. It opens in Traditional Chinese by default; switch languages from the menu at the top right of the page.

### [⬇️ Download Easy Video Downloader (ZIP)](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)

You can also see every version on the [Releases page](https://github.com/UncleMY/easy-video-downloader/releases/latest).

![Main window of the video downloader](docs/screenshot-main-en.png)

## Quick start

### Windows

1. Install [Python](https://www.python.org/downloads/windows/) 3.10 or later. During setup, make sure to tick **Add python.exe to PATH**. (Skip this if you already have it.)
2. [Download the ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) and unzip it.
3. Double-click `start.bat`. Your browser opens http://localhost:8000 .

### macOS

1. Install Python 3.10 or later from the [official Python website](https://www.python.org/downloads/macos/). (The Python that comes with macOS is usually 3.9, which is too old.)
2. [Download the ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) and unzip it.
3. Double-click `啟動影片下載器.command`. Your browser opens http://localhost:8000 . If macOS blocks it the first time, see [Opening on macOS for the first time](#opening-on-macos-for-the-first-time).

### Linux

1. Install Python and its virtual-environment package, for example on Debian / Ubuntu: `sudo apt install python3 python3-venv python3-pip`
2. [Download the ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) and unzip it.
3. Run `./start.sh` in that folder. Your browser opens http://localhost:8000 .

The first launch installs the remaining components automatically and may take a few minutes. Keep the Terminal or command window open while you use the app. If Python 3.10 or later is not installed, the starter shows a message with the Python download link and stops without changing anything.

## ⚠️ Optional feature: X posts marked as sensitive

> [!CAUTION]
> **Downloading sensitive content with your own X sign-in may get that X account restricted or banned.** If you do not want to take that risk, do not click “Download anyway”.
>
> Ordinary public videos on X do not need a sign-in. If X has marked a post as sensitive, the page shows a warning and a button: **Download anyway (use the X sign-in in your browser)**.
>
> If you click that button, the program reads, on your computer only, the **cookie** that your chosen browser uses to sign in to X. A cookie is a small piece of sign-in data that a browser stores on your computer so that a website knows you are signed in. The program does not save this data to another file and does not upload it anywhere.
>
> On macOS, reading Safari or Chrome sign-in data requires **Full Disk Access** for Terminal (the starter runs in Terminal). Open **System Settings → Privacy & Security → Full Disk Access** and turn on Terminal. Chrome, Edge or Brave may also ask for permission to use the Keychain; click **Allow**. When you have finished, you can turn Full Disk Access for Terminal off again.

## Features

- Public videos from [Douyin](https://www.douyin.com/), [TikTok](https://www.tiktok.com/), [YouTube](https://www.youtube.com/), [Bilibili](https://www.bilibili.com/), [Facebook](https://www.facebook.com/) and [X](https://x.com/) (formerly Twitter).
- Douyin videos are saved in the original version, without a watermark.
- Douyin photo posts can be saved too (as a folder, one file per image).
- Choose the best quality, or **H.264 for QuickTime** (easier to play in QuickTime on a Mac, and the default). You can cap the maximum resolution in “⚙ Settings” (from 4K down to 480p).
- Download audio only, as MP3.
- Paste several links at once, one per line.
- The interface comes in 7 languages and remembers your choice.
- Simplified Chinese characters in video titles are converted to Traditional Chinese, and the title is used as the file name.

Content that needs a sign-in to watch (for example private videos or friends-only posts) cannot be downloaded.

## What is new in 1.1, and the settings

These features are available from version 1.1.0. The main screen stays simple: paste a link, choose a format, click **Start download**. Options you rarely need are kept in **⚙ Settings**, next to the format menu, and are remembered.

- **Stop, pause and resume:** pause any download and continue later from where it stopped; stopping deletes the unfinished temporary files.
- **Delete one item at a time:** the “⋯” menu on each finished item offers “Remove from list only” or “Delete file…” (you are asked to confirm, and the file goes to the Trash or Recycle Bin, so you can still restore it).
- **Retry:** failed or stopped items have a **Retry** button, so you do not need to paste the link again.
- **Bilibili:** single videos and multi-part videos.
- **Episode picker:** multi-part Bilibili videos and YouTube playlists open a list where you tick the episodes you want, or select all or none.
- **Progress:** percentage, speed, time left and file size; if free disk space may not be enough, you are warned before the download starts.
- **Duplicate warning:** if you have already downloaded the same video, you are asked whether to skip it or download it again.
- **Subtitles (optional):** when YouTube or Bilibili provide them, subtitles are saved as `.srt` files.
- **⚙ Settings:** maximum resolution (no limit, 4K, 1440p, 1080p, 720p, 480p), save folder, subtitles, Bilibili sign-in.
- **Automatic updates of the download engine:** after the program starts, yt-dlp (the component that does the downloading) updates itself in the background. If that fails, downloads still work.

![Settings window](docs/screenshot-settings-en.png)

### Bilibili and signing in

Without signing in, Bilibili usually offers at most 480p to 720p. For 1080p and higher, turn on “Use my browser’s Bilibili sign-in” in **⚙ Settings**.

> [!CAUTION]
> **If you turn on Bilibili sign-in, your Bilibili account could be restricted.** If you do not want to take that risk, leave it off.
>
> When it is on, each time you download a Bilibili video the program reads, on your computer only, the **cookies** (sign-in data that your browser keeps on your computer) for Bilibili from the browser you chose. The program does not save them, does not upload them anywhere, and never writes them into the project files. The macOS and browser permission prompts are the same as for X above.

See [CHANGELOG.md](CHANGELOG.md) for what changed in each version. Your settings and download history are kept in a `.easy-video-downloader` folder inside your user folder, so they are not lost when you update the program.

## Requirements and test status

- Python 3.10 or later.
- Every update is tested automatically on GitHub Actions: the app is started and actually downloads a Douyin video, and the starter is checked on a computer without Python to make sure it shows the right message.
  - **Windows:** passed automated testing (windows-latest, including starting with `start.bat` and downloading a video).
  - **macOS:** passed automated testing (macos-latest), and used on a Mac with Apple silicon.
  - **Linux:** passed automated testing (ubuntu-latest).
- The automated tests also cover settings, stopping and deleting files, and download a Bilibili video. On GitHub’s test machines Bilibili rejects ordinary yt-dlp connections, so only the fallback route (Bilibili’s public web interface) was verified there. The ordinary yt-dlp route and Bilibili sign-in (1080p and higher) have not been tested automatically.

## More details

### Opening on macOS for the first time

If macOS says the file cannot be opened because the developer cannot be verified:

1. Control-click `啟動影片下載器.command`, choose **Open**, then click **Open** again in the prompt.
2. If there is no **Open** option (macOS 15 or later), go to **System Settings → Privacy & Security**, find the message about the file near the bottom, click **Open Anyway**, and then double-click the file again.

This is a macOS safety check. You usually only need to do it the first time.

### Windows

If a security prompt appears, choose **Run** or **Run anyway**. Keep the black command window open; do not close it.

### Linux

You can also double-click `start.sh` in your file manager and choose **Run in Terminal**. If it says you do not have permission, run `chmod +x start.sh` first.

## How to use

1. On Douyin, TikTok, YouTube, Bilibili, Facebook or X, open the video, tap **Share**, then **Copy link**.
2. Paste the link into the box in the downloader. You can paste several links, one per line.
3. Choose a format (H.264 for QuickTime, best quality, or audio only as MP3), then click **Start download**. To limit the resolution, open **⚙ Settings** first.
4. When it finishes, click **Play**, or **Show in Finder** (macOS) / **Show in folder** (Windows and Linux).
5. To change the interface language, use the language menu at the top right of the page.
6. To quit, close the Terminal or command window, or press Control+C in it. Next time, just double-click the starter again.

Files are saved in a `影片下載` folder inside your Downloads folder (for example `Downloads/影片下載`). The folder name stays the same whichever interface language you use.

![A finished download in the list](docs/screenshot-done-en.png)

## Frequently asked questions

**Do Douyin videos have a watermark?**  
No. The tool downloads Douyin’s original version, without a watermark.

**Can I download Facebook or X videos?**  
Yes, if they are public. Videos that need a sign-in to watch (private or friends-only) cannot be downloaded. For X posts marked as sensitive, see “Optional feature” above.

**Why do some videos fail?**  
Private videos, deleted videos, and videos that need a sign-in or age check cannot be downloaded. If the network is unstable or the platform is temporarily limiting requests, try again later.

**Does it use my account?**  
Usually not. The tool runs only on your computer and reads public videos as a guest. Your browser’s X sign-in data is read only if a post is marked as sensitive and you click **Download anyway**, as described above.

**The starter says Python was not found. What should I do?**  
Install Python 3.10 or later as in step 1 of “Quick start”, then double-click the starter again. On Windows, tick **Add python.exe to PATH** during setup.

**What may I use the files for?**  
Personal viewing and study only. Get permission from the original creator, and follow each platform’s terms, before you repost, re-upload or use the files commercially.

## Disclaimer and licence

This tool is for personal study only. Please respect the copyright of the original creators and the terms of service of each video platform. This project is not affiliated with Douyin, TikTok, YouTube, Bilibili, Facebook or X. The software is provided “as is”, without warranty of any kind; you are solely responsible for any loss, account restriction or legal liability that may arise from using it.

See [DISCLAIMER.md](DISCLAIMER.md) for the full text. This project is released under the [MIT License](LICENSE).
