#!/usr/bin/env python3
"""Cut N short word/syllable chops for drum pads, and a 'chop sheet' for Simpler.

Usage: ~/.venvs/audio/bin/python -I make_pads.py <vocal.wav> <out dir> [--n 16] [--slot 1.0]
  pads/padNN_<time>s.wav  individual chops (drag all onto a Drum Rack pad at once)
  chop_sheet_<N>x<slot>s.wav  all chops back to back, each in an equal slot, so
                          Simpler > Slicing > Slice By: Region, N gives exact slices
"""
import argparse
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("vocal"); ap.add_argument("out")
ap.add_argument("--n", type=int, default=16)
ap.add_argument("--slot", type=float, default=1.0)
a = ap.parse_args()

y, sr = sf.read(a.vocal, always_2d=True)
mono = y.mean(1)
out = Path(a.out); pads = out / "pads"; pads.mkdir(parents=True, exist_ok=True)
for f in pads.glob("pad*.wav"):
    f.unlink()

hop = 256
onsets = librosa.onset.onset_detect(y=mono, sr=sr, hop_length=hop, backtrack=True, units="samples",
                                    pre_max=8, post_max=8, delta=0.07, wait=int(0.18 * sr / hop))
rms = librosa.feature.rms(y=mono, frame_length=1024, hop_length=hop)[0]
maxlen = int((a.slot - 0.05) * sr); minlen = int(0.18 * sr)
cands = []
for i, s in enumerate(onsets):
    nxt = onsets[i + 1] if i + 1 < len(onsets) else len(mono)
    e = min(nxt, s + maxlen)
    # trim the tail where the level falls 30 dB below the chop's peak
    seg_r = rms[s // hop: max(s // hop + 1, e // hop)]
    if len(seg_r) == 0:
        continue
    keep = np.where(20 * np.log10(seg_r + 1e-9) > 20 * np.log10(seg_r.max() + 1e-9) - 30)[0]
    e = min(e, s + (keep[-1] + 1) * hop + int(0.03 * sr))
    if e - s < minlen:
        continue
    loud = float(np.sqrt(np.mean(mono[s:e] ** 2)))
    cands.append((s, e, loud))

# choose N: loudest-first, but no two chops starting within 0.35 s of each other,
# and at least 3 from the "mudda" outro (>= 27.5 s) if available
cands.sort(key=lambda c: -c[2])
chosen = []
outro = [c for c in cands if c[0] >= 27.5 * sr][:3]
for c in outro + cands:
    if len(chosen) >= a.n:
        break
    if all(abs(c[0] - d[0]) > 0.35 * sr for d in chosen):
        chosen.append(c)
chosen.sort(key=lambda c: c[0])  # pad order = time order

slot = int(a.slot * sr)
sheet = np.zeros((slot * len(chosen), y.shape[1]))
fi = int(0.003 * sr); fo = int(0.02 * sr)
lines = []
for k, (s, e, _) in enumerate(chosen):
    seg = y[s:e].copy()
    seg[:fi] *= np.linspace(0, 1, fi)[:, None]
    seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
    seg *= 10 ** ((-1.0 - 20 * np.log10(np.abs(seg).max() + 1e-9)) / 20)  # each pad peaks at -1 dBFS
    name = f"pad{k+1:02d}_{s/sr:05.2f}s.wav"
    sf.write(pads / name, seg, sr, subtype="PCM_24")
    sheet[k * slot: k * slot + len(seg)] = seg
    note = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][(36 + k) % 12] + str((36 + k) // 12 - 2)
    lines.append(f"pad {k+1:2d}  {note:4s} {s/sr:6.2f}s  {(e-s)/sr:4.2f}s  {name}")
sheet_name = f"chop_sheet_{len(chosen)}x{a.slot:g}s.wav"
sf.write(out / sheet_name, sheet, sr, subtype="PCM_24")
(pads / "index.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines)); print(f"\n{sheet_name}: {len(chosen)} slots of {a.slot:g}s")
