[繁體中文](README.md) · [简体中文](README.zh-CN.md) · **English** · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue) [![installers](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml)

Paste a video link on your computer to download a public video, or just its audio, from Douyin, TikTok, YouTube, Bilibili, Facebook and X. The program runs only on your computer. For ordinary public videos, you do not need to sign in to anything.

The interface is available in 繁體中文, 简体中文, English, 日本語, Deutsch, Português and हिन्दी. It opens in Traditional Chinese by default; switch languages from the menu at the top right of the page.

<p align="center">
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-windows-setup.exe"><img src="docs/btn-windows-en.png" height="72" alt="⬇ Download for Windows"></a>&nbsp;&nbsp;
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac.dmg"><img src="docs/btn-mac-en.png" height="72" alt="⬇ Download for Mac"></a>
</p>

Older Mac with an Intel chip? Download the [Intel version](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac-intel.dmg). Not sure? Click the Apple menu at the top left → **About This Mac**: if **Chip** says Apple M1, M2 and so on, use the button above; if it says Intel, use the Intel version.

### Three steps to start

**Windows**

1. Click **Download for Windows** above. If your browser says the file is not commonly downloaded, choose **Keep**.
2. Double-click the downloaded `easy-video-downloader-windows-setup.exe`. It installs by itself and does not need an administrator password.
3. If a blue “Windows protected your PC” window appears, click **More info** → **Run anyway** (see the picture). When installation finishes, the program opens, and an “Easy Video Downloader” icon appears on your desktop.

<img src="docs/help-windows-en.png" width="760" alt="Illustration: in Windows SmartScreen, click “More info”, then “Run anyway”">

**Mac**

1. Click **Download for Mac** above.
2. Double-click the downloaded `easy-video-downloader-mac.dmg`, drag **Easy Video Downloader** onto the **Applications** folder, then double-click it in Applications.
3. The first time, macOS blocks it: click **Done**, then go to **System Settings → Privacy & Security**, click **Open Anyway** and enter your password (see the picture). You only need to do this once.

<img src="docs/help-mac-en.png" width="760" alt="Illustration: on macOS, click “Done”, then “Open Anyway” in Privacy & Security">

<sub>These two pictures are illustrations, not real screenshots; the real windows differ slightly between system versions. The warnings appear because the program has no paid developer signature, not because something is wrong with it.</sub>

Once it opens, your browser shows the download page (http://localhost:8000), and a small window appears. To quit, click **Quit** in the small window or close it.

> [!TIP]
> If you find it useful, please click ⭐ **Star** at the top right of this page so more people can find it. You can download and use it without starring.

Other downloads: [source code ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) (for Linux or running with Python, see “[Advanced: run from source](#advanced)” below) · [all versions (Releases)](https://github.com/UncleMY/easy-video-downloader/releases)

![Main window of the video downloader](docs/screenshot-main-en.png)

## ⚠️ Optional feature: X posts marked as sensitive

> [!CAUTION]
> **Downloading sensitive content with your own X sign-in may get that X account restricted or banned.** If you do not want to take that risk, do not click “Download anyway”.
>
> Ordinary public videos on X do not need a sign-in. If X has marked a post as sensitive, the page shows a warning and a button: **Download anyway (use the X sign-in in your browser)**.
>
> If you click that button, the program reads, on your computer only, the **cookie** that your chosen browser uses to sign in to X. A cookie is a small piece of sign-in data that a browser stores on your computer so that a website knows you are signed in. The program does not save this data to another file and does not upload it anywhere.
>
> On macOS, reading Safari or Chrome sign-in data requires **Full Disk Access** in System Settings → Privacy & Security → Full Disk Access: allow **Easy Video Downloader** if you use the installed app, or **Terminal** if you run from source. With Chrome, Edge, Brave and similar browsers, macOS may also ask for access to the keychain; click **Allow**. You can turn Full Disk Access off again afterwards.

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
- **Episode picker:** multi-part Bilibili videos and YouTube playlists open a list where you tick the episodes you want, or select all or none. Each item shows its approximate size, with the total of your selection and the free space.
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

## How to use

1. On Douyin, TikTok, YouTube, Bilibili, Facebook or X, open the video, tap **Share**, then **Copy link**.
2. Paste the link into the box in the downloader. You can paste several links, one per line.
3. Choose a format (H.264 for QuickTime, best quality, or audio only as MP3), then click **Start download**. To limit the resolution, open **⚙ Settings** first.
4. When it finishes, click **Play**, or **Show in Finder** (macOS) / **Show in folder** (Windows and Linux).
5. To change the interface language, use the language menu at the top right of the page.
6. To quit: in the installed app, click **Quit** in the small window or close it; when running from source, close the Terminal or command window, or press Control+C in it. Next time, just open the program again.

Files are saved in a `影片下載` folder inside your Downloads folder (for example `Downloads/影片下載`). The folder name stays the same whichever interface language you use.

![A finished download in the list](docs/screenshot-done-en.png)

## Frequently asked questions

**Why do Windows and macOS show a security warning?**  
The program has no paid developer signature, so the system cannot identify the publisher and warns you the first time. Follow “Three steps to start” above; you only need to do it once. All the source code is public, and the installers are built automatically by GitHub Actions.

**How do I update to a new version?**  
Click the download button at the top of this page again and install as before (on a Mac, quit the program first, then drag the new version to Applications and choose **Replace**). Your settings and history are kept. yt-dlp, the download component, updates itself after the program opens.

**How do I uninstall it?**  
Windows: Settings → Apps, find “Easy Video Downloader” and uninstall it. Mac: quit the program, then drag **Easy Video Downloader** from Applications to the Trash. To remove settings and history too, delete the `.easy-video-downloader` folder in your user folder; downloaded videos are not deleted.

**Do Douyin videos have a watermark?**  
No. The tool downloads Douyin’s original version, without a watermark.

**Can I download Facebook or X videos?**  
Yes, if they are public. Videos that need a sign-in to watch (private or friends-only) cannot be downloaded. For X posts marked as sensitive, see “Optional feature” above.

**Why do some videos fail?**  
Private videos, deleted videos, and videos that need a sign-in or age check cannot be downloaded. If the network is unstable or the platform is temporarily limiting requests, try again later.

**Does it use my account?**  
Usually not. The tool runs only on your computer and reads public videos as a guest. Your browser’s X sign-in data is read only if a post is marked as sensitive and you click **Download anyway**, as described above.

**Double-clicking the starter says Python was not found. What now?**  
This only happens with “Advanced: run from source”. Most people should use the one-click installers above, which do not need Python. To run from source, install Python 3.10 or later; on Windows, tick **Add python.exe to PATH** during installation.

**What may I use the files for?**  
Personal viewing and study only. Get permission from the original creator, and follow each platform’s terms, before you repost, re-upload or use the files commercially.

## Requirements and test status

- **Installed app:** Windows 10 or 11 (64-bit); macOS 11 or later (Apple silicon or Intel; download the matching version). No separate Python needed.
- **From source:** Python 3.10 or later (Windows, macOS or Linux).
- Every release is tested automatically on GitHub Actions:
  - **Windows installer:** on windows-latest it is installed silently, the Start menu shortcut is checked, the program is opened (including the small window), Douyin, Bilibili and TikTok videos are actually downloaded, the yt-dlp self-update is tested, and finally it is uninstalled.
  - **macOS installer:** on macos-latest (Apple silicon) and macos-15-intel (Intel) the DMG is mounted, the app is copied to Applications and opened (including the small window), videos are actually downloaded, and the yt-dlp self-update is tested.
  - **From source:** passed automated testing on Windows, macOS and Linux (including starting with `start.bat` and the message shown when Python is missing), and used on a Mac with Apple silicon.
- The automated tests also cover settings, stopping and deleting files, and download a Bilibili video. On GitHub’s test machines Bilibili rejects ordinary yt-dlp connections, so only the fallback route (Bilibili’s public web interface) was verified there. The ordinary yt-dlp route and Bilibili sign-in (1080p and higher) have not been tested automatically.
- Automated tests cannot reproduce the first-launch security prompts (macOS “Open Anyway”, Windows SmartScreen); the steps and illustrations above describe how the systems normally behave.

<a id="advanced"></a>

## Advanced: run from source (Python needed)

Most people should use the one-click installers above. The method below is for Linux users and for people who want to change the program.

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

### More details

#### Opening on macOS for the first time

If macOS says the file cannot be opened because the developer cannot be verified:

1. Control-click `啟動影片下載器.command`, choose **Open**, then click **Open** again in the prompt.
2. If there is no **Open** option (macOS 15 or later), go to **System Settings → Privacy & Security**, find the message about the file near the bottom, click **Open Anyway**, and then double-click the file again.

This is a macOS safety check. You usually only need to do it the first time.

#### Windows

If a security prompt appears, choose **Run** or **Run anyway**. Keep the black command window open; do not close it.

#### Linux

You can also double-click `start.sh` in your file manager and choose **Run in Terminal**. If it says you do not have permission, run `chmod +x start.sh` first.

## Disclaimer and licence

This tool is for personal study only. Please respect the copyright of the original creators and the terms of service of each video platform. This project is not affiliated with Douyin, TikTok, YouTube, Bilibili, Facebook or X. The software is provided “as is”, without warranty of any kind; you are solely responsible for any loss, account restriction or legal liability that may arise from using it.

See [DISCLAIMER.md](DISCLAIMER.md) for the full text. This project is released under the [MIT License](LICENSE).

For the third-party components bundled with the installers (including FFmpeg, licensed under GPL-3.0) and their licences, see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
