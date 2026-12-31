import json
import wave
from pathlib import Path
import numpy as np

PROJ = Path(r"D:\AI_VD\Copy style\Kham_Pha\03_Video_LyThuongKiet_GocKhamPha")
OUT_DIR = PROJ / "audio"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SHOTS = [
    {
        "id": "s01",
        "pause_after": 0.55,
        "text": "Mùa xuân năm một nghìn không trăm bảy mươi bảy. Bạn đứng bên bờ Nam sông Như Nguyệt. Trước mặt bạn là mười vạn quân Tống tinh nhuệ, chỉ chờ vượt sông để tiến thẳng vào Thăng Long.",
        "subtitles": [
            "Mùa xuân năm 1077. Bạn đứng bên bờ Nam sông Như Nguyệt.",
            "Trước mặt bạn là 10 vạn quân Tống tinh nhuệ, chỉ chờ vượt sông tiến vào Thăng Long."
        ]
    },
    {
        "id": "s02",
        "pause_after": 0.55,
        "text": "Quân địch đông hơn bạn rất nhiều. Bạn không thể đánh trực diện giữa đồng bằng. Vì vậy, bạn dựng lên một bức tường chắn dài hàng chục cây số: lũy đất cao, hào sâu, và nhiều lớp cọc tre vát nhọn cắm dày đặc dưới mép nước.",
        "subtitles": [
            "Quân địch đông hơn bạn rất nhiều. Bạn không thể đánh trực diện giữa đồng bằng.",
            "Bạn dựng phòng tuyến dài hàng chục cây số: lũy đất cao, hào sâu, và nhiều lớp cọc tre vát nhọn."
        ]
    },
    {
        "id": "s03",
        "pause_after": 0.55,
        "text": "Quân Tống bắc cầu phao, liều mình tràn sang bờ Nam. Nhưng cứ sang tới nơi, họ lại vướng cọc tre và bị quân bạn đẩy ngược xuống dòng sông. Nhiều ngày trôi qua, đại quân mười vạn người vẫn mắc kẹt bên bờ Bắc.",
        "subtitles": [
            "Quân Tống bắc cầu phao, liều mình tràn sang bờ Nam.",
            "Nhưng cứ sang tới nơi, họ lại bị đẩy ngược xuống sông. 10 vạn quân mắc kẹt bên bờ Bắc."
        ]
    },
    {
        "id": "s04",
        "pause_after": 0.55,
        "text": "Nhưng quân bạn cũng đã thấm mệt. Lúc này, bạn biết vũ khí mạnh nhất không còn nằm ở gươm giáo, mà nằm ở lòng người. Đêm ấy, trong ngôi đền cổ ven sông, bạn cho người cất lên bốn câu thơ.",
        "subtitles": [
            "Nhưng quân bạn cũng đã thấm mệt. Bạn biết vũ khí mạnh nhất lúc này là lòng người.",
            "Đêm ấy, trong ngôi đền cổ ven sông, bạn cho người cất lên bốn câu thơ."
        ]
    },
    {
        "id": "s05",
        "pause_after": 0.65,
        "text": "Nam quốc sơn hà Nam đế cư. Tiếng ngâm vang vọng giữa đêm đen, truyền thẳng sang bờ Bắc. Quân bạn nghe thấy thì khí thế bừng bừng. Còn quân Tống thì rúng động, tin rằng thần linh phương Nam đã đứng về phía bạn.",
        "subtitles": [
            "\"Nam quốc sơn hà Nam đế cư.\" Tiếng ngâm vang vọng giữa đêm đen.",
            "Quân bạn khí thế bừng bừng. Còn quân Tống rúng động, đánh mất ý chí chiến đấu."
        ]
    },
    {
        "id": "s06",
        "pause_after": 1.35,
        "text": "Đó là Lý Thường Kiệt. Gươm giáo có thể gỉ sét theo năm tháng, lũy đất rồi cũng hòa vào phù sa. Nhưng hơn chín trăm năm sau, bốn câu thơ ấy vẫn còn nguyên giá trị. Theo bạn, điều gì đã quyết định chiến thắng hôm ấy: chiến lũy, hay lòng người? Bình luận cho mình biết nhé.",
        "subtitles": [
            "Đó là Lý Thường Kiệt. Gươm giáo có thể gỉ sét, lũy đất rồi cũng hòa vào phù sa.",
            "Hơn 900 năm sau, bốn câu thơ ấy vẫn còn nguyên giá trị.",
            "Theo bạn, điều gì quyết định chiến thắng: chiến lũy, hay lòng người? Bình luận nhé!"
        ]
    }
]

def main():
    from vieneu import Vieneu
    tts = Vieneu()
    sr = int(getattr(tts, "sample_rate", 48000))
    voices = tts.list_preset_voices()
    voice_id = None
    for v in voices:
        name = v[0] if isinstance(v, (list, tuple)) else str(v)
        vid = v[1] if isinstance(v, (list, tuple)) and len(v) > 1 else name
        if "thiện minh" in name.lower() or ("thien" in str(vid).lower() and "minh" in str(vid).lower()):
            voice_id = vid
            print(f"Selected voice: {name} ({vid}) @ {sr} Hz")
            break
    voice_data = tts.get_preset_voice(voice_id)

    all_pcm = []
    timings = []
    cur_t = 0.35
    all_pcm.append(np.zeros(int(cur_t * sr), dtype=np.float32))

    for sh in SHOTS:
        audio = np.asarray(tts.infer(text=sh["text"], voice=voice_data), dtype=np.float32).flatten()
        nz = np.where(np.abs(audio) > 0.008)[0]
        if len(nz) > 0:
            audio = audio[max(0, nz[0] - int(0.05 * sr)):min(len(audio), nz[-1] + int(0.08 * sr))]
        dur = len(audio) / sr
        start_t = round(cur_t, 3)
        end_t = round(cur_t + dur, 3)
        seg_end = round(end_t + sh["pause_after"], 3)

        all_pcm.append(audio)
        all_pcm.append(np.zeros(int(sh["pause_after"] * sr), dtype=np.float32))
        timings.append({
            "id": sh["id"],
            "speech_start": start_t,
            "speech_end": end_t,
            "shot_start": round(start_t - (0.35 if sh["id"] == "s01" else 0.0), 3),
            "shot_end": seg_end,
            "duration": round(dur, 3),
            "text": sh["text"],
            "subtitles": sh["subtitles"],
        })
        print(f"  {sh['id']}: {start_t:.2f}s -> {end_t:.2f}s (dur {dur:.2f}s, seg_end {seg_end:.2f}s)")
        cur_t = seg_end

    full = np.concatenate(all_pcm)
    full_path = OUT_DIR / "voice_thien_minh.wav"
    pcm16 = np.clip(full * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(full_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    meta = {
        "voice": voice_id,
        "sample_rate": sr,
        "total_duration": round(len(full) / sr, 3),
        "shots": timings,
    }
    with open(OUT_DIR / "voice_timings.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"DONE VOICE: {full_path} ({meta['total_duration']:.2f}s)")

if __name__ == "__main__":
    main()
