[繁體中文](README.md) · **简体中文** · [English](README.en.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# 视频下载器 Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue) [![installers](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml)

在电脑上粘贴视频链接，即可下载抖音、TikTok、YouTube、Bilibili、Facebook 和 X 的公开视频或音频。程序只在你的电脑上运行，一般情况下无需登录任何账号。

界面提供繁體中文、简体中文、English、日本語、Deutsch、Português 和 हिन्दी，默认为繁体中文，可在页面右上角切换。

<p align="center">
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-windows-setup.exe"><img src="docs/btn-windows-zh-CN.png" height="72" alt="⬇ Windows 一键下载"></a>&nbsp;&nbsp;
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac.dmg"><img src="docs/btn-mac-zh-CN.png" height="72" alt="⬇ Mac 一键下载"></a>
</p>

旧款 Intel 芯片的 Mac 请下载 [Intel 版](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac-intel.dmg)。不确定？点击屏幕左上角的苹果标志 →“关于本机”：“芯片”显示 Apple M1、M2 等就用上面的按钮；显示 Intel 就用 Intel 版。

### 三步即可使用

**Windows**

1. 点击上面的“Windows 一键下载”。如浏览器提示此文件不常见，请选择“保留”。
2. 双击下载好的 `easy-video-downloader-windows-setup.exe`，程序会自动安装，无需管理员密码。
3. 如出现蓝色的“Windows 已保护你的电脑”，点击“更多信息”→“仍要运行”（见下图）。安装完成后程序会自动打开，桌面上也会出现“视频下载器”图标。

<img src="docs/help-windows-zh-CN.png" width="760" alt="示意图：Windows SmartScreen 先点击“更多信息”，再点击“仍要运行”">

**Mac**

1. 点击上面的“Mac 一键下载”。
2. 双击下载好的 `easy-video-downloader-mac.dmg`，把“Easy Video Downloader”拖到“应用程序”文件夹，然后在“应用程序”中双击打开。
3. 首次打开时 macOS 会阻止：点击“完成”，再到“系统设置 → 隐私与安全性”，点击“仍要打开”并输入密码（见下图）。只需操作一次。

<img src="docs/help-mac-zh-CN.png" width="760" alt="示意图：macOS 先点击“完成”，再到“隐私与安全性”点击“仍要打开”">

<sub>以上两幅是示意图，并非真实截图；实际界面会因系统版本而略有不同。出现这两个提示，是因为本程序没有付费的开发者签名，并不代表程序有问题。</sub>

打开后，浏览器会自动显示下载页面（http://localhost:8000），同时会出现一个小窗口；点击小窗口中的“退出程序”或关闭它，即可退出。

> [!TIP]
> 如果觉得好用，欢迎点击本页右上角的 ⭐ **Star** 支持，让更多人找到这个工具。不点 Star 也可以照常下载和使用。

其他下载：[源代码 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)（Linux 或想用 Python 运行，见下文“[高级：用源代码运行](#advanced)”）· [所有版本（Releases）](https://github.com/UncleMY/easy-video-downloader/releases)

![视频下载器主界面](docs/screenshot-main-zh-CN.png)

## ⚠️ 可选功能：下载被 X 标记为敏感内容的帖子

> [!CAUTION]
> **使用自己的 X 登录信息下载敏感内容，该 X 账号有可能被限制或封禁。** 如果不想承担此风险，请不要点击“仍然下载”。
>
> 一般公开的 X 视频无需登录。如果帖子被 X 标记为敏感内容，页面会显示警告，并出现“仍然下载（使用浏览器中的 X 登录）”按钮。
>
> 如果你点击该按钮，程序会在你的电脑上临时读取你所选浏览器中用于登录 X 的 **cookie**（cookie 是浏览器保存在本机的一小段登录信息，用来识别你已登录某个网站）。程序不会另外保存这些信息，也不会上传到任何地方。
>
> 在 macOS 上，如需读取 Safari 或 Chrome 的登录信息，须先在“系统设置 → 隐私与安全性 → 完全磁盘访问权限”中允许程序：安装版请允许“Easy Video Downloader”；用源代码运行时请允许“终端”。使用 Chrome、Edge、Brave 等浏览器时，系统也可能询问是否允许访问“钥匙串”，请点击“允许”。完成后，如需收回权限，可再关闭相应的完全磁盘访问权限。

## 功能

- 支持[抖音](https://www.douyin.com/)、[TikTok](https://www.tiktok.com/)、[YouTube](https://www.youtube.com/)、[Bilibili](https://www.bilibili.com/)、[Facebook](https://www.facebook.com/) 和 [X](https://x.com/)（原 Twitter）的公开视频。
- 抖音视频为原始无水印版本。
- 可下载抖音图集（以文件夹保存，每张图片单独存为一个文件）。
- 可选择最高画质，或“兼容 QuickTime 的 H.264”（便于在 Mac 的 QuickTime 中播放，默认选项）。最高分辨率可在“⚙ 设置”中限制（4K 至 480p）。
- 可只下载音频，保存为 MP3。
- 可一次粘贴多条链接，每行一条。
- 界面提供 7 种语言，选择后会自动记住。
- 视频标题中的简体字会自动转换为繁体字，并用作文件名。

需要登录才能观看的内容（例如私密视频、仅好友可见的帖子）无法下载。

## 新功能和高级设置（1.1 版）

以下功能自 1.1.0 起提供。主界面保持简单：粘贴链接、选择格式、点击“开始下载”。不常用的选项都收在格式菜单旁的“⚙ 设置”中，设置后会自动记住。

- **停止、暂停和继续：** 下载过程中可随时暂停，之后从停下的位置继续；停止则会删除未完成的临时文件。
- **逐项删除：** 每个项目的“⋯”菜单可选择“仅从记录中移除”，或“删除文件…”（先确认，文件会移到废纸篓／回收站，仍可恢复）。
- **重试：** 失败或已停止的项目可点击“重试”，无需重新粘贴链接。
- **Bilibili：** 支持单集视频和多集（分 P）视频。
- **选择集数：** Bilibili 多集视频和 YouTube 播放列表会弹出集数列表，可勾选、全选或全不选；每集显示大约大小，并显示所选总大小及剩余空间。
- **进度：** 显示百分比、下载速度、剩余时间和文件大小；磁盘空间可能不足时，会在下载前提示。
- **重复下载提示：** 如果已下载过同一个视频，会询问是跳过还是再下载一次。
- **字幕（可选）：** YouTube 和 Bilibili 如有字幕，可同时保存为 `.srt` 文件。
- **“⚙ 设置”：** 最高分辨率（不限、4K、1440p、1080p、720p、480p）、保存位置、字幕、Bilibili 登录。
- **自动更新下载组件：** 程序启动后，会在后台自动更新 yt-dlp（负责下载的组件），失败也不影响下载。

![设置界面](docs/screenshot-settings-zh-CN.png)

### Bilibili 和登录

不登录时，Bilibili 一般最高只提供 480p 至 720p。如需下载 1080p 或以上，可在“⚙ 设置”中开启“使用浏览器中的 Bilibili 登录”。

> [!CAUTION]
> **开启 Bilibili 登录后，你的 Bilibili 账号有可能被限制。** 如果不想承担这个风险，请保持关闭。
>
> 开启后，每次下载 Bilibili 视频时，程序会在你的电脑上，临时读取你所选浏览器中 Bilibili 的 **cookie**（浏览器保存在本机的登录信息）。程序不会另行保存这些信息，也不会上传到任何地方，更不会写入本项目的文件中。macOS 和各浏览器的权限提示，与上文 X 的情况相同。

各版本的改动请见 [CHANGELOG.md](CHANGELOG.md)。设置和下载记录保存在你的用户文件夹内的 `.easy-video-downloader` 文件夹中，更新程序时不会丢失。

## 使用方法

1. 在抖音、TikTok、YouTube、Bilibili、Facebook 或 X 打开视频，点击“分享”，再选择“复制链接”。
2. 将链接粘贴到视频下载器的输入框中。可一次粘贴多条，每行一条。
3. 选择格式（兼容 QuickTime 的 H.264、最高画质或仅音频 MP3），然后点击“开始下载”。如需限制分辨率，请先点击“⚙ 设置”。
4. 完成后可点击“播放”，或点击“在 Finder 中显示”（macOS）／“在文件夹中显示”（Windows 和 Linux）。
5. 如需切换界面语言，请使用页面右上角的语言菜单。
6. 退出时：安装版请点击小窗口中的“退出程序”或关闭小窗口；用源代码运行时，请关闭终端或命令窗口，或在窗口中按 Control + C。下次使用时，再打开程序即可。

文件保存在“下载”文件夹中的“影片下載”子文件夹（例如 `Downloads/影片下載`）。无论界面使用哪种语言，该文件夹名称都不会改变。

![下载完成界面](docs/screenshot-done-zh-CN.png)

## 常见问题

**为什么 Windows 或 macOS 会显示安全警告？**  
因为本程序没有购买付费的开发者签名，系统无法识别发布者，所以首次打开时会提示。请按上文“三步即可使用”处理，只需操作一次。程序的源代码全部公开，安装文件由 GitHub Actions 自动构建。

**如何更新到新版本？**  
再点击一次本页顶部的下载按钮，下载后照常安装即可（Mac 请先退出程序，再把新版拖到“应用程序”并选择“替换”）。设置和下载记录会保留。负责下载的组件 yt-dlp 会在程序打开后自动更新。

**如何卸载？**  
Windows：“设置 → 应用”，找到“Easy Video Downloader”并卸载。Mac：退出程序后，把“应用程序”中的“Easy Video Downloader”拖到废纸篓。如需同时删除设置和记录，可删除用户文件夹中的 `.easy-video-downloader` 文件夹；已下载的视频不会被删除。

**下载的抖音视频会有水印吗？**  
不会。本工具下载的是抖音原始的无水印版本。

**可以下载 Facebook 或 X 的视频吗？**  
可以下载公开的视频。需要登录才能观看的视频（例如私密或仅好友可见）无法下载。被 X 标记为敏感内容的帖子，请参阅上文“可选功能”。

**为什么有些视频无法下载？**  
私密视频、已删除的视频，以及需要登录或年龄验证的视频都无法下载。网络不稳定或平台临时限制时，请稍后再试。

**会使用我的账号信息吗？**  
一般不会。本工具只在你的电脑上运行，以访客身份读取公开视频。只有当 X 帖子被标记为敏感内容，而你点击“仍然下载”时，才会如上文所述，临时读取你所选浏览器中 X 的登录信息。

**双击启动文件后提示找不到 Python，怎么办？**  
这只会在“高级：用源代码运行”时出现。普通用户请改用上文的一键安装版，无需 Python。如要用源代码运行，请安装 Python 3.10 或更高版本；在 Windows 上，安装时须勾选 **Add python.exe to PATH**。

**下载的视频可以用来做什么？**  
仅限个人观看和学习。转发、重新上传或用于商业用途前，请先取得原作者授权，并遵守各平台的条款。

## 系统要求和测试状态

- **安装版：** Windows 10 或 11（64 位）；macOS 11 或更高版本（Apple 芯片或 Intel 芯片，请下载对应版本）。无需另行安装 Python。
- **源代码版：** Python 3.10 或更高版本（Windows、macOS 或 Linux）。
- 每次发布前都会在 GitHub Actions 上自动测试：
  - **Windows 安装版：** 在 windows-latest 上静默安装、检查开始菜单快捷方式、打开程序（包括小窗口）、实际下载抖音、Bilibili 和 TikTok 视频、测试 yt-dlp 自动更新，最后卸载。
  - **macOS 安装版：** 在 macos-latest（Apple 芯片）和 macos-15-intel（Intel）上挂载 DMG、复制到“应用程序”、打开程序（包括小窗口）、实际下载视频，并测试 yt-dlp 自动更新。
  - **源代码版：** 已在 Windows、macOS 和 Linux 上通过自动测试（包括用 `start.bat` 启动，以及未安装 Python 时的提示），并已在搭载 Apple 芯片的 Mac 上实际使用。
- 自动测试还涵盖设置、停止和删除文件，并会下载一段 Bilibili 视频；在 GitHub 的测试主机上，Bilibili 会拒绝普通的 yt-dlp 连接，因此只验证了备用路线（官方网页接口）。普通的 yt-dlp 路线和 Bilibili 登录（1080p 或以上）尚未经过自动测试。
- 自动测试无法模拟首次打开时的系统安全提示（macOS“仍要打开”、Windows SmartScreen），上文的步骤和示意图是按系统的一般行为编写的。

<a id="advanced"></a>

## 高级：用源代码运行（需要 Python）

普通用户请使用上文的一键安装版。以下方法适合 Linux 用户，或想自行修改程序的用户。

### Windows

1. 安装 [Python](https://www.python.org/downloads/windows/) 3.10 或更高版本。安装时请务必勾选 **Add python.exe to PATH**。（已安装可跳过）
2. [下载 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) 并解压。
3. 双击 `start.bat`。浏览器会自动打开 http://localhost:8000 。

### macOS

1. 从 [Python 官方网站](https://www.python.org/downloads/macos/) 安装 Python 3.10 或更高版本。（macOS 自带的 Python 通常是 3.9，版本过旧。）
2. [下载 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) 并解压。
3. 双击 `啟動影片下載器.command`。浏览器会自动打开 http://localhost:8000 。如果首次打开时被系统阻止，请参阅下文“[macOS 首次打开](#macos-首次打开)”。

### Linux

1. 安装 Python 和虚拟环境组件，例如 Debian / Ubuntu：`sudo apt install python3 python3-venv python3-pip`
2. [下载 ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) 并解压。
3. 在该文件夹中运行 `./start.sh`。浏览器会打开 http://localhost:8000 。

首次启动时，程序会自动安装其余组件，可能需要几分钟。使用期间请保持终端或命令窗口打开。如果电脑未安装 Python 3.10 或更高版本，启动文件会显示提示和 Python 下载链接，然后停止运行，不会做其他更改。

### 详细说明

#### macOS 首次打开

如果系统提示无法打开文件，因为无法验证开发者：

1. 按住 Control 键点按 `啟動影片下載器.command`，选择“打开”，然后在提示中再点“打开”。
2. 如果没有“打开”选项（macOS 15 或更高版本），请前往“系统设置 → 隐私与安全性”，在页面下方找到该文件的提示，点击“仍要打开”，然后再双击文件。

这是 macOS 的安全机制，通常只需在首次打开时处理。

#### Windows

如果出现安全提示，请选择“运行”或“仍要运行”。请保持黑色的命令窗口打开，不要关闭。

#### Linux

也可以在文件管理器中双击 `start.sh`，并选择“在终端中运行”。如果提示没有执行权限，请先运行 `chmod +x start.sh`。

## 免责声明和许可

本工具仅供个人学习使用。请尊重原作者的著作权，并遵守各视频平台的使用条款。本项目与抖音、TikTok、YouTube、Bilibili、Facebook 或 X 均无任何隶属或官方关系。本软件按“现状”提供，不作任何保证；因使用本工具而导致的任何损失、账号限制或法律责任，均由使用者自行承担。

完整内容请参阅 [DISCLAIMER.md](DISCLAIMER.md)。本项目采用 [MIT License](LICENSE) 授权。

安装版附带的第三方组件（包括以 GPL-3.0 许可的 FFmpeg）及其许可，请参阅 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
