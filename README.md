# Ayah Quest (Android project)

Android app project for a Quran memorisation challenge.

## Features
- Text and Reader modes.
- Entire Quran, selected سورة, or selected جزء.
- Random starting ayah from the selected range.
- Text mode reveals the surah/ayah/juz reference and lets the user move to the following ayah.
- Reader streams verse-by-verse audio from EveryAyah; pauses after a random 2–4 ayahs.
- Reciters: Mishary Alafasy and Maher Al-Muaiqly.
- Reader mode checks for Wi-Fi transport before starting.
- Quran text is downloaded at build time and packaged into the APK for offline Text mode.

## Build
Open the **Actions** tab and run **Build Ayah Quest APK** (or wait for the first push build). Download the `ayah-quest-debug-apk` artifact from the completed workflow run. Extract `app-debug.apk` and install it on Android.

GitHub Actions free usage limits apply. This project does not configure paid cloud services, API keys, Firebase, or a backend.

## Quran text source
The build script obtains Uthmani text and metadata from AlQuran Cloud's Quran API. Tanzil text is used verbatim under its attribution terms. See `app/src/main/assets/TANZIL-NOTICE.txt`; do not modify the Quran text. Source: https://tanzil.net.

## Audio
Audio is streamed from EveryAyah using `Alafasy_128kbps` and `MaherAlMuaiqly128kbps`. Reader mode requires Wi-Fi and an internet connection; audio is not bundled in the APK.