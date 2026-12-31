import argparse
import json
import subprocess
import wave
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

PROJ = Path(r"D:\AI_VD\Copy style\Kham_Pha\03_Video_LyThuongKiet_GocKhamPha")
HTML_PATH = PROJ / "web" / "index.html"
TIMINGS_PATH = PROJ / "audio" / "voice_timings.json"
RENDER_DIR = PROJ / "renders"
RENDER_DIR.mkdir(parents=True, exist_ok=True)
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def run_qa(timings):
    S = timings["shots"]
    picks = [
        (S[0]["shot_start"] + 5.2,  "S01 — 100.000 Quân Tống + Counter Vàng"),
        (S[1]["shot_start"] + 8.6,  "S02 — Mặt Cắt Phòng Tuyến 3 Lớp"),
        (S[2]["shot_start"] + 6.5,  "S03 — Bản Đồ Chiến Thuật Sông Như Nguyệt"),
        (S[3]["shot_start"] + 6.5,  "S04 — Đêm Đền Trương Hống (Push-in Chibi)"),
        (S[4]["shot_start"] + 5.5,  "S05 — Sunburst Halo NAM QUỐC SƠN HÀ"),
        (S[5]["shot_start"] + 11.0, "S06 — Bình Minh + Tờ Lịch 900+ Năm + CTA"),
    ]
    imgs = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(HTML_PATH.as_uri())
        page.evaluate("t => { window.__TIMINGS = t; }", timings)
        for t, lbl in picks:
            page.evaluate("t => window.__seekTo(t)", t)
            imgs.append((t, lbl, Image.open(BytesIO(page.screenshot(type="png"))).convert("RGB")))
        browser.close()

    tw, th = 960, 540
    pad = 14
    W = pad + 2 * (tw + pad)
    H = 60 + 3 * (th + 30 + pad) + pad
    can = Image.new("RGB", (W, H), (14, 15, 20))
    draw = ImageDraw.Draw(can)
    fh = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 24)
    fl = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 17)
    draw.text((pad, 16), "VISUAL QA — LÝ THƯỜNG KIỆT (1:1 GÓC KHÁM PHÁ 2D VECTOR) — 6 SCENES", fill=(245, 240, 225), font=fh)
    for i, (t, lbl, im) in enumerate(imgs):
        r, c = i // 2, i % 2
        x = pad + c * (tw + pad)
        y = 60 + r * (th + 30 + pad)
        can.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        draw.text((x + 6, y + th + 4), f"[{t:.1f}s] {lbl}", fill=(235, 210, 150), font=fl)
    out = RENDER_DIR / "00_QA_6scenes_GocKhamPha.jpg"
    can.save(out, quality=92)
    print(f"QA saved: {out}")


def render_chunk(args):
    idx, sf, ef, fps, timings = args
    chunk_mp4 = RENDER_DIR / f"chunk_{idx:02d}.mp4"
    ff_cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(fps),
        "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        str(chunk_mp4),
    ]
    proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(HTML_PATH.as_uri())
        page.evaluate("t => { window.__TIMINGS = t; }", timings)
        for fidx in range(sf, ef):
            page.evaluate("t => window.__seekTo(t)", fidx / fps)
            proc.stdin.write(Image.open(BytesIO(page.screenshot(type="jpeg", quality=95))).convert("RGB").tobytes())
        browser.close()
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"chunk {idx} failed")
    return str(chunk_mp4)


def build_audio_and_wrap(timings, raw_concat_txt):
    sr = 48000
    dur = float(timings["total_duration"])
    n = int(round(dur * sr))
    t = np.linspace(0, dur, n, endpoint=False)

    # Chapter-scored East Asian BGM + targeted 2D SFX
    bgm = (
        0.35 * np.sin(2 * np.pi * 73.42 * t)
        + 0.24 * np.sin(2 * np.pi * 110.0 * t)
        + 0.14 * np.sin(2 * np.pi * 146.83 * t)
    ) * (0.72 + 0.28 * np.sin(2 * np.pi * 0.12 * t)) * 0.22
    bgm = bgm.astype(np.float32)

    def add_at(buf, sig, sec, gain=1.0):
        i = int(round(sec * sr))
        if 0 <= i < len(buf):
            e = min(len(buf), i + len(sig))
            buf[i:e] += sig[:e - i] * gain

    notes = [293.66, 329.63, 392.0, 440.0, 523.25, 440.0, 392.0, 329.63]
    for k in range(int(dur / 0.9)):
        pt = np.linspace(0, 1.2, int(sr * 1.2), endpoint=False)
        f = notes[k % len(notes)]
        sig = (np.sin(2 * np.pi * f * pt) + 0.32 * np.sin(4 * np.pi * f * pt)) * np.exp(-pt * 4.5) * (1 - np.exp(-pt * 80))
        add_at(bgm, sig, k * 0.9 + 0.1, 0.14)

    S = timings["shots"]
    for idx, sh in enumerate(S):
        tt = np.linspace(0, 0.7, int(sr * 0.7), endpoint=False)
        drum = np.sin(2 * np.pi * (64 + 30 * np.exp(-tt * 16)) * tt) * np.exp(-tt * 5.5)
        add_at(bgm, drum, sh["shot_start"] + 0.05, 0.30)

    # Shimmer chime on "NAM QUỐC SƠN HÀ" (S05)
    ct = np.linspace(0, 1.8, int(sr * 1.8), endpoint=False)
    chime = (np.sin(2 * np.pi * 587.33 * ct) + 0.6 * np.sin(2 * np.pi * 880 * ct)) * np.exp(-ct * 2.5)
    add_at(bgm, chime, S[4]["shot_start"] + 0.1, 0.25)

    bgm[:sr] *= np.linspace(0, 1, sr)
    bgm[-int(1.8 * sr):] *= np.linspace(1, 0, int(1.8 * sr))

    bgm_p = PROJ / "audio" / "bgm_khampha.wav"
    pcm = np.clip(bgm * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(bgm_p), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm.tobytes())

    voice_p = PROJ / "audio" / "voice_thien_minh.wav"
    mix_p = PROJ / "audio" / "final_mix_14lufs.wav"
    fc = (
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[v_main][v_sc];"
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.22[bgm_in];"
        "[bgm_in][v_sc]sidechaincompress=threshold=0.02:ratio=6:attack=35:release=320:makeup=1[bgm_duck];"
        "[v_main][bgm_duck]amix=inputs=2:duration=first:normalize=0,"
        "loudnorm=I=-14.0:TP=-1.5:LRA=4.0[out]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(voice_p), "-i", str(bgm_p),
        "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", str(mix_p)
    ], check=True)

    # 1. Final 16:9 Master
    out_16x9 = RENDER_DIR / "01_LyThuongKiet_GocKhamPha_16x9_1080p30.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(raw_concat_txt),
        "-i", str(mix_p),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", str(out_16x9)
    ], check=True)
    print(f"DONE 16:9: {out_16x9}")

    # 2. Final 9:16 Vertical Góc Khám Phá Wrapper
    hdr_png = RENDER_DIR / "header_9x16.png"
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fp = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 34)
    fe = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 34)
    ft = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 76)
    pw, ph = 290, 56
    px, py = (1080 - pw) // 2, 268
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=14, fill=(18, 16, 20, 185), outline=(255, 255, 255, 235), width=3)
    d.text((540, py + ph // 2), "Góc Khám Phá", fill=(255, 255, 255, 255), font=fp, anchor="mm")
    d.text((540, 368), "MƯỜI VẠN QUÂN TỐNG · SÔNG NHƯ NGUYỆT", fill=(238, 98, 62, 255), font=fe, anchor="mm", stroke_width=5, stroke_fill=(18, 14, 14, 255))
    d.text((544, 458), "LÝ THƯỜNG KIỆT", fill=(0, 0, 0, 165), font=ft, anchor="mm", stroke_width=9, stroke_fill=(0, 0, 0, 165))
    d.text((540, 452), "LÝ THƯỜNG KIỆT", fill=(244, 211, 94, 255), font=ft, anchor="mm", stroke_width=8, stroke_fill=(18, 14, 14, 255))
    d.rectangle([0, 591, 1080, 595], fill=(15, 12, 12, 255))
    d.rectangle([0, 1201, 1080, 1205], fill=(15, 12, 12, 255))
    img.save(hdr_png)

    # ASS 2-line auto-wrapped subtitles
    ass_p = RENDER_DIR / "subtitles_9x16.ass"
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,46,&H00FFFFFF,&H000000FF,&H00121212,&H80000000,-1,0,0,0,100,100,0,0,1,5.5,2.5,8,90,90,1245,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def fmt_ass(sec):
        return f"{int(sec // 3600)}:{int((sec % 3600) // 60):02d}:{sec % 60:05.2f}"
    lines = [hdr]
    for sh in timings["shots"]:
        subs = sh["subtitles"]
        t0, t1 = sh["speech_start"], sh["speech_end"]
        tot = sum(len(x) for x in subs)
        cur = t0
        for sub in subs:
            nxt = cur + (t1 - t0) * (len(sub) / max(1, tot))
            lines.append(f"Dialogue: 0,{fmt_ass(cur)},{fmt_ass(nxt)},Default,,0,0,0,,{sub}\n")
            cur = nxt
    ass_p.write_text("".join(lines), encoding="utf-8")

    out_9x16 = RENDER_DIR / "02_LyThuongKiet_GocKhamPha_9x16_1080x1920.mp4"
    ass_esc = str(ass_p).replace("\\", "/").replace(":", "\\:")
    fc_v = (
        "[0:v]scale=3414:1920,crop=1080:1920,gblur=sigma=32,eq=brightness=-0.16:saturation=0.92[bg];"
        "[0:v]scale=1080:608[fg];"
        "[bg][fg]overlay=0:594[comp];"
        f"[comp][1:v]overlay=0:0,ass='{ass_esc}'[vout]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(out_16x9), "-i", str(hdr_png), "-i", str(mix_p),
        "-filter_complex", fc_v,
        "-map", "[vout]", "-map", "2:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", str(out_9x16)
    ], check=True)
    print(f"DONE 9:16: {out_9x16}")


def run_render(timings, fps=30, workers=4):
    total_f = int(round(float(timings["total_duration"]) * fps))
    step = (total_f + workers - 1) // workers
    tasks = [(i, i * step, min(total_f, (i + 1) * step), fps, timings) for i in range(workers) if i * step < total_f]
    print(f"Rendering {total_f} frames across {len(tasks)} Chrome workers...", flush=True)
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        chunks = list(ex.map(render_chunk, tasks))
    concat_txt = RENDER_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{Path(c).name}'" for c in chunks), encoding="utf-8")
    build_audio_and_wrap(timings, concat_txt)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--qa", action="store_true")
    ap.add_argument("--render", action="store_true")
    a = ap.parse_args()
    with open(TIMINGS_PATH, "r", encoding="utf-8") as f:
        timings = json.load(f)
    if a.qa:
        run_qa(timings)
    if a.render:
        run_render(timings)
