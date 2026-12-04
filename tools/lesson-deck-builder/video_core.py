import os, subprocess, json, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from mathsvg import F, grid

BRAND = "Algebra 1"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;font-family:Inter,Arial,sans-serif;background:#FBFAF6;color:#1d2433;overflow:hidden;position:relative}
.top{position:absolute;left:0;top:0;width:1920px;height:120px;display:flex;align-items:center;padding:0 60px;gap:28px}
.tag{background:#7030A0;color:#fff;font-weight:800;font-size:34px;padding:12px 26px;border-radius:14px}
.ttl{font-size:52px;font-weight:800;color:#002060}
.brand{position:absolute;right:60px;top:38px;font-size:26px;color:#7a8191;font-weight:600}
.bar{position:absolute;left:60px;right:60px;top:122px;height:6px;border-radius:3px;background:linear-gradient(90deg,#FFC000,#FF0000,#002060,#548235)}
.main{position:absolute;left:60px;right:60px;top:160px;bottom:110px;display:flex;gap:50px;align-items:center}
.left{flex:1;display:flex;flex-direction:column;gap:22px;justify-content:center}
.right{flex:1;display:flex;justify-content:center;align-items:center}
.row{font-size:44px;line-height:1.3;padding:16px 28px;border-radius:18px;background:#fff;border:3px solid #e6e8ee;opacity:.55}
.row.now{opacity:1;border-color:#FFC000;background:#FFF4D6;box-shadow:0 8px 24px rgba(0,0,0,.08)}
.row.done{opacity:1}
.big{font-size:84px;font-weight:800;text-align:center;line-height:1.25}
.c-m{color:#C2185B;font-weight:800}.c-b{color:#1565C0;font-weight:800}.c-g{color:#2E7D32;font-weight:800}.c-r{color:#d32f2f;font-weight:800}.c-o{color:#E65100;font-weight:800}.c-p{color:#7030A0;font-weight:800}
.step{display:inline-block;background:#002060;color:#fff;border-radius:50%;width:58px;height:58px;text-align:center;line-height:58px;font-size:34px;font-weight:800;margin-right:16px;vertical-align:middle}
.foot{position:absolute;left:60px;right:60px;bottom:30px;height:56px;display:flex;justify-content:space-between;align-items:center;font-size:28px;color:#7a8191}
.dots span{display:inline-block;width:18px;height:18px;border-radius:50%;background:#d7dbe4;margin-left:10px}
.dots span.on{background:#7030A0}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .12em;line-height:1.05}
.frac .num{border-bottom:.07em solid currentColor;padding:0 .12em}
.frac .den{padding:0 .12em}
.card{background:#fff;border-radius:24px;border:3px solid #e6e8ee;padding:30px 40px}
.ok{color:#2E7D32;font-weight:800}.no{color:#d32f2f;font-weight:800}
table.t{border-collapse:collapse;font-size:42px}
table.t td,table.t th{border:3px solid #cfd5e1;padding:10px 30px;text-align:center}
table.t th{background:#DEEBF7;color:#002060}
.center{position:absolute;left:60px;right:60px;top:160px;bottom:110px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:34px;text-align:center}
"""

def page(lesson, title, inner, idx, total):
    dots = "".join(f'<span class="{"on" if i <= idx else ""}"></span>' for i in range(total))
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><div class="tag">{lesson}</div><div class="ttl">{title}</div></div>
<div class="brand">Mr Aamer · {BRAND}</div><div class="bar"></div>
{inner}
<div class="foot"><div>American International School Dubai</div><div class="dots">{dots}</div></div>
</body></html>"""

def rows_html(rows, k):
    out = []
    for i, r in enumerate(rows[:k]):
        cls = "now" if i == k - 1 else "done"
        out.append(f'<div class="row {cls}">{r}</div>')
    return "".join(out)

def build(name, lesson, scenes, outdir, voice="af_heart", speed=0.85):
    """scenes: list of (title, [ (inner_html, narration), ... ])"""
    from playwright.sync_api import sync_playwright
    from kokoro_onnx import Kokoro
    import soundfile as sf, numpy as np
    os.makedirs(outdir, exist_ok=True)
    k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
    steps = []
    for title, sts in scenes:
        for inner, say in sts:
            steps.append((title, inner, say))
    total = len(scenes)
    # map step -> scene index
    sidx = []
    for i, (title, sts) in enumerate(scenes):
        sidx += [i] * len(sts)
    clips = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        for i, (title, inner, say) in enumerate(steps):
            png = f"{outdir}/f{i:03d}.png"
            wav = f"{outdir}/a{i:03d}.wav"
            pg.set_content(page(lesson, title, inner, sidx[i], total))
            pg.wait_for_timeout(120)
            pg.screenshot(path=png)
            if not os.path.exists(wav):
                s, sr = k.create(say, voice=voice, speed=speed, lang="en-us")
                pad = np.zeros(int(sr * 0.5), dtype=s.dtype)
                tail = np.zeros(int(sr * 0.9), dtype=s.dtype)
                sf.write(wav, np.concatenate([pad, s, tail]), sr)
            clips.append((png, wav))
        b.close()
    # encode each clip
    lst = []
    for i, (png, wav) in enumerate(clips):
        out = f"{outdir}/c{i:03d}.mp4"
        tmp = f"{outdir}/tmp_c{i:03d}.mp4"
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav]).decode())
        dur = round(dur * 30) / 30
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", png, "-i", wav,
                        "-vf", f"format=yuv420p,loop=-1:1,trim=duration={dur}", "-af", f"apad,atrim=0:{dur}",
                        "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30",
                        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-t", str(dur), tmp], check=True)
        os.replace(tmp, out)
        lst.append(out)
    with open(f"{outdir}/list.txt", "w") as f:
        for c in lst:
            f.write(f"file '{os.path.abspath(c)}'\n")
    final = f"{outdir}/{name}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/list.txt",
                    "-c", "copy", "-movflags", "+faststart", final + ".tmp.mp4"], check=True)
    os.replace(final + ".tmp.mp4", final)
    return final
