# Edge Biometrics & Keyword Spotting System (MVP)

## Overview
This repository contains a Minimum Viable Product (MVP) for an Edge Biometrics and Keyword Spotting System. It is designed to verify both speaker identity and phonetic content by leveraging acoustic feature extraction and sequence alignment algorithms. The system operates locally, making it suitable for edge computing applications where privacy and latency are priorities.

## System Architecture
The project is modularized into three primary components:

*   **AudioRecorder:** Manages hardware interactions for audio capture. It interfaces with the default microphone to record standard CD-quality audio (44100 Hz). It also features a Voice Activity Detection (VAD) layer that passively monitors environmental noise in 0.1-second chunks, triggering a full recording only when an acoustic energy threshold is surpassed.
*   **VoiceAuthenticator:** The core biometric engine. It utilizes the `librosa` library to extract a 39-dimensional feature matrix per frame, consisting of Static MFCCs (vocal tract shape), Deltas (phonetic velocity), and Delta-Deltas (phonetic acceleration). It applies Z-Score normalization to mitigate volume variations and uses Dynamic Time Warping (DTW) to calculate the mathematical distance between acoustic sequences, handling temporal variations in speech.
*   **Main CLI (Command Line Interface):** An interactive menu that orchestrates the data augmentation pipeline for enrollment, manual verification triggers, and continuous background listening loops.

## Dependencies
The system requires Python 3.x and the following libraries:
*   `numpy`
*   `scipy`
*   `sounddevice`
*   `librosa`

You can install them via pip:
```bash
pip install numpy scipy sounddevice librosa