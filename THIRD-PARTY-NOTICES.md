# 第三方元件 / Third-party components

本專案的程式碼以 MIT 授權發佈（見 [LICENSE](LICENSE)）。Windows 及 macOS 安裝版另外附帶以下獨立的第三方元件，各自沿用其原有授權。
The project's own code is released under the MIT License (see [LICENSE](LICENSE)). The Windows and macOS installers also bundle the following separate third-party components, each under its own licence.

| 元件 / Component | 用途 / Purpose | 授權 / Licence |
|---|---|---|
| [FFmpeg](https://ffmpeg.org/)（由 [imageio-ffmpeg](https://github.com/imageio/imageio-ffmpeg) 提供的預編譯版本 / prebuilt binary shipped by imageio-ffmpeg） | 合併影片及音訊、轉換 MP3 / merging video and audio, MP3 conversion | **GPL-3.0-or-later**（此版本以 `--enable-gpl --enable-version3` 編譯 / this build is configured with `--enable-gpl --enable-version3`） |
| [Python](https://www.python.org/) | 執行環境 / runtime | PSF License |
| [Tcl/Tk](https://www.tcl.tk/) | 「結束程式」小視窗 / the small "Quit" window | Tcl/Tk License (BSD-style) |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | 下載 YouTube、TikTok 等網站 / downloading from YouTube, TikTok and others | Unlicense |
| [Flask](https://flask.palletsprojects.com/)、Werkzeug、Jinja2、Click、ItsDangerous、MarkupSafe | 本機網頁伺服器 / local web server | BSD-3-Clause |
| [imageio-ffmpeg](https://github.com/imageio/imageio-ffmpeg) | 尋找 FFmpeg / locating FFmpeg | BSD-2-Clause |
| [opencc-python-reimplemented](https://github.com/yichen0831/opencc-python) | 簡繁轉換 / Chinese script conversion | Apache-2.0 |
| [truststore](https://github.com/sethmlarson/truststore) | 使用系統的憑證 / system certificates | MIT |
| [Send2Trash](https://github.com/arsenetar/send2trash) | 把檔案移到垃圾桶 / moving files to the Trash | BSD-3-Clause |
| yt-dlp 的相依元件 / yt-dlp dependencies（certifi、Brotli、mutagen、pycryptodomex、websockets、requests、urllib3、curl_cffi 等 / etc.） | 網絡及解碼 / networking and decoding | MPL-2.0、MIT、GPL-2.0-or-later（mutagen）、BSD、Apache-2.0 等 / etc. |
| [PyInstaller](https://pyinstaller.org/) 啟動程式 / bootloader | 打包 / packaging | GPL-2.0 with a bootloader exception |

## FFmpeg

安裝版內的 FFmpeg 是 imageio-ffmpeg 0.8.1 附帶的預編譯執行檔，未經修改，以獨立程式的方式執行（本程式透過命令列呼叫它）。FFmpeg 以 GNU 通用公共授權條款第 3 版或更新版本（GPL-3.0-or-later）發佈，授權全文見 <https://www.gnu.org/licenses/gpl-3.0.html>。FFmpeg 的原始碼可在 <https://ffmpeg.org/download.html> 取得；imageio-ffmpeg 取得這些執行檔的方式見 <https://github.com/imageio/imageio-ffmpeg>。如需本專案所附版本的完整對應原始碼，請在 GitHub 開 Issue，我們會提供。

The FFmpeg inside the installers is the unmodified prebuilt executable shipped with imageio-ffmpeg 0.8.1. It runs as a separate program that this app calls from the command line. FFmpeg is licensed under the GNU General Public License version 3 or later (GPL-3.0-or-later); the full text is at <https://www.gnu.org/licenses/gpl-3.0.html>. FFmpeg source code is available at <https://ffmpeg.org/download.html>, and the way imageio-ffmpeg obtains these executables is described at <https://github.com/imageio/imageio-ffmpeg>. If you need the complete corresponding source code for the exact version we ship, please open an issue on GitHub and we will provide it.

用原始碼執行（進階方法）時，FFmpeg 由 pip 安裝的 imageio-ffmpeg 提供，本專案不另行發佈。
When you run from source (the advanced method), FFmpeg comes from imageio-ffmpeg installed by pip and is not distributed by this project.
