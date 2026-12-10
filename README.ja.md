[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · **日本語** · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# 動画ダウンローダー Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue) [![installers](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/installers.yml)

パソコンで動画のリンクを貼り付けるだけで、Douyin（抖音）、TikTok、YouTube、Bilibili、Facebook、X の公開動画や音声をダウンロードできます。プログラムはお使いのパソコン上だけで動作し、通常はどのアカウントにもログインする必要はありません。

画面は 繁體中文、简体中文、English、日本語、Deutsch、Português、हिन्दी に対応しています。初期設定は繁体字中国語で、ページ右上のメニューから切り替えられます。

<p align="center">
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-windows-setup.exe"><img src="docs/btn-windows-ja.png" height="72" alt="⬇ Windows 版をダウンロード"></a>&nbsp;&nbsp;
  <a href="https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac.dmg"><img src="docs/btn-mac-ja.png" height="72" alt="⬇ Mac 版をダウンロード"></a>
</p>

Intel チップ搭載の古い Mac では [Intel 版](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader-mac-intel.dmg)をダウンロードしてください。わからない場合は、画面左上のアップルメニュー →「この Mac について」を開きます。「チップ」が Apple M1、M2 などなら上のボタン、Intel なら Intel 版です。

### 3 ステップで使えます

**Windows**

1. 上の「Windows 版をダウンロード」を押します。ブラウザーに「一般的にダウンロードされていません」などと表示されたら「保存」を選びます。
2. ダウンロードした `easy-video-downloader-windows-setup.exe` をダブルクリックします。自動でインストールされ、管理者パスワードは不要です。
3. 青い「Windows によって PC が保護されました」が表示されたら、「詳細情報」→「実行」を押します（下の図）。インストールが終わるとプログラムが開き、デスクトップに「動画ダウンローダー」のアイコンができます。

<img src="docs/help-windows-ja.png" width="760" alt="イメージ図：Windows SmartScreen で「詳細情報」、次に「実行」を押す">

**Mac**

1. 上の「Mac 版をダウンロード」を押します。
2. ダウンロードした `easy-video-downloader-mac.dmg` をダブルクリックし、「Easy Video Downloader」を「アプリケーション」フォルダにドラッグします。次に「アプリケーション」でダブルクリックして開きます。
3. 初回は macOS にブロックされます。「完了」を押し、「システム設定 → プライバシーとセキュリティ」で「このまま開く」を押してパスワードを入力します（下の図）。この操作は 1 回だけです。

<img src="docs/help-mac-ja.png" width="760" alt="イメージ図：macOS で「完了」を押し、「プライバシーとセキュリティ」で「このまま開く」を押す">

<sub>上の 2 枚はイメージ図で、実際のスクリーンショットではありません。実際の画面はシステムのバージョンによって少し異なります。これらの警告は、本プログラムに有料の開発者署名がないために表示されるもので、プログラムに問題があるわけではありません。</sub>

起動すると、ブラウザーにダウンロード画面（http://localhost:8000）が表示され、小さなウィンドウも開きます。終了するには、小さなウィンドウの「終了」を押すか、ウィンドウを閉じます。

> [!TIP]
> 役に立ったら、このページ右上の ⭐ **Star** を押して応援してください。より多くの人に見つけてもらえます。Star を押さなくても、普通にダウンロードして使えます。

その他のダウンロード：[ソースコード ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)（Linux や Python で実行する場合は、下の「[上級者向け：ソースコードから実行](#advanced)」を参照）· [すべてのバージョン（Releases）](https://github.com/UncleMY/easy-video-downloader/releases)

![動画ダウンローダーのメイン画面](docs/screenshot-main-ja.png)

## ⚠️ オプション機能：X でセンシティブな内容に指定された投稿のダウンロード

> [!CAUTION]
> **自分の X ログイン情報を使ってセンシティブな内容をダウンロードすると、その X アカウントが制限または凍結される可能性があります。** このリスクを避けたい場合は、「それでもダウンロード」を押さないでください。
>
> 通常の公開された X の動画はログイン不要です。投稿が X によりセンシティブな内容に指定されている場合、ページに警告が表示され、「それでもダウンロード（ブラウザの X ログインを使用）」ボタンが表示されます。
>
> このボタンを押すと、プログラムはお使いのパソコン上で、選択したブラウザが X へのログインに使っている **Cookie** を一時的に読み取ります（Cookie とは、ログイン済みであることをサイトが識別できるよう、ブラウザがパソコン内に保存する小さなログイン情報です）。この情報を別のファイルに保存したり、どこかへアップロードしたりすることはありません。
>
> macOS で Safari や Chrome のログイン情報を読み取るには、「システム設定 → プライバシーとセキュリティ → フルディスクアクセス」で許可が必要です。インストール版では「Easy Video Downloader」、ソースコードから実行する場合は「ターミナル」を許可してください。Chrome、Edge、Brave などでは、キーチェーンへのアクセスを求められることがあるので「許可」を押します。終わったら、フルディスクアクセスをオフに戻してもかまいません。

## 機能

- [Douyin](https://www.douyin.com/)、[TikTok](https://www.tiktok.com/)、[YouTube](https://www.youtube.com/)、[Bilibili](https://www.bilibili.com/)、[Facebook](https://www.facebook.com/)、[X](https://x.com/)（旧 Twitter）の公開動画に対応。
- Douyin の動画はウォーターマークなしのオリジナル版で保存されます。
- Douyin の画像投稿も保存できます（フォルダとして保存され、画像は1枚ずつ別ファイルになります）。
- 最高画質、または「QuickTime 対応 H.264」（Mac の QuickTime で再生しやすい形式で、既定の設定）を選べます。最大解像度は「⚙ 設定」で制限できます（4K から 480p まで）。
- 音声のみを MP3 で保存できます。
- 複数のリンクを1行に1件ずつ、まとめて貼り付けられます。
- 画面は7言語に対応し、選んだ言語を記憶します。
- 動画タイトルの簡体字は自動的に繁体字に変換され、ファイル名として使われます。

視聴にログインが必要なコンテンツ（非公開の動画や友達限定の投稿など）はダウンロードできません。

## 1.1 の新機能と設定

以下の機能はバージョン 1.1.0 から使えます。メイン画面はこれまでどおりシンプルで、リンクを貼り付けて形式を選び、「ダウンロード開始」を押すだけです。あまり使わない設定は、形式メニューの隣にある「⚙ 設定」にまとめてあり、一度設定すると記憶されます。

- **停止・一時停止・再開：** ダウンロード中はいつでも一時停止でき、あとで止めた位置から再開できます。停止すると、未完了の一時ファイルは削除されます。
- **1件ずつ削除：** 各項目の「⋯」メニューから「履歴からのみ削除」または「ファイルを削除…」を選べます（確認が表示され、ファイルはゴミ箱／ごみ箱に移動するので元に戻せます）。
- **再試行：** 失敗した項目や停止した項目には「再試行」ボタンがあり、リンクを貼り直す必要はありません。
- **Bilibili：** 単体の動画と、複数パートの動画に対応しています。
- **動画の選択：** Bilibili の複数パート動画や YouTube の再生リストでは一覧が表示され、ダウンロードする動画にチェックを付けられます（すべて選択・すべて解除も可能）。各動画のおおよそのサイズと、選んだ動画の合計サイズ・空き容量も表示されます。
- **進捗：** 進捗率、速度、残り時間、ファイルサイズを表示します。空き容量が足りない可能性があるときは、ダウンロード前に警告します。
- **重複の確認：** すでにダウンロードした動画は、スキップするかもう一度ダウンロードするかを確認します。
- **字幕（任意）：** YouTube や Bilibili に字幕があれば、`.srt` ファイルとして一緒に保存できます。
- **「⚙ 設定」：** 最大解像度（制限なし、4K、1440p、1080p、720p、480p）、保存先、字幕、Bilibili ログイン。
- **ダウンロードエンジンの自動更新：** 起動後、バックグラウンドで yt-dlp（ダウンロードを行う部品）を自動更新します。失敗してもダウンロードには影響しません。

![設定画面](docs/screenshot-settings-ja.png)

### Bilibili とログイン

ログインしない場合、Bilibili では通常、最大でも 480p〜720p です。1080p 以上でダウンロードするには、「⚙ 設定」で「ブラウザの Bilibili ログインを使う」をオンにします。

> [!CAUTION]
> **Bilibili ログインをオンにすると、Bilibili アカウントが制限される可能性があります。** そのリスクを負いたくない場合は、オフのままにしてください。
>
> オンにすると、Bilibili の動画をダウンロードするたびに、お使いのパソコン上で、選んだブラウザから Bilibili の **Cookie**（ブラウザがパソコンに保存しているログイン情報）を一時的に読み取ります。この情報は保存せず、どこにもアップロードせず、プロジェクトのファイルにも書き込みません。macOS やブラウザの許可の画面は、上の X の場合と同じです。

各バージョンの変更内容は [CHANGELOG.md](CHANGELOG.md) をご覧ください。設定とダウンロード履歴は、ユーザーフォルダ内の `.easy-video-downloader` フォルダに保存されるため、プログラムを更新しても失われません。

## 使い方

1. Douyin、TikTok、YouTube、Bilibili、Facebook または X で動画を開き、「共有」をタップして「リンクをコピー」を選びます。
2. 動画ダウンローダーの入力欄にリンクを貼り付けます。1行に1件ずつ、複数をまとめて貼り付けられます。
3. 形式（QuickTime 対応 H.264、最高画質、音声のみ MP3）を選び、「ダウンロード開始」を押します。解像度を制限したいときは、先に「⚙ 設定」を開きます。
4. 完了したら「再生」、または「Finder で表示」（macOS）／「フォルダで表示」（Windows・Linux）を押します。
5. 画面の言語を変えるには、ページ右上の言語メニューを使います。
6. 終了するとき：インストール版では小さなウィンドウの「終了」を押すか、ウィンドウを閉じます。ソースコードから実行している場合は、ターミナルまたはコマンドウィンドウを閉じるか、Control + C を押します。次回は、もう一度プログラムを開くだけです。

ファイルは「ダウンロード」フォルダ内の `影片下載` フォルダ（例：`Downloads/影片下載`）に保存されます。このフォルダ名は、画面の言語に関係なく変わりません。

![ダウンロード完了の画面](docs/screenshot-done-ja.png)

## よくある質問

**Windows や macOS でセキュリティの警告が出るのはなぜですか？**  
本プログラムには有料の開発者署名がないため、システムが発行元を確認できず、初回に警告が表示されます。上の「3 ステップで使えます」のとおりに操作してください。1 回だけで済みます。ソースコードはすべて公開されており、インストーラーは GitHub Actions で自動的に作成されています。

**新しいバージョンに更新するには？**  
このページ上部のダウンロードボタンをもう一度押し、同じようにインストールしてください（Mac では先にプログラムを終了し、新しい版を「アプリケーション」にドラッグして「置き換える」を選びます）。設定と履歴は残ります。ダウンロードを担う yt-dlp は、プログラムの起動後に自動で更新されます。

**アンインストールするには？**  
Windows：「設定 → アプリ」で「Easy Video Downloader」を探してアンインストールします。Mac：プログラムを終了し、「アプリケーション」の「Easy Video Downloader」をゴミ箱にドラッグします。設定と履歴も消す場合は、ユーザーフォルダ内の `.easy-video-downloader` フォルダを削除してください。ダウンロードした動画は削除されません。

**Douyin の動画にウォーターマークは入りますか？**  
入りません。Douyin のウォーターマークなしのオリジナル版をダウンロードします。

**Facebook や X の動画もダウンロードできますか？**  
公開されている動画はダウンロードできます。視聴にログインが必要な動画（非公開や友達限定）はダウンロードできません。X でセンシティブな内容に指定された投稿については、上の「オプション機能」をご覧ください。

**ダウンロードできない動画があるのはなぜですか？**  
非公開の動画、削除された動画、ログインや年齢確認が必要な動画はダウンロードできません。ネットワークが不安定な場合や、サイト側で一時的に制限されている場合は、しばらくしてから再度お試しください。

**自分のアカウント情報は使われますか？**  
通常は使われません。このツールはお使いのパソコン上だけで動作し、公開動画をゲストとして読み込みます。X の投稿がセンシティブな内容に指定されていて「それでもダウンロード」を押した場合に限り、上で説明したとおり、選んだブラウザから X のログイン情報を一時的に読み取ります。

**起動ファイルをダブルクリックすると Python が見つからないと表示されます。**  
これは「上級者向け：ソースコードから実行」の場合だけです。通常は、Python が不要な上のワンクリックインストーラーを使ってください。ソースコードから実行する場合は Python 3.10 以降をインストールし、Windows ではインストール時に **Add python.exe to PATH** にチェックを入れてください。

**ダウンロードしたファイルは何に使えますか？**  
個人での視聴と学習のみです。転載、再アップロード、商用利用の前に、元の投稿者の許可を得て、各サービスの規約に従ってください。

## 動作環境とテスト状況

- **インストール版：** Windows 10 または 11（64 ビット）、macOS 11 以降（Apple シリコンまたは Intel。対応する版をダウンロードしてください）。Python を別にインストールする必要はありません。
- **ソースコード版：** Python 3.10 以降（Windows、macOS、Linux）。
- リリースのたびに GitHub Actions で自動テストしています：
  - **Windows インストーラー：** windows-latest でサイレントインストールし、スタートメニューのショートカットを確認し、プログラム（小さなウィンドウを含む）を開いて、Douyin、Bilibili、TikTok の動画を実際にダウンロードし、yt-dlp の自動更新を確認したうえで、アンインストールします。
  - **macOS インストーラー：** macos-latest（Apple シリコン）と macos-15-intel（Intel）で DMG をマウントし、「アプリケーション」にコピーしてプログラム（小さなウィンドウを含む）を開き、動画を実際にダウンロードし、yt-dlp の自動更新を確認します。
  - **ソースコード版：** Windows、macOS、Linux で自動テストに合格しています（`start.bat` での起動と、Python がない場合のメッセージを含む）。Apple シリコン搭載の Mac でも実際に使用しています。
- 自動テストでは、設定、停止、ファイル削除も確認し、Bilibili の動画もダウンロードします。GitHub のテスト用マシンでは Bilibili が通常の yt-dlp 接続を拒否するため、確認できたのは代替ルート（Bilibili の公開 Web インターフェース）のみです。通常の yt-dlp ルートと Bilibili ログイン（1080p 以上）は、自動テストでは未確認です。
- 初回起動時のシステムのセキュリティ警告（macOS の「このまま開く」、Windows SmartScreen）は自動テストでは再現できません。上の手順とイメージ図は、システムの通常の動作に基づいて書いています。

<a id="advanced"></a>

## 上級者向け：ソースコードから実行（Python が必要）

通常は、上のワンクリックインストーラーを使ってください。以下は Linux の方や、プログラムを自分で変更したい方向けの方法です。

### Windows

1. [Python](https://www.python.org/downloads/windows/) 3.10 以降をインストールします。インストール時に必ず **Add python.exe to PATH** にチェックを入れてください。（インストール済みの場合は不要です）
2. [ZIP をダウンロード](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)して展開します。
3. `start.bat` をダブルクリックします。ブラウザで http://localhost:8000 が開きます。

### macOS

1. [Python 公式サイト](https://www.python.org/downloads/macos/)から Python 3.10 以降をインストールします。（macOS に付属の Python は多くの場合 3.9 で、バージョンが古すぎます。）
2. [ZIP をダウンロード](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)して展開します。
3. `啟動影片下載器.command` をダブルクリックします。ブラウザで http://localhost:8000 が開きます。初回にブロックされた場合は、下の「[macOS で初めて開くとき](#macos-で初めて開くとき)」をご覧ください。

### Linux

1. Python と仮想環境のパッケージをインストールします。例（Debian / Ubuntu）：`sudo apt install python3 python3-venv python3-pip`
2. [ZIP をダウンロード](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)して展開します。
3. そのフォルダで `./start.sh` を実行します。ブラウザで http://localhost:8000 が開きます。

初回起動時には残りのコンポーネントが自動でインストールされるため、数分かかることがあります。使用中はターミナルまたはコマンドウィンドウを開いたままにしてください。Python 3.10 以降がインストールされていない場合、起動ファイルは案内と Python のダウンロードリンクを表示して終了し、ほかには何も変更しません。

### 詳しい説明

#### macOS で初めて開くとき

「開発元を検証できないため開けません」と表示された場合：

1. Control キーを押しながら `啟動影片下載器.command` をクリックし、「開く」を選んで、確認画面でもう一度「開く」を押します。
2. 「開く」が表示されない場合（macOS 15 以降）は、「システム設定 → プライバシーとセキュリティ」を開き、下の方に表示されるこのファイルについてのメッセージで「このまま開く」（Open Anyway）を押してから、もう一度ファイルをダブルクリックします。

これは macOS の安全機能で、通常は初回だけ必要です。

#### Windows

セキュリティの警告が表示された場合は、「実行」または「実行する」を選んでください。黒いコマンドウィンドウは閉じずに開いたままにしてください。

#### Linux

ファイルマネージャーで `start.sh` をダブルクリックし、「端末で実行」を選ぶこともできます。権限がないと表示された場合は、先に `chmod +x start.sh` を実行してください。

## 免責事項とライセンス

このツールは個人の学習目的に限って使用してください。元の投稿者の著作権を尊重し、各動画サービスの利用規約を守ってください。本プロジェクトは Douyin、TikTok、YouTube、Bilibili、Facebook、X のいずれとも提携・公式の関係はありません。本ソフトウェアは「現状のまま」提供され、いかなる保証もありません。使用によって生じた損害、アカウントの制限、法的責任はすべて利用者の責任となります。

全文は [DISCLAIMER.md](DISCLAIMER.md)（中国語・英語）をご覧ください。本プロジェクトは [MIT License](LICENSE) で公開されています。

インストーラーに含まれるサードパーティ製コンポーネント（GPL-3.0 でライセンスされている FFmpeg を含む）とそのライセンスについては、[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) をご覧ください。
