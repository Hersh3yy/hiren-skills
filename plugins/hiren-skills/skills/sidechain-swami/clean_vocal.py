#!/usr/bin/env python3
"""Clean a field recording of a singer: separate the vocal, remove wind, and
make a polished version.

Usage: ~/.venvs/audio/bin/python clean_vocal.py <input media> <output dir>

Writes:
  01_original.wav          audio pulled out of the video, untouched
  02_vocals_separated.wav  Demucs AI vocal stem (wind/background mostly gone)
  03_background.wav        everything Demucs judged "not vocal" (wind, street)
  04_vocals_clean.wav      02 + high-pass + gentle spectral denoise (no dynamics)
  05_vocals_polished.wav   04 + EQ + compression + limiter, ready to chop
"""
import subprocess
import sys
from pathlib import Path

import librosa
import noisereduce as nr
import numpy as np
import soundfile as sf
from pedalboard import (Compressor, Gain, HighShelfFilter, HighpassFilter,
                        Limiter, LowShelfFilter, Pedalboard, PeakFilter)

src = Path(sys.argv[1]).expanduser()
out = Path(sys.argv[2]).expanduser()
out.mkdir(parents=True, exist_ok=True)
SR = 44100

# 1. Pull audio out of the video
orig = out / "01_original.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn",
                "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s24le", str(orig)], check=True)

# 2. AI vocal separation (Demucs, fine-tuned hybrid transformer model)
sep_dir = out / "_demucs"
stem_dir = sep_dir / "htdemucs_ft" / orig.stem
if not (stem_dir / "vocals.wav").exists():  # slow step: skip if already done
    subprocess.run([sys.executable, "-m", "demucs", "-n", "htdemucs_ft", "--two-stems=vocals",
                    "-o", str(sep_dir), str(orig)], check=True)
vocals, sr = sf.read(stem_dir / "vocals.wav", always_2d=True)
backing, _ = sf.read(stem_dir / "no_vocals.wav", always_2d=True)
sf.write(out / "02_vocals_separated.wav", vocals, sr, subtype="PCM_24")
sf.write(out / "03_background.wav", backing, sr, subtype="PCM_24")

# 3. Wind removal: steep high-pass (wind lives mostly below ~120 Hz) + denoise
x = vocals.T.astype(np.float32)  # (channels, samples)
hp = Pedalboard([HighpassFilter(110), HighpassFilter(110)])  # 2x 12 dB/oct = 24 dB/oct
x = hp(x, sr)
# Use the "not vocal" stem as the noise profile, applied gently
noise = backing.T.astype(np.float32)
x = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=False,
                    prop_decrease=0.6, n_fft=2048)
def peak_db(a):
    return 20 * np.log10(np.abs(a).max() + 1e-12)

x = x * 10 ** ((-1.0 - peak_db(x)) / 20)  # normalize clean version to -1 dBFS peak
sf.write(out / "04_vocals_clean.wav", x.T, sr, subtype="PCM_24")

# 4. Polish: tame mud, add presence and air, compress, limit
polish = Pedalboard([
    LowShelfFilter(cutoff_frequency_hz=250, gain_db=-2.0),
    PeakFilter(cutoff_frequency_hz=450, gain_db=-2.5, q=1.2),   # boxy phone tone
    PeakFilter(cutoff_frequency_hz=3000, gain_db=2.5, q=0.9),   # presence
    HighShelfFilter(cutoff_frequency_hz=9000, gain_db=2.0),     # air
    Compressor(threshold_db=-18, ratio=3.5, attack_ms=8, release_ms=120),
])
y = polish(x, sr)
# make-up gain: push 3 dB into the limiter, ceiling -1 dBFS
y = Pedalboard([Gain(-1.0 - peak_db(y) + 3.0), Limiter(threshold_db=-1.0, release_ms=80)])(y, sr)
y = y * 10 ** ((-1.0 - peak_db(y)) / 20)  # hard ceiling: limiter can overshoot
sf.write(out / "05_vocals_polished.wav", y.T, sr, subtype="PCM_24")

# 5. Quick analysis to help pick key and tempo for the beat
mono = librosa.to_mono(y)
chroma = librosa.feature.chroma_cqt(y=mono, sr=sr).mean(axis=1)
names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
major = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
minor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
scores = [(np.corrcoef(np.roll(major, i), chroma)[0, 1], f"{names[i]} major") for i in range(12)]
scores += [(np.corrcoef(np.roll(minor, i), chroma)[0, 1], f"{names[i]} minor") for i in range(12)]
scores.sort(reverse=True)
f0, voiced, _ = librosa.pyin(mono, fmin=70, fmax=600, sr=sr)
tonic = librosa.hz_to_note(np.nanmedian(f0)) if np.any(voiced) else "?"
tempo, _ = librosa.beat.beat_track(y=mono, sr=sr)
report = (f"Key guesses: {', '.join(f'{k} ({s:.2f})' for s, k in scores[:3])}\n"
          f"Median sung pitch: {tonic}\n"
          f"Rhythmic tempo guess (field recording, unreliable): {float(np.atleast_1d(tempo)[0]):.1f} BPM\n"
          f"Peak levels dBFS: original {20*np.log10(np.abs(vocals).max()+1e-9):.1f}, "
          f"polished {20*np.log10(np.abs(y).max()+1e-9):.1f}\n")
(out / "analysis.txt").write_text(report)
print(report)
