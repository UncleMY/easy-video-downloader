[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [日本語](README.ja.md) · **Deutsch** · [Português](README.pt.md) · [हिन्दी](README.hi.md)

# Video-Downloader (Easy Video Downloader)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)

Fügen Sie auf Ihrem Computer einen Videolink ein, um öffentliche Videos oder nur den Ton von Douyin, TikTok, YouTube, Bilibili, Facebook und X herunterzuladen. Das Programm läuft nur auf Ihrem Computer. Für normale öffentliche Videos müssen Sie sich nirgends anmelden.

Die Oberfläche gibt es auf 繁體中文, 简体中文, English, 日本語, Deutsch, Português und हिन्दी. Standardmäßig startet sie auf traditionellem Chinesisch; die Sprache lässt sich oben rechts auf der Seite umstellen.

### [⬇️ Video-Downloader herunterladen (ZIP)](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)

Alle Versionen finden Sie auf der [Releases-Seite](https://github.com/UncleMY/easy-video-downloader/releases/latest).

![Hauptfenster des Video-Downloaders](docs/screenshot-main-de.png)

## Schnellstart

### Windows

1. Installieren Sie [Python](https://www.python.org/downloads/windows/) 3.10 oder neuer. Aktivieren Sie bei der Installation unbedingt **Add python.exe to PATH**. (Entfällt, wenn Python bereits installiert ist.)
2. [Laden Sie die ZIP-Datei herunter](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) und entpacken Sie sie.
3. Doppelklicken Sie auf `start.bat`. Ihr Browser öffnet http://localhost:8000 .

### macOS

1. Installieren Sie Python 3.10 oder neuer von der [offiziellen Python-Website](https://www.python.org/downloads/macos/). (Das mit macOS gelieferte Python ist meist Version 3.9 und damit zu alt.)
2. [Laden Sie die ZIP-Datei herunter](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) und entpacken Sie sie.
3. Doppelklicken Sie auf `啟動影片下載器.command`. Ihr Browser öffnet http://localhost:8000 . Falls macOS das Öffnen beim ersten Mal blockiert, lesen Sie [Erstes Öffnen unter macOS](#erstes-öffnen-unter-macos).

### Linux

1. Installieren Sie Python und das Paket für virtuelle Umgebungen, zum Beispiel unter Debian / Ubuntu: `sudo apt install python3 python3-venv python3-pip`
2. [Laden Sie die ZIP-Datei herunter](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) und entpacken Sie sie.
3. Führen Sie in diesem Ordner `./start.sh` aus. Ihr Browser öffnet http://localhost:8000 .

Beim ersten Start werden die übrigen Komponenten automatisch installiert; das kann einige Minuten dauern. Lassen Sie das Terminal- bzw. Befehlsfenster während der Nutzung geöffnet. Ist Python 3.10 oder neuer nicht installiert, zeigt die Startdatei einen Hinweis mit dem Python-Downloadlink an und beendet sich, ohne etwas zu verändern.

## ⚠️ Optionale Funktion: Von X als sensibel markierte Beiträge

> [!CAUTION]
> **Wenn Sie sensible Inhalte mit Ihrer eigenen X-Anmeldung herunterladen, kann Ihr X-Konto eingeschränkt oder gesperrt werden.** Wenn Sie dieses Risiko nicht eingehen möchten, klicken Sie nicht auf „Trotzdem herunterladen“.
>
> Normale öffentliche Videos auf X benötigen keine Anmeldung. Hat X einen Beitrag als sensibel markiert, zeigt die Seite eine Warnung und die Schaltfläche **Trotzdem herunterladen (X-Anmeldung im Browser verwenden)**.
>
> Wenn Sie darauf klicken, liest das Programm – nur auf Ihrem Computer – kurzzeitig das **Cookie**, mit dem Ihr gewählter Browser bei X angemeldet ist. Ein Cookie ist ein kleines Stück Anmeldedaten, das der Browser auf Ihrem Computer speichert, damit eine Website erkennt, dass Sie angemeldet sind. Das Programm speichert diese Daten nicht in einer anderen Datei und lädt sie nirgendwohin hoch.
>
> Unter macOS braucht das Terminal **Festplattenvollzugriff**, um die Anmeldedaten von Safari oder Chrome zu lesen (die Startdatei läuft im Terminal). Öffnen Sie **Systemeinstellungen → Datenschutz & Sicherheit → Festplattenvollzugriff** und aktivieren Sie „Terminal“. Chrome, Edge oder Brave fragen eventuell nach dem Zugriff auf den Schlüsselbund; klicken Sie auf **Erlauben**. Danach können Sie den Festplattenvollzugriff für das Terminal wieder ausschalten.

## Funktionen

- Öffentliche Videos von [Douyin](https://www.douyin.com/), [TikTok](https://www.tiktok.com/), [YouTube](https://www.youtube.com/), [Bilibili](https://www.bilibili.com/), [Facebook](https://www.facebook.com/) und [X](https://x.com/) (früher Twitter).
- Douyin-Videos werden in der Originalversion ohne Wasserzeichen gespeichert.
- Auch Douyin-Bilderbeiträge lassen sich speichern (als Ordner, jedes Bild als eigene Datei).
- Wählbar: beste Qualität oder **H.264 für QuickTime** (lässt sich auf dem Mac leichter in QuickTime abspielen; die Voreinstellung). Die maximale Auflösung lässt sich unter „⚙ Einstellungen“ begrenzen (von 4K bis 480p).
- Nur den Ton als MP3 herunterladen.
- Mehrere Links auf einmal einfügen, einer pro Zeile.
- Die Oberfläche gibt es in 7 Sprachen; Ihre Auswahl wird gespeichert.
- Vereinfachte chinesische Schriftzeichen in Videotiteln werden in traditionelle umgewandelt; der Titel dient als Dateiname.

Inhalte, für die eine Anmeldung nötig ist (zum Beispiel private Videos oder Beiträge nur für Freunde), können nicht heruntergeladen werden.

## Neu in Version 1.1 und die Einstellungen

Diese Funktionen gibt es ab Version 1.1.0. Die Hauptansicht bleibt einfach: Link einfügen, Format wählen, auf **Download starten** klicken. Selten benötigte Optionen sind unter **⚙ Einstellungen** neben dem Formatmenü zusammengefasst und werden gespeichert.

- **Stoppen, pausieren und fortsetzen:** Jeder Download lässt sich pausieren und später an der gleichen Stelle fortsetzen; beim Stoppen werden die unvollständigen temporären Dateien gelöscht.
- **Einträge einzeln löschen:** Im Menü „⋯“ eines fertigen Eintrags gibt es „Nur aus der Liste entfernen“ und „Datei löschen…“ (mit Rückfrage; die Datei landet im Papierkorb und lässt sich wiederherstellen).
- **Erneut versuchen:** Fehlgeschlagene oder gestoppte Einträge haben die Schaltfläche **Erneut versuchen**; der Link muss nicht neu eingefügt werden.
- **Bilibili:** einzelne Videos und Videos mit mehreren Teilen.
- **Folgenauswahl:** Bei Bilibili-Videos mit mehreren Teilen und YouTube-Playlists öffnet sich eine Liste, in der Sie Folgen ankreuzen oder alle bzw. keine auswählen.
- **Fortschritt:** Prozent, Geschwindigkeit, Restzeit und Dateigröße; wenn der freie Speicherplatz knapp werden könnte, werden Sie vor dem Download gewarnt.
- **Hinweis auf Duplikate:** Haben Sie ein Video schon heruntergeladen, werden Sie gefragt, ob Sie es überspringen oder erneut laden möchten.
- **Untertitel (optional):** Bieten YouTube oder Bilibili Untertitel an, werden sie als `.srt`-Dateien mitgespeichert.
- **⚙ Einstellungen:** maximale Auflösung (keine Grenze, 4K, 1440p, 1080p, 720p, 480p), Speicherort, Untertitel, Bilibili-Anmeldung.
- **Automatische Updates der Download-Komponente:** Nach dem Start aktualisiert sich yt-dlp (die Komponente, die die Downloads erledigt) im Hintergrund selbst. Schlägt das fehl, funktionieren Downloads trotzdem.

![Fenster Einstellungen](docs/screenshot-settings-de.png)

### Bilibili und Anmeldung

Ohne Anmeldung bietet Bilibili meist höchstens 480p bis 720p. Für 1080p und mehr schalten Sie unter **⚙ Einstellungen** „Bilibili-Anmeldung aus dem Browser verwenden“ ein.

> [!CAUTION]
> **Wenn Sie die Bilibili-Anmeldung einschalten, könnte Ihr Bilibili-Konto eingeschränkt werden.** Möchten Sie dieses Risiko nicht eingehen, lassen Sie die Option ausgeschaltet.
>
> Ist sie eingeschaltet, liest das Programm bei jedem Bilibili-Download ausschließlich auf Ihrem Computer die **Cookies** (Anmeldedaten, die Ihr Browser auf Ihrem Computer ablegt) für Bilibili aus dem gewählten Browser. Das Programm speichert sie nicht, lädt sie nirgendwohin hoch und schreibt sie nie in die Projektdateien. Die Berechtigungsabfragen von macOS und der Browser sind dieselben wie oben bei X.

Was sich in welcher Version geändert hat, steht in [CHANGELOG.md](CHANGELOG.md). Einstellungen und Download-Verlauf liegen im Ordner `.easy-video-downloader` in Ihrem Benutzerordner und gehen beim Aktualisieren nicht verloren.

## Voraussetzungen und Teststatus

- Python 3.10 oder neuer.
- Jede Änderung wird automatisch mit GitHub Actions getestet: Das Programm wird gestartet und lädt tatsächlich ein Douyin-Video herunter. Außerdem wird geprüft, ob die Startdatei auf einem Computer ohne Python den richtigen Hinweis anzeigt.
  - **Windows:** automatischer Test bestanden (windows-latest, einschließlich Start über `start.bat` und Herunterladen eines Videos).
  - **macOS:** automatischer Test bestanden (macos-latest) und im Einsatz auf einem Mac mit Apple-Chip.
  - **Linux:** automatischer Test bestanden (ubuntu-latest).
- Die automatischen Tests prüfen auch die Einstellungen sowie das Stoppen und Löschen von Dateien und laden ein Bilibili-Video herunter. Auf den Testrechnern von GitHub lehnt Bilibili normale yt-dlp-Verbindungen ab; geprüft wurde dort daher nur die Ausweichroute (die öffentliche Web-Schnittstelle von Bilibili). Die normale yt-dlp-Route und die Bilibili-Anmeldung (1080p und höher) wurden nicht automatisch getestet.

## Weitere Hinweise

### Erstes Öffnen unter macOS

Wenn macOS meldet, dass die Datei nicht geöffnet werden kann, weil der Entwickler nicht überprüft werden kann:

1. Klicken Sie bei gedrückter Ctrl-Taste auf `啟動影片下載器.command`, wählen Sie **Öffnen** und bestätigen Sie erneut mit **Öffnen**.
2. Gibt es keine Option **Öffnen** (macOS 15 oder neuer), öffnen Sie **Systemeinstellungen → Datenschutz & Sicherheit**, suchen Sie weiter unten den Hinweis zu der Datei, klicken Sie auf **Dennoch öffnen** und doppelklicken Sie die Datei erneut.

Dies ist eine Sicherheitsprüfung von macOS und ist normalerweise nur beim ersten Mal nötig.

### Windows

Erscheint eine Sicherheitswarnung, wählen Sie **Ausführen** bzw. **Trotzdem ausführen**. Lassen Sie das schwarze Befehlsfenster geöffnet.

### Linux

Sie können `start.sh` auch im Dateimanager doppelklicken und **Im Terminal ausführen** wählen. Fehlt die Berechtigung, führen Sie zuerst `chmod +x start.sh` aus.

## Bedienung

1. Öffnen Sie das Video in Douyin, TikTok, YouTube, Bilibili, Facebook oder X, tippen Sie auf **Teilen** und dann auf **Link kopieren**.
2. Fügen Sie den Link in das Feld des Video-Downloaders ein. Mehrere Links sind möglich, einer pro Zeile.
3. Wählen Sie ein Format (H.264 für QuickTime, beste Qualität oder nur Audio als MP3) und klicken Sie auf **Download starten**. Möchten Sie die Auflösung begrenzen, öffnen Sie zuerst **⚙ Einstellungen**.
4. Danach können Sie auf **Abspielen** klicken oder auf **Im Finder anzeigen** (macOS) / **Im Ordner anzeigen** (Windows und Linux).
5. Die Sprache der Oberfläche ändern Sie über das Sprachmenü oben rechts.
6. Zum Beenden schließen Sie das Terminal- bzw. Befehlsfenster oder drücken darin Ctrl+C. Beim nächsten Mal genügt wieder ein Doppelklick auf die Startdatei.

Die Dateien werden im Ordner `影片下載` in Ihrem Downloads-Ordner gespeichert (zum Beispiel `Downloads/影片下載`). Der Ordnername bleibt unabhängig von der gewählten Sprache gleich.

![Ein abgeschlossener Download in der Liste](docs/screenshot-done-de.png)

## Häufige Fragen

**Haben Douyin-Videos ein Wasserzeichen?**  
Nein. Das Tool lädt die Originalversion von Douyin ohne Wasserzeichen herunter.

**Kann ich Videos von Facebook oder X herunterladen?**  
Ja, sofern sie öffentlich sind. Videos, für die eine Anmeldung nötig ist (privat oder nur für Freunde), können nicht heruntergeladen werden. Zu Beiträgen, die X als sensibel markiert hat, siehe „Optionale Funktion“ oben.

**Warum schlagen manche Downloads fehl?**  
Private, gelöschte sowie Videos mit Anmelde- oder Altersprüfung können nicht heruntergeladen werden. Ist das Netzwerk instabil oder schränkt die Plattform Anfragen vorübergehend ein, versuchen Sie es später erneut.

**Werden meine Kontodaten verwendet?**  
In der Regel nicht. Das Tool läuft nur auf Ihrem Computer und ruft öffentliche Videos als Gast ab. Die X-Anmeldedaten Ihres Browsers werden nur gelesen, wenn ein Beitrag als sensibel markiert ist und Sie auf **Trotzdem herunterladen** klicken, wie oben beschrieben.

**Die Startdatei meldet, dass Python nicht gefunden wurde. Was tun?**  
Installieren Sie Python 3.10 oder neuer wie in Schritt 1 des Schnellstarts beschrieben und doppelklicken Sie die Startdatei erneut. Unter Windows muss bei der Installation **Add python.exe to PATH** aktiviert sein.

**Wofür darf ich die Dateien verwenden?**  
Nur zum privaten Ansehen und Lernen. Holen Sie die Erlaubnis der Urheber ein und beachten Sie die Bedingungen der jeweiligen Plattform, bevor Sie Inhalte weiterverbreiten, erneut hochladen oder kommerziell nutzen.

## Haftungsausschluss und Lizenz

Dieses Tool ist nur für das private Lernen gedacht. Bitte respektieren Sie das Urheberrecht der Urheber und die Nutzungsbedingungen der Videoplattformen. Dieses Projekt steht in keiner Verbindung zu Douyin, TikTok, YouTube, Bilibili, Facebook oder X. Die Software wird „wie besehen“ und ohne jede Gewährleistung bereitgestellt; für Schäden, Kontosperren oder rechtliche Folgen aus der Nutzung sind allein Sie verantwortlich.

Den vollständigen Text finden Sie in [DISCLAIMER.md](DISCLAIMER.md) (Chinesisch und Englisch). Dieses Projekt steht unter der [MIT License](LICENSE).
