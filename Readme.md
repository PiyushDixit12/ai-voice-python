# 🎙️ AI Voice Cloning with XTTS (Hindi + English)

This project generates natural human-like speech from text using **XTTS v2 (Coqui TTS)**.  
It supports **voice cloning**, **emotions**, **pauses**, and **high-quality audio output**.

---

## 🚀 Features

- Clone your own voice from sample audio
- Supports Hindi (`hi`) and English (`en`)
- Emotional and expressive speech
- Generate WAV / MP3 audio
- Works offline after model download
- Can run on local PC or remote server (via VNC)

---

## 🛠 Tech Stack

- Python 3.10.10
- PyTorch 2.1.0 (CPU)
- Coqui TTS (XTTS v2)
- FFmpeg
- Pydub

---

## 💻 System Requirements

Minimum:
- 8 GB RAM
- 10 GB free disk
- Windows / Linux / macOS

Recommended:
- 16 GB RAM
- SSD

---

## 1️⃣ Install Python

Download Python **3.10.10** only:

https://www.python.org/downloads/release/python-31010/

During install:
- ✅ Check: *Add Python to PATH*
- ❌ Do NOT install Python 3.13 / 3.14

Verify:
```bash
python --version
```

## 2️⃣ Install FFmpeg (Required)

XTTS needs FFmpeg for audio processing.

Windows

Download:
```
https://www.gyan.dev/ffmpeg/builds/
```
Steps:

```
Download: ffmpeg-release-full.7z
```

Extract it
```
Copy path: ffmpeg/bin

Add it to System PATH
```

Verify:
```
ffmpeg -version
```

## 3️⃣ Clone Project

```
git clone https://github.com/your-username/ai-voice.git

cd ai-voice
```

## 4️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

## 5️⃣ Install Dependencies

```
pip install torch==2.1.0+cpu torchaudio==2.1.0 --index-url https://download.pytorch.org/whl/cpu

pip install TTS pydub soundfile
```
This will download:

- PyTorch (~200 MB)

- XTTS model (~2.8 GB on first run)

## 6️⃣ Backend Server Run

```
uvicorn src.app_server:app --reload
```
