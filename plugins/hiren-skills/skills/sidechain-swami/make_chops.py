#!/usr/bin/env python3
"""Cut a vocal into phrase chops and turn its sung melody into a bassline MIDI.

Usage: ~/.venvs/audio/bin/python -I make_chops.py <vocal.wav> <out dir> [--bpm 137] [--key C#] [--until SEC]
  chops/NN_<start>s.wav  one file per sung phrase (split on gaps), 5 ms fades
  chops/index.txt        start/end/length/median pitch of each chop
  bassline_<key>.mid     the singer's melody, snapped to the key's minor scale,
                         dropped to bass register, quantized to 1/8 at --bpm
"""
import argparse
from pathlib import Path

import librosa
import mido
import numpy as np
import soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("vocal"); ap.add_argument("out")
ap.add_argument("--bpm", type=float, default=137.0)
ap.add_argument("--key", default="C#")
ap.add_argument("--until", type=float, default=None, help="only use audio before this second")
a = ap.parse_args()

y, sr = sf.read(a.vocal, always_2d=True)
out = Path(a.out); (out / "chops").mkdir(parents=True, exist_ok=True)
mono = y.mean(1)
end = len(mono) if a.until is None else int(a.until * sr)

# --- phrase chops: split where the voice is >35 dB below its peak for a while
iv = librosa.effects.split(mono[:end], top_db=35, frame_length=2048, hop_length=512)
merged = []
for s, e in iv:  # merge only near-zero gaps: his phrases are split by ~50 ms breaths
    if merged and s - merged[-1][1] < 0.02 * sr:
        merged[-1][1] = e
    else:
        merged.append([s, e])
merged = [(s, e) for s, e in merged if e - s > 0.3 * sr]  # drop tiny blips
fade = int(0.005 * sr); ramp = np.linspace(0, 1, fade)[:, None]
lines = []
for i, (s, e) in enumerate(merged, 1):
    s = max(0, s - int(0.03 * sr)); e = min(len(mono), e + int(0.08 * sr))
    seg = y[s:e].copy(); seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
    f0, vf, _ = librosa.pyin(seg.mean(1), fmin=70, fmax=600, sr=sr)
    note = librosa.hz_to_note(np.nanmedian(f0)) if np.any(vf) else "-"
    name = f"{i:02d}_{s/sr:05.1f}s.wav"
    sf.write(out / "chops" / name, seg, sr, subtype="PCM_24")
    lines.append(f"{name}\t{s/sr:6.2f}-{e/sr:6.2f}s\t{(e-s)/sr:5.2f}s\tpitch~{note}")
(out / "chops" / "index.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

# --- melody -> bassline
hop = 512
f0, vf, _ = librosa.pyin(mono[:end], fmin=70, fmax=600, sr=sr, hop_length=hop)
t = librosa.times_like(f0, sr=sr, hop_length=hop)
names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
root = names.index(a.key)
scale = {(root + iv_) % 12 for iv_ in (0, 2, 3, 5, 7, 8, 10)}  # natural minor
beat = 60.0 / a.bpm; step = beat / 2  # 1/8 note grid
notes = []
for k in range(int(t[-1] / step)):
    m = (t >= k * step) & (t < (k + 1) * step) & vf
    if m.sum() < 3:
        notes.append(None); continue
    p = int(round(np.median(librosa.hz_to_midi(f0[m]))))
    while p % 12 not in scale:  # snap down to the scale
        p -= 1
    notes.append(p)
events = []  # merge repeats into longer notes
for k, p in enumerate(notes):
    if p is None: continue
    if events and events[-1][0] == p and events[-1][1] + events[-1][2] == k:
        events[-1][2] += 1
    else:
        events.append([p, k, 1])
if events:
    med = np.median([p for p, _, _ in events])
    shift = 12 * round((med - 46) / 12)  # move the line to around A#1 (MIDI ~46, 58 Hz)
    mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(a.bpm)))
    tr.append(mido.MetaMessage("track_name", name=f"singer bassline {a.key}m"))
    now = 0; tpk = 240  # ticks per 1/8
    for p, k, n in events:
        on = k * tpk
        tr.append(mido.Message("note_on", note=int(p - shift), velocity=100, time=on - now))
        tr.append(mido.Message("note_off", note=int(p - shift), velocity=0, time=n * tpk - 10))
        now = on + n * tpk - 10
    path = out / f"bassline_{a.key.replace('#', 's')}m.mid"
    mid.save(path)
    print(f"\nbassline: {len(events)} notes over {len(notes)*step:.1f}s -> {path.name}")
