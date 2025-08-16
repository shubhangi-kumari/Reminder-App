# Reminder App ⏰

A simple Android/desktop app built with **Python + Kivy** that reminds you to drink water 💧 and study 📚 at specific times.

## Features
- Water reminder every 1 minute (for testing).
- Study reminder at a fixed time (20:10 by default).
- Uses **Text-to-Speech (TTS)** for voice alerts.
- Works on **Desktop** (pyttsx3) and **Android** (pyjnius + TTS).

## Requirements
- Python 3.x
- Kivy
- schedule
- pyjnius (for Android)
- pyttsx3 (for desktop TTS)

## Files
- `code.py` → Main app code.
- `buildozer.spec` → Configuration file for building APK (Android app).

## How to Run (Desktop)
```bash
python code.py
# Reminder-App
A simple Python + Kivy based reminder app
