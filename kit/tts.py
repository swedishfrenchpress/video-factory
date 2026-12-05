"""Records a video's narration with Kokoro TTS, one beat at a time, then estimates when each word starts.

Usage: tts.py <video_dir>     reads <video_dir>/script.py, writes <video_dir>/voice/vo.wav and voice/timing.json

script.py defines BEATS = [(id, text as written, text as spoken), ...] and may define VOICE, SPEED and FIX
(phoneme replacements for names the engine gets wrong).
"""
import json, re, subprocess, os, sys
MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models")
os.chdir(sys.argv[1]); sys.path.insert(0, ".")
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import script
BEATS = script.BEATS

FPS = 24
LEAD = 4 / FPS          # voice starts at frame 4
GAP = 0.18              # pause between beats
VOICE, SPEED = getattr(script, "VOICE", "am_michael"), getattr(script, "SPEED", 1.10)
FIX = getattr(script, "FIX", {})

k = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
os.makedirs("voice", exist_ok=True)

def syllables(w):
    w = w.lower()
    w = re.sub(r"[^a-z]", "", w)
    if not w: return 1
    if w in ("p", "b", "q", "e", "c", "k"): return 1
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and n > 1 and not w.endswith("le"): n -= 1
    return max(1, n)

def speech_spans(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af",
                          "silencedetect=noise=-35dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = sf.info(path).duration
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    sil = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
    spans, t = [], 0.0
    for s, e in sil:
        if s - t > 0.05: spans.append([t, s])
        t = e
    if dur - t > 0.05: spans.append([t, dur])
    return spans, dur

audio, words, beats = [], [], []
t_cursor = LEAD
SR = 24000
audio.append(np.zeros(int(LEAD * SR), np.float32))
for i, (bid, disp, spoken) in enumerate(BEATS):
    ph = k.tokenizer.phonemize(spoken, "en-us")
    for a, b in FIX.items(): ph = ph.replace(a, b)
    s, sr = k.create(ph, voice=VOICE, speed=SPEED, lang="en-us", is_phonemes=True)
    assert sr == SR
    # trim leading/trailing silence
    thr = 0.01
    nz = np.where(np.abs(s) > thr)[0]
    s = s[max(0, nz[0] - 240): nz[-1] + 1200]
    p = f"voice/b{i:02d}.wav"; sf.write(p, s, sr)
    spans, dur = speech_spans(p)
    toks = spoken.split()
    # phrase chunks by punctuation
    chunks, cur = [], []
    for w in toks:
        cur.append(w)
        if re.search(r"[,:;.?]$", w): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    bw = []
    if len(spans) != len(chunks):
        # pauses do not line up with punctuation: spread words over speech time only, skipping the silences
        if not spans: spans = [[0, dur]]
        speech = sum(e - s0 for s0, e in spans); syl = [syllables(w) for w in toks]; tot = sum(syl)
        def at(u):
            for s0, e in spans:
                if u <= e - s0 + 1e-9: return s0 + u
                u -= e - s0
            return spans[-1][1]
        u = 0.0
        for w, n in zip(toks, syl):
            d = speech * n / tot
            bw.append({"w": re.sub(r"[^\w'-]", "", w).lower(), "t0": t_cursor + at(u), "t1": t_cursor + at(u + d)}); u += d
    else:
        for (a, b), ch in zip(spans, chunks):
            syl = [syllables(w) for w in ch]; tot = sum(syl); t = a
            for w, n in zip(ch, syl):
                d = (b - a) * n / tot
                bw.append({"w": re.sub(r"[^\w'-]", "", w).lower(), "t0": t_cursor + t, "t1": t_cursor + t + d})
                t += d
    beats.append({"i": i, "id": bid, "text": disp, "t0": t_cursor, "t1": t_cursor + dur,
                  "start_f": int(round(t_cursor * FPS)) - 4, "words": bw,
                  "spans": len(spans)})
    words.extend(bw)
    audio.append(s.astype(np.float32))
    t_cursor += dur
    if i < len(BEATS) - 1:
        audio.append(np.zeros(int(GAP * SR), np.float32)); t_cursor += GAP
    print(i, f"{dur:.2f}s spans={len(spans)}/{len(chunks)}", disp[:50])

a = np.concatenate(audio)
sf.write("voice/vo_24k.wav", a, SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "voice/vo_24k.wav", "-ar", "44100",
                "-ac", "1", "voice/vo.wav"], check=True)
json.dump({"beats": beats, "voice_end": t_cursor}, open("voice/timing.json", "w"), indent=1)
print("total voice end", t_cursor)
