# Module 03 — Audio Preprocessing

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Module 02, I learned how to clean written text. This module starts one step earlier, with the sound of someone speaking.

## From sound to digital audio

A microphone captures changes in air pressure. The sample rate tells us how often the signal is measured, and bit depth determines how precisely each measurement is stored.

## Three ways to examine speech

- A **waveform** shows how amplitude changes over time. It helps locate pauses and sudden peaks.
- A **spectrogram** shows which frequencies are strong at each moment. It can reveal a steady background hum during speech.
- **Mel-frequency cepstral coefficients (MFCCs)** summarize the shape of the sound spectrum in short frames. Python’s Librosa library can extract these features.

## What I learned

If a recording has a quiet speaker and a loud fan, increasing the volume makes both louder. I would check the spectrogram for the fan noise and listen again after filtering to make sure quieter speech sounds are still clear.
