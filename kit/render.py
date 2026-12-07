"""Films a video's build/index.html with headless Chrome.

Usage: render.py <video_dir> sheet                          contact sheet: one still per scene, fully built, in build/contact-sheet.jpg
       render.py <video_dir> shots <t> [<t> ...]          stills at those times (seconds), into build/dbg/
       render.py <video_dir> seg <first_frame> <end_frame> <out.mp4>   one encoded segment, in build/
"""
import sys, subprocess, time, os, shutil
os.chdir(os.path.join(sys.argv[1], "build"))
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
from playwright.sync_api import sync_playwright
# Review mode: FPS=15 DSF=0.33334 CRF=24 PRESET=veryfast gives a 640x360 copy in about a minute. Frame numbers then count at FPS.
FPS = int(os.environ.get("FPS", 30)); DSF = float(os.environ.get("DSF", 1))
CRF = os.environ.get("CRF", "16"); PRESET = os.environ.get("PRESET", "medium")
URL = "file://" + os.path.abspath("index.html")
def open_page(p):
    b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--font-render-hinting=none", "--disable-lcd-text", "--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=DSF)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL); 
    try: pg.evaluate("window.ready")
    except Exception as e: print("ERR", e, errs); raise
    if errs: print("PAGE ERRORS", errs); sys.exit(1)
    return b, pg
mode = sys.argv[2]
with sync_playwright() as p:
    b, pg = open_page(p)
    if mode == "sheet":
        from PIL import Image, ImageDraw
        times = pg.evaluate("scenes.map(s => [s.in, s.out])")
        W, H, cols = 640, 360, 4
        rows_ = -(-len(times) // cols); sheet = Image.new("RGB", (cols * W, rows_ * (H + 28)), "white"); dr = ImageDraw.Draw(sheet)
        for i, (t_in, t_out) in enumerate(times):
            t = max(t_in, t_out - 0.3)                     # just before the scene leaves: everything is on screen
            pg.evaluate(f"seek({t})"); pg.screenshot(path="sheet_tmp.png")
            im = Image.open("sheet_tmp.png").convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 28)
            sheet.paste(im, (x, y)); dr.text((x + 8, y + H + 8), f"{i + 1:02d}   {int(t_in // 60)}:{t_in % 60:04.1f}", fill="black")
        os.remove("sheet_tmp.png"); sheet.save("contact-sheet.jpg", quality=85)
        print("wrote", os.path.abspath("contact-sheet.jpg"), len(times), "scenes")
    elif mode == "shots":
        os.makedirs("dbg", exist_ok=True)
        for t in map(float, sys.argv[3:]):
            pg.evaluate(f"seek({t})"); pg.screenshot(path=f"dbg/t{t:07.2f}.png")
        print("END", pg.evaluate("END"))
    elif mode == "seg":
        f0, f1, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        tmp = out.replace(".mp4", ".part.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-",
            "-vf", "scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", PRESET, "-crf", CRF, "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", tmp], stdin=subprocess.PIPE)
        last, img, t0, shots = None, None, time.time(), 0
        for f in range(f0, f1):
            sig = pg.evaluate(f"seek({f / FPS})")
            if sig != last:
                img = pg.screenshot(type="jpeg", quality=92); last = sig; shots += 1
            ff.stdin.write(img)
            if (f - f0) % 300 == 0: print(out, f, shots, f"{time.time() - t0:.0f}s", flush=True)
        ff.stdin.close(); rc = ff.wait()
        if rc == 0: os.replace(tmp, out)
        print("done", out, rc, shots, flush=True)
    b.close()
