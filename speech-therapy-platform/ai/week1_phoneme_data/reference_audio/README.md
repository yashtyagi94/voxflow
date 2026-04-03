# Reference Audio Dataset

This folder is used to store reference pronunciation audio files
corresponding to the sentences in the dataset.

## Audio File Naming Convention

Each sentence in the dataset must have one audio file.

Format:
sentence_1.wav
sentence_2.wav
...
sentence_49.wav

## Audio Specifications

- File format: WAV
- Sampling rate: 16 kHz
- Channels: Mono
- Bit depth: 16-bit

## Audio Source

The reference audio can be:
- Recorded manually by a speaker
- Collected from open-source datasets such as:
  - Mozilla Common Voice
  - LibriSpeech

## Purpose

These reference audio files are used to:
- Compare pronunciation
- Perform phoneme-level alignment
- Evaluate speech accuracy in later stages
