[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · **日本語** · [Deutsch](README.de.md) · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# 動画ダウンローダー Easy Video Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)

パソコンで動画のリンクを貼り付けるだけで、Douyin（抖音）、TikTok、YouTube、Facebook、X の公開動画や音声をダウンロードできます。プログラムはお使いのパソコン上だけで動作し、通常はどのアカウントにもログインする必要はありません。

画面は 繁體中文、简体中文、English、日本語、Deutsch、Português、हिन्दी に対応しています。初期設定は繁体字中国語で、ページ右上のメニューから切り替えられます。

### [⬇️ 動画ダウンローダーをダウンロード（ZIP）](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)

すべてのバージョンは [Releases ページ](https://github.com/UncleMY/easy-video-downloader/releases/latest) で確認できます。

![動画ダウンローダーのメイン画面](docs/screenshot-main-ja.png)

## クイックスタート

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

## ⚠️ オプション機能：X でセンシティブな内容に指定された投稿のダウンロード

> [!CAUTION]
> **自分の X ログイン情報を使ってセンシティブな内容をダウンロードすると、その X アカウントが制限または凍結される可能性があります。** このリスクを避けたい場合は、「それでもダウンロード」を押さないでください。
>
> 通常の公開された X の動画はログイン不要です。投稿が X によりセンシティブな内容に指定されている場合、ページに警告が表示され、「それでもダウンロード（ブラウザの X ログインを使用）」ボタンが表示されます。
>
> このボタンを押すと、プログラムはお使いのパソコン上で、選択したブラウザが X へのログインに使っている **Cookie** を一時的に読み取ります（Cookie とは、ログイン済みであることをサイトが識別できるよう、ブラウザがパソコン内に保存する小さなログイン情報です）。この情報を別のファイルに保存したり、どこかへアップロードしたりすることはありません。
>
> macOS で Safari や Chrome のログイン情報を読み取るには、「システム設定 → プライバシーとセキュリティ → フルディスクアクセス」で「ターミナル」を許可する必要があります（起動ファイルはターミナルで動作するため）。Chrome、Edge、Brave などでは「キーチェーン」へのアクセス許可を求められることがあるので、「許可」を押してください。作業が終わったら、ターミナルのフルディスクアクセスを再びオフにしてもかまいません。

## 機能

- [Douyin](https://www.douyin.com/)、[TikTok](https://www.tiktok.com/)、[YouTube](https://www.youtube.com/)、[Facebook](https://www.facebook.com/)、[X](https://x.com/)（旧 Twitter）の公開動画に対応。
- Douyin の動画はウォーターマークなしのオリジナル版で保存されます。
- Douyin の画像投稿も保存できます（フォルダとして保存され、画像は1枚ずつ別ファイルになります）。
- 最高画質、ファイルが小さい 720p、または「QuickTime 対応 H.264」（Mac の QuickTime で再生しやすい形式、最大 1080p）を選べます。
- 音声のみを MP3 で保存できます。
- 複数のリンクを1行に1件ずつ、まとめて貼り付けられます。
- 画面は7言語に対応し、選んだ言語を記憶します。
- 動画タイトルの簡体字は自動的に繁体字に変換され、ファイル名として使われます。

視聴にログインが必要なコンテンツ（非公開の動画や友達限定の投稿など）はダウンロードできません。

## 動作環境とテスト状況

- Python 3.10 以降。
- 更新のたびに GitHub Actions で自動テストを行っています。アプリを起動して実際に Douyin の動画を1本ダウンロードし、さらに Python がないパソコンで起動ファイルが正しい案内を表示するかを確認します。
  - **Windows：** 自動テストに合格（windows-latest。`start.bat` からの起動と動画のダウンロードを含む）。
  - **macOS：** 自動テストに合格（macos-latest）。Apple シリコン搭載の Mac での実使用も確認済み。
  - **Linux：** 自動テストに合格（ubuntu-latest）。

## 詳しい説明

### macOS で初めて開くとき

「開発元を検証できないため開けません」と表示された場合：

1. Control キーを押しながら `啟動影片下載器.command` をクリックし、「開く」を選んで、確認画面でもう一度「開く」を押します。
2. 「開く」が表示されない場合（macOS 15 以降）は、「システム設定 → プライバシーとセキュリティ」を開き、下の方に表示されるこのファイルについてのメッセージで「このまま開く」（Open Anyway）を押してから、もう一度ファイルをダブルクリックします。

これは macOS の安全機能で、通常は初回だけ必要です。

### Windows

セキュリティの警告が表示された場合は、「実行」または「実行する」を選んでください。黒いコマンドウィンドウは閉じずに開いたままにしてください。

### Linux

ファイルマネージャーで `start.sh` をダブルクリックし、「端末で実行」を選ぶこともできます。権限がないと表示された場合は、先に `chmod +x start.sh` を実行してください。

## 使い方

1. Douyin、TikTok、YouTube、Facebook または X で動画を開き、「共有」をタップして「リンクをコピー」を選びます。
2. 動画ダウンローダーの入力欄にリンクを貼り付けます。1行に1件ずつ、複数をまとめて貼り付けられます。
3. 形式（最高画質、QuickTime 対応 H.264、720p、音声のみ MP3）を選び、「ダウンロード開始」を押します。
4. 完了したら「再生」、または「Finder で表示」（macOS）／「フォルダで表示」（Windows・Linux）を押します。
5. 画面の言語を変えるには、ページ右上の言語メニューを使います。
6. 終了するときは、ターミナルまたはコマンドウィンドウを閉じるか、ウィンドウ内で Control + C を押します。次回は起動ファイルをダブルクリックするだけです。

ファイルは「ダウンロード」フォルダ内の `影片下載` フォルダ（例：`Downloads/影片下載`）に保存されます。このフォルダ名は、画面の言語に関係なく変わりません。

![ダウンロード完了の画面](docs/screenshot-done-ja.png)

## よくある質問

**Douyin の動画にウォーターマークは入りますか？**  
入りません。Douyin のウォーターマークなしのオリジナル版をダウンロードします。

**Facebook や X の動画もダウンロードできますか？**  
公開されている動画はダウンロードできます。視聴にログインが必要な動画（非公開や友達限定）はダウンロードできません。X でセンシティブな内容に指定された投稿については、上の「オプション機能」をご覧ください。

**ダウンロードできない動画があるのはなぜですか？**  
非公開の動画、削除された動画、ログインや年齢確認が必要な動画はダウンロードできません。ネットワークが不安定な場合や、サイト側で一時的に制限されている場合は、しばらくしてから再度お試しください。

**自分のアカウント情報は使われますか？**  
通常は使われません。このツールはお使いのパソコン上だけで動作し、公開動画をゲストとして読み込みます。X の投稿がセンシティブな内容に指定されていて「それでもダウンロード」を押した場合に限り、上で説明したとおり、選んだブラウザから X のログイン情報を一時的に読み取ります。

**起動ファイルに「Python が見つからない」と表示されます。**  
「クイックスタート」の手順 1 に従って Python 3.10 以降をインストールし、もう一度起動ファイルをダブルクリックしてください。Windows では、インストール時に **Add python.exe to PATH** にチェックを入れてください。

**ダウンロードしたファイルは何に使えますか？**  
個人での視聴と学習のみです。転載、再アップロード、商用利用の前に、元の投稿者の許可を得て、各サービスの規約に従ってください。

## 免責事項とライセンス

このツールは個人の学習目的に限って使用してください。元の投稿者の著作権を尊重し、各動画サービスの利用規約を守ってください。本プロジェクトは Douyin、TikTok、YouTube、Facebook、X のいずれとも提携・公式の関係はありません。本ソフトウェアは「現状のまま」提供され、いかなる保証もありません。使用によって生じた損害、アカウントの制限、法的責任はすべて利用者の責任となります。

全文は [DISCLAIMER.md](DISCLAIMER.md)（中国語・英語）をご覧ください。本プロジェクトは [MIT License](LICENSE) で公開されています。
