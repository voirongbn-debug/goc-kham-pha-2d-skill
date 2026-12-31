---
name: goc-kham-pha-2d
description: >-
  Build 1-of-1 Vietnamese historical storytelling videos ("Góc Khám Phá" 2D Vector
  style) purely in HTML5 Canvas/SVG code: warm espresso thick-ink (#36251F) shield-face
  characters with winged almond eyes, dual catchlights, trapezoid brows, angular L-nose,
  lip-sync teeth mouth, arching split mustache & spear beard, deep V-collar & curved tube
  arms, 6 signature 2D infographic/map/counter/sunburst modules, VieNeu-TTS 48kHz voiceover,
  -14 LUFS audio mix, and dual-format 16:9 YouTube + 9:16 TikTok/Reels vertical wrapper.
  Use when the user asks to create a historical/explainer video in the "Góc Khám Phá" 2D
  vector style or produce a 9:16 vertical storytelling reel with blurred background, 3-tier
  header, and 2-line bottom subtitles purely from code.
license: MIT
---

# goc-kham-pha-2d — Pure 2D Vector Historical Video Skill

Create complete, deterministic `1920×1080` (16:9 YouTube) AND `1080×1920` (9:16 TikTok/Reels) historical storytelling videos at `30 fps` in **pure HTML5 Canvas 2D / SVG + Playwright + FFmpeg** — zero AI video generation models required.

## Visual Ground Truth (Inspect Before Building)

Always inspect these bundled reference sheets first so character anatomy, espresso ink weight, 6 graphic modules, and 9:16 wrapper layout match 1:1:
- [assets/00_compare_character_1of1.jpg](./assets/00_compare_character_1of1.jpg) — Direct side-by-side comparison of the original character vs. the 1:1 pure Canvas 2D character rig.
- [assets/05_anatomy_closeup_16x9_scenes.jpg](./assets/05_anatomy_closeup_16x9_scenes.jpg) — 12 cropped native 16:9 frames showing characters, armies, counters, battle maps, cutaway diagrams, and sunburst titles.
- [assets/06_motion_and_camera_filmstrip.jpg](./assets/06_motion_and_camera_filmstrip.jpg) — `0.4s` motion filmstrips showing smooth push-ins, count-up tickers, pivot poses, and hard cuts.
- [assets/00_so_sanh_tong_hop_2_video.jpg](./assets/00_so_sanh_tong_hop_2_video.jpg) — Full 9:16 vertical wrapper reference & measured K-Means HEX palettes.

For complete measured specs & prompt rules, read:
- [references/style-bible.md](./references/style-bible.md)
- [references/master-prompt.md](./references/master-prompt.md)

## 1:1 Character Rig Specification (`#36251F` Warm Espresso Ink)

Never use generic round chibi heads or pure `#000000` outlines. Use the bundled rig in [templates/index.html](./templates/index.html) and [templates/test_character_1of1.html](./templates/test_character_1of1.html):
- **Lineart:** Thick uniform warm espresso `#36251F` (`stroke-linecap: round; stroke-linejoin: round`).
- **Head & Face:** Soft shield / tapered oval (`#CE9C68` warm tan skin), subtle right-side cheek shading, optional forehead wrinkle & nasolabial lines for elders.
- **Eyes:** Large winged almond sclera (`#FAF6EE`), upper eyelid crease, honey-brown iris (`#7D5231`), dark pupil, and **2 crisp white catchlights** (large top-left + small bottom-right).
- **Brows, Nose & Mouth:** Thick filled trapezoid brows (`#8C847E`), angular L-shaped nose, speaking lip-sync mouth with upper white teeth strip, arching split mustache + pointed spear chin beard with vertical highlight strands.
- **Body & Arms:** Deep V-collar cream inner tunic (`#E8D5B7`), waist sash belt, soft continuous curved tube arms (hanging or U-hook gripping brush/rod/spear) — no disconnected stick neck.

## 6 Signature 2D Scene Modules

Alternate these across each episode (ASL `4.0–5.2s`, `90%` crisp hard cuts):
1. **Imperial Day + Cloned Army + Big Gold Counter (`0 → 100.000`):** Layered sky/mountains, horizontal cloned 2D soldier rows, flags, animated count-up gold ticker.
2. **Dark Spotlight Technical Cutaway:** Deep `#24182B` background with warm radial spotlight illuminating numbered cross-sections or mechanical diagrams.
3. **2D Tactical Map:** `#9ABDCB` river/sea, `#DDCFAD` parchment land, animated attack arrows, red `X` blocks, tilted white status labels.
4. **Palace / Temple Lantern Night Close-Up:** Dark red pillars `#4E2E2F`, warm radial-glow lanterns `#FFE599`, smooth 2D camera push-in (`1.0 → 1.22`), drifting golden dust.
5. **Golden Sunburst Halo Climax:** Rotating golden rays + expanding soundwave rings + 2-tier gold headline + contrasting cheering vs. terrified crowd.
6. **Warm Dawn Finale + Tear-Off Red Calendar (`900+ NĂM`):** Golden-amber gradient sky, red-top white-body wall calendar badge, tilted crimson ribbon CTA (`BÌNH LUẬN NHÉ!`).

## Mandatory 5-Step Production Pipeline

1. **Script in "Góc Khám Phá" DNA:** Short punchy Vietnamese sentences (`6–14` words), 2nd-person `"BẠN"`, binary antithesis every ~25s, 1 recurring visual metaphor, and a 3-tier finale (fair historical verdict → modern reflection → open-question CTA).
2. **Synthesize Voiceover at Native `48000 Hz`:** Run [scripts/gen_voice.py](./scripts/gen_voice.py) with VieNeu-TTS (`Thiện Minh` preset). **CRITICAL:** Always read `sr = int(getattr(tts, "sample_rate", 48000))` — never hardcode `24000 Hz` or the voice will play at 0.5× speed.
3. **Pre-Render Visual QA (Mandatory):** Run `python scripts/render_kham_pha.py --qa` to inspect all scenes in a high-res contact sheet before full rendering.
4. **Parallel 4-Worker Render & `-14 LUFS` Audio Mix:** Run `python scripts/render_kham_pha.py --render` to render 30fps via 4 parallel Chrome workers, synthesize East Asian BGM + SFX with sidechain ducking (`-14.0 LUFS`, `TP ≤ -1.0 dBTP`), and export `16:9` master.
5. **9:16 Vertical Wrapper & Final Audit:** Automatically wraps the `16:9` master into `1080×1920` (blurred darkened BG + 3-tier Header `[Channel]` / coral-red eyebrow / gold title + `y=594..1202` bordered viewport + `WrapStyle: 0` 2-line white/black-stroke ASS subtitles). Verify with `ffprobe`, `ebur128`, and a 4-frame 9:16 QA strip.
