"""Mixes a video's narration with a quiet synthesized pad and normalizes to -14 LUFS.

Usage: audio.py <video_dir>     reads voice/vo.wav, voice/timing.json and build/index.html (run build.py first), writes build/mix.wav

script.py may define MUSIC_SECTIONS (beat ids where the chord changes) and MUSIC_CHORDS (one more chord than sections).
"""
import numpy as np, soundfile as sf, math, subprocess, json, os, sys
os.chdir(sys.argv[1]); sys.path.insert(0, "."); os.makedirs("build", exist_ok=True)
import script
from scipy.signal import butter, sosfilt
SR = 44100
rng = np.random.default_rng(3)
T = json.load(open("voice/timing.json"))["beats"]
import re
END = float(re.search(r"const END=([\d.]+);", open("build/index.html").read()).group(1))   # video length, set by build.py
bt = lambda i: next(b for b in T if str(b["id"]) == str(i))["words"][0]["t0"]
def lp(x, f, o=2): return sosfilt(butter(o, f, btype="low", fs=SR, output="sos"), x)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11, "Bb": 10}
def hz(name, octave): return 440 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)
CH = {"Dm": [("D", 2), ("A", 2), ("D", 3), ("F", 3), ("A", 3)], "Bb": [("Bb", 1), ("F", 2), ("Bb", 2), ("D", 3), ("F", 3)],
      "Gm": [("G", 1), ("D", 2), ("G", 2), ("Bb", 2), ("D", 3)], "Am": [("A", 1), ("E", 2), ("A", 2), ("C", 3), ("E", 3)],
      "F": [("F", 1), ("C", 2), ("F", 2), ("A", 2), ("C", 3)], "C": [("C", 2), ("G", 2), ("C", 3), ("E", 3), ("G", 3)],
      "D": [("D", 2), ("A", 2), ("D", 3), ("F", 3), ("A", 3)]}
def voice(freq, n, det):
    t = np.arange(n) / SR; out = np.zeros(n)
    for h, a in ((1, 1.0), (2, 0.36), (3, 0.16), (4, 0.08)):
        for d in (-det, det): out += a * np.sin(2 * math.pi * freq * h * (1 + d) * t + rng.uniform(0, 6.28))
    return out
total = int(END * SR)
bounds = [0] + [int(bt(i) * SR) for i in getattr(script, "MUSIC_SECTIONS", [])] + [total]
names = getattr(script, "MUSIC_CHORDS", ["Dm"])
assert len(names) == len(bounds) - 1, "MUSIC_CHORDS needs one more entry than MUSIC_SECTIONS"
pad = np.zeros(total); xf = int(1.2 * SR)
for i, nm in enumerate(names):
    a, b = max(0, bounds[i] - xf), min(total, bounds[i + 1] + xf); n = b - a; v = np.zeros(n)
    for note, o in CH[nm]:
        f = hz(note, o)
        if nm == "D" and note == "F": f *= 2 ** (1 / 12)        # major third on the last line
        v += voice(f, n, 0.002) / (1 + 0.35 * o)
    k = min(xf, n // 3); r = np.ones(n); r[:k] = np.linspace(0, 1, k); r[-k:] = np.linspace(1, 0, k)
    pad[a:b] += v * r
pad = lp(pad, 900, 4); t = np.arange(total) / SR
pad *= 0.8 + 0.2 * np.sin(2 * math.pi * t / 9.0); pad /= np.abs(pad).max()
vo, sr = sf.read("voice/vo.wav"); assert sr == SR
v = np.zeros(total); v[:min(len(vo), total)] = vo[:total]; v /= np.abs(v).max()
a = np.abs(v); win = int(0.05 * SR)
env = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, mode="same")); env /= env.max()
att, rel = 1 - math.exp(-1 / (0.02 * SR)), 1 - math.exp(-1 / (0.4 * SR)); sm = np.zeros(total); s = 0.0; step = 64
for i in range(0, total, step):
    x = env[i]; c = att if x > s else rel; s += (1 - (1 - c) ** step) * (x - s); sm[i:i + step] = s
mus = pad * 0.30 * (1 - 0.6 * np.clip(sm * 3, 0, 1))
fi = int(1.5 * SR); mus[:fi] *= np.linspace(0, 1, fi); fo = int(2.5 * SR); mus[-fo:] *= np.linspace(1, 0, fo)
mix = v + mus; mix *= 0.89 / np.abs(mix).max()
sf.write("build/mix_pre.wav", mix.astype(np.float32), SR)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "build/mix_pre.wav", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "build/mix_pre.wav", "-af", af, "-ar", "48000", "build/mix.wav"], check=True)
print("in", m["input_i"], "dur", total / SR)
