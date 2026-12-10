; Easy Video Downloader — Windows 安裝程式 / Windows installer (Inno Setup)
; 編譯 / Build:  ISCC.exe /DAppVersion=1.2.2 packaging\windows\evd.iss
; 需要先執行 packaging\build.py，產生 dist\EasyVideoDownloader\
; Run packaging\build.py first so that dist\EasyVideoDownloader\ exists.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif
#define Root "..\.."

[Setup]
AppId={{E557B1A1-41F6-415F-B879-E22ED6E0B126}
AppName=Easy Video Downloader
AppVersion={#AppVersion}
AppVerName=Easy Video Downloader {#AppVersion}
AppPublisher=UncleMY
AppPublisherURL=https://github.com/UncleMY/easy-video-downloader
AppSupportURL=https://github.com/UncleMY/easy-video-downloader/issues
; 只安裝給目前用戶，不需要管理員權限 / per-user install, no admin rights needed
PrivilegesRequired=lowest
DefaultDirName={autopf}\Easy Video Downloader
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableReadyPage=yes
DisableWelcomePage=yes
ShowLanguageDialog=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir={#Root}\dist
OutputBaseFilename=easy-video-downloader-windows-setup
SetupIconFile={#Root}\packaging\icon.ico
UninstallDisplayIcon={app}\EasyVideoDownloader.exe
UninstallDisplayName=Easy Video Downloader
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=force
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
#if FileExists(SourcePath + "ChineseTraditional.isl")
Name: "chinesetraditional"; MessagesFile: "ChineseTraditional.isl"
#endif
#if FileExists(SourcePath + "ChineseSimplified.isl")
Name: "chinesesimplified"; MessagesFile: "ChineseSimplified.isl"
#endif
Name: "japanese"; MessagesFile: "compiler:Languages\Japanese.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "portuguese"; MessagesFile: "compiler:Languages\Portuguese.isl"
#if FileExists(SourcePath + "Hindi.islu")
Name: "hindi"; MessagesFile: "Hindi.islu"
#endif

[CustomMessages]
english.ShortName=Easy Video Downloader
#if FileExists(SourcePath + "ChineseTraditional.isl")
chinesetraditional.ShortName=影片下載器
#endif
#if FileExists(SourcePath + "ChineseSimplified.isl")
chinesesimplified.ShortName=视频下载器
#endif
japanese.ShortName=動画ダウンローダー
german.ShortName=Video-Downloader
brazilianportuguese.ShortName=Baixador de Vídeos
portuguese.ShortName=Baixador de Vídeos
#if FileExists(SourcePath + "Hindi.islu")
hindi.ShortName=वीडियो डाउनलोडर
#endif

[InstallDelete]
; 更新時先刪除舊版程式檔（不影響用戶設定及已下載的影片）/ remove old program files on update (user data is kept)
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "{#Root}\dist\EasyVideoDownloader\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Root}\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion
Source: "{#Root}\THIRD-PARTY-NOTICES.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{cm:ShortName}"; Filename: "{app}\EasyVideoDownloader.exe"
Name: "{autodesktop}\{cm:ShortName}"; Filename: "{app}\EasyVideoDownloader.exe"

[Run]
Filename: "{app}\EasyVideoDownloader.exe"; Description: "{cm:LaunchProgram,{cm:ShortName}}"; Flags: nowait postinstall skipifsilent
