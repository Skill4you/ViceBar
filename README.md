# ViceBar

**Appunti, note, conversioni e timer a portata di scorciatoia / A handy clipboard, notes, converter and timer**

Versione / Release **1.0.0** · macOS Apple Silicon (ARM64) · Windows x64 · Italiano / English

> **Stato del repository / Repository status — Distribuzione binaria / Binary distribution**
>
> **IT:** Questo repository ospita documentazione e pacchetti compilati nelle [Releases](../../releases). I link automatici di GitHub «Source code (zip)» e «Source code (tar.gz)» sono snapshot dei file del repository, **non** gli archivi dei sorgenti dell'applicazione. I sorgenti originali non sono pubblicati qui; di conseguenza, non è possibile verificare o riprodurre la compilazione a partire da questo repository. Il software è distribuito in forma compilata; il codice sorgente resta riservato. Non è concessa una licenza open source. Gli hash SHA-256 consentono di confrontare i pacchetti con i valori pubblicati; non attestano sicurezza, firma o riproducibilità.
>
> **EN:** This repository hosts documentation and compiled packages in [Releases](../../releases). GitHub's automatic “Source code (zip)” and “Source code (tar.gz)” links are repository snapshots, **not** application source archives. Original source code is not published here; therefore builds cannot be audited or reproduced from this repository. The software is distributed in binary form; source code remains reserved. No open-source license is granted. SHA-256 hashes enable users to compare packages against the published values; they do not establish security, signing or reproducibility.

## Italiano

Un popover desktop accessibile dalla barra dei menu di macOS o dall'area di notifica di Windows. Riunisce gli strumenti quotidiani senza occupare il centro del desktop.

### Funzionalità

- Cronologia degli appunti testuali con fissaggio, copia e cancellazione delle voci.
- Note rapide salvate in locale, con copia del testo completo.
- Convertitore di lunghezze, pesi, temperature e valute con tassi fissi indicativi.
- Timer con durate predefinite o personalizzate (fino a 600 minuti), opacità regolabile, interfaccia italiana e inglese.

### Download e installazione

Apri la sezione **[Releases](../../releases)** e scegli il pacchetto della versione desiderata.

| Sistema | Pacchetto |
| --- | --- |
| macOS — Apple Silicon (M1 o successivo) | `ViceBar-macOS.zip` |
| Windows — 64 bit (x64) | `ViceBar-Windows.zip` |

**macOS:** scarica lo ZIP, estrailo, sposta `ViceBar.app` in Applicazioni e aprilo. Se macOS mostra un avviso di sicurezza, verifica la provenienza e la firma prima di procedere; non disabilitare le protezioni di sistema. La build ARM64 non è una build nativa per Mac Intel.

**Windows:** scarica lo ZIP ed estrai tutto in una cartella a tua scelta. Apri `win-unpacked/ViceBar.exe` dalla cartella estratta. Mantieni i file e le DLL insieme: non eseguire il singolo EXE dall'archivio. Se SmartScreen segnala il file, verifica provenienza e firma prima di procedere. Non è previsto un installer separato.

Per verificare l'integrità dei download confronta SHA-256 con [SHA256SUMS.txt](SHA256SUMS.txt). Su Windows: `Get-FileHash -Algorithm SHA256 <file.zip>`. Su macOS: `shasum -a 256 <file.zip>`.

### Come si usa

Avvia ViceBar. Apri il pannello dall'icona nella barra oppure con ⌘⇧V su Mac o Ctrl+Shift+V su Windows. Seleziona Appunti, Note, Converti o Timer. Usa Esci per terminare l'app.

### Note importanti

**Privacy:** quando è in esecuzione, ViceBar legge periodicamente gli appunti di testo e li salva in `clipboard.json` nella cartella dati dell'app; le note sono in `notes.json`. I file JSON non sono cifrati. Non lasciarlo attivo mentre copi password, chiavi o altri segreti; elimina le voci e chiudi l'app quando serve. I cambi valutari sono preimpostati: non rappresentano quotazioni aggiornate e non vanno usati per transazioni.

I pacchetti sono build Electron autonome. Le versioni minime dei sistemi operativi e la firma/notarizzazione non sono state validate in un test di installazione indipendente. Per aggiornare, chiudi l'app, scarica il pacchetto della nuova release ed estrailo in una nuova cartella; su Mac sostituisci l'app solo dopo aver verificato il nuovo pacchetto.

### Licenza e attribuzioni

© 2026 Francesco Pollasto. Software distribuito pubblicamente in forma compilata; il codice sorgente è riservato. Nessuna licenza open source è concessa. Restano valide le licenze dei componenti di terzi inclusi.

## English

A desktop popover accessible from the macOS menu bar or Windows notification area. Keep everyday tools within reach without taking over your desktop.

### Features

- Text clipboard history with pin, copy and delete controls.
- Quick notes stored locally, with copy-all action.
- Length, weight, temperature and currency converter with indicative fixed rates.
- Preset or custom timers (up to 600 minutes), adjustable opacity, Italian and English UI.

### Download and installation

Open **[Releases](../../releases)** and choose the matching ZIP for your operating system.

| Platform | Package |
| --- | --- |
| macOS — Apple Silicon (M1 or later) | `ViceBar-macOS.zip` |
| Windows — x64 | `ViceBar-Windows.zip` |

**macOS:** download and extract the ZIP, move `ViceBar.app` into Applications, then launch it. If macOS displays a security warning, verify the origin and signature first; do not disable system protections. This ARM64 build is not a native Intel Mac build.

**Windows:** extract the full ZIP into a folder, then launch `win-unpacked/ViceBar.exe` from the extracted location. Keep all accompanying files together. Do not launch the EXE directly inside the ZIP. Investigate any SmartScreen warning and verify provenance and signature before continuing. No separate installer is supplied.

Verify the download using [SHA256SUMS.txt](SHA256SUMS.txt): `Get-FileHash -Algorithm SHA256 <file.zip>` (PowerShell) or `shasum -a 256 <file.zip>` (macOS).

### Quick start

Launch ViceBar. Open the panel from the tray/menu-bar icon or with Cmd+Shift+V on Mac and Ctrl+Shift+V on Windows. Select Clipboard, Quick Notes, Converter or Timer. Choose Quit to stop the app.

### Important notes

**Privacy:** while running, ViceBar periodically reads text from your clipboard and saves its history in `clipboard.json` in the app data directory; notes are stored in `notes.json`. These JSON files are not encrypted. Do not leave ViceBar running while copying passwords, keys or other secrets; delete entries and quit when needed. Currency rates are fixed estimates, not live quotes or suitable for transactions.

These are standalone Electron packages. Minimum OS versions and code signing/notarization have not been independently installation-tested. To update, quit the application, download the new release and extract it to a new folder; on macOS, replace the app only after verifying the new package.

### License and credits

© 2026 Francesco Pollasto. Public binary distribution; source code is reserved. No open-source license is granted. Bundled third-party components retain their own licenses.

## Release integrity / Integrità dei rilasci

**IT:** Verifica tutti i pacchetti scaricati con Python 3 (senza dipendenze esterne): `python tools/verify_release.py --directory PERCORSO_DOWNLOAD`. Il controllo automatico in Actions confronta esclusivamente i digest SHA-256 dichiarati dall'API GitHub con il manifest; i test associati verificano il verificatore, non l'applicazione. Non sostituisce test di installazione, firma o revisione dei sorgenti.

**EN:** Verify all downloaded release packages using Python 3 (no third-party dependencies): `python tools/verify_release.py --directory DOWNLOAD_PATH`. The Actions check compares GitHub-reported SHA-256 digests with the manifest; accompanying tests cover the verifier, not the application. This does not replace installation testing, signing or source review.

---

Un progetto di / A project by **Francesco Pollasto**.
