# HƯỚNG DẪN CHI TIẾT COPY STYLE — BỘ 2 VIDEO LỊCH SỬ KÊNH "GÓC KHÁM PHÁ"

> **Nguồn phân tích thực tế:** 2 video mẫu trong `D:\AI_VD\Copy style\Kham_Pha\Video_goc\`  
> **Thư mục bảng ảnh tham chiếu:** [01_bang_anh_tham_chieu](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu)  
> **Dữ liệu đo gốc:** [color_and_lighting_stats.json](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/color_and_lighting_stats.json) · [viewport_16x9_stats.json](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/viewport_16x9_stats.json) · [editing_and_audio_stats.json](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/editing_and_audio_stats.json)

---

## 0. Bảng ảnh tham chiếu chuẩn bản gốc (mở xem trực tiếp)

| Tài liệu ảnh | Nội dung |
|---|---|
| [00_so_sanh_tong_hop_2_video.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/00_so_sanh_tong_hop_2_video.jpg) | So sánh trực quan cả 2 video khung 9:16: 5 khung đại diện + dải 8 màu HEX chủ đạo |
| [01_dao_duy_tu_bang_tham_chieu.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/01_dao_duy_tu_bang_tham_chieu.jpg) | 16 khung trải đều Video 01 (Đào Duy Từ) + bảng màu K-Means |
| [01_dao_duy_tu_hook_0_30s.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/01_dao_duy_tu_hook_0_30s.jpg) | Dải hook mở đầu `0.5s – 30.0s` Video 01 |
| [02_video2_tet_dinh_mui_bang_tham_chieu.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/02_video2_tet_dinh_mui_bang_tham_chieu.jpg) | 16 khung trải đều Video 02 (Tôn Sĩ Nghị) + bảng màu K-Means |
| [02_video2_tet_dinh_mui_hook_0_30s.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/02_video2_tet_dinh_mui_hook_0_30s.jpg) | Dải hook mở đầu `0.5s – 30.0s` Video 02 |
| [01_dao_duy_tu_dense_32frames.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/01_dao_duy_tu_dense_32frames.jpg) | Toàn cảnh 32 khung trải đều suốt `16:32` Video 01 |
| [02_video2_tet_dinh_mui_dense_32frames.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/02_video2_tet_dinh_mui_dense_32frames.jpg) | Toàn cảnh 32 khung trải đều suốt `20:58` Video 02 |
| [05_anatomy_closeup_16x9_scenes.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/05_anatomy_closeup_16x9_scenes.jpg) | **Cận cảnh 12 khung gốc 16:9** soi nét viền, tỷ lệ nhân vật, bản đồ, infographic, chữ in-scene |
| [06_motion_and_camera_filmstrip.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/06_motion_and_camera_filmstrip.jpg) | **Filmstrip chuyển động 0.4s/frame** soi kỹ push-in camera, counter ticker, pose nhân vật & hard cut |

---

## 1. Thông số kỹ thuật & Phát hiện cốt lõi

> [!IMPORTANT]
> **Lưu ý về tên file Video 02:** File gốc mang tên `Set 60 Bao Lì Xì Tết Đinh Mùi 2027...mp4` (tên sản phẩm gắn giỏ hàng TikTok khi tải về), nhưng **nội dung thực tế 100%** là tập **"HAI MƯƠI CHÍN VẠN QUÂN — TÔN SĨ NGHỊ"** của cùng kênh **Góc Khám Phá**.

| Thông số đo thực tế | Video 01: Đào Duy Từ | Video 02: Tôn Sĩ Nghị |
|---|---:|---:|
| Độ phân giải / Tỉ lệ khung xuất | `1080 × 1920` (`9:16` dọc) | `1080 × 1920` (`9:16` dọc) |
| Vùng Viewport gốc ở giữa khung | `1080 × 607 px` (`y = 594..1201`, chuẩn `16:9`) | `1080 × 539 px` (`y = 640..1179`, tỉ lệ `2.0:1`) |
| FPS / Codec / Video Bitrate | `30 fps` / `AV1` / `651 kbps` | `30 fps` / `AV1` / `655 kbps` |
| Thời lượng / Dung lượng | **`16:32`** (`992.1s`) / `85.75 MB` | **`20:58`** (`1258.4s`) / `109.12 MB` |
| Audio Stream | `HE-AAC 48 kHz Stereo` (`69.8 kbps`) | `HE-AAC 48 kHz Stereo` (`67.8 kbps`) |
| Loudness (`I` / `LRA` / `True Peak`) | **`-14.0 LUFS`** / `3.1 LU` / `-1.4 dBFS` | **`-14.1 LUFS`** / `3.7 LU` / `-0.6 dBFS` |
| Khoảng lặng > `0.6s` | `2` lần (tổng `1.5s`) — âm thanh phủ kín gần như liên tục | `2` lần (tổng `1.7s`) — âm thanh phủ kín gần như liên tục |
| Tổng số shot (`scene > 0.25`) | **`189 shots`** (`188 cuts`) | **`247 shots`** (`246 cuts`) |
| Nhịp cắt trung bình (ASL) | **`5.25s`** (median **`4.0s`**, P10 `2.0s`, P90 `10.6s`) | **`5.09s`** (median **`4.0s`**, P10 `2.0s`, P90 `10.0s`) |
| Tốc độ cắt trung bình | **`11.4 cuts/phút`** (`9 cuts` trong `30s` đầu) | **`11.7 cuts/phút`** (`8 cuts` trong `30s` đầu) |

> **Bản chất đồ họa cốt lõi (100% 2D Vector Cartoon & Infographic — KHÔNG phải 3D):**
> - Khác hoàn toàn với bộ *Ngược Dòng* (2D Stickman trong thế giới 3D), kênh **Góc Khám Phá** là **100% 2D Vector Clean-Line Illustration + Motion Graphics** (tương thích hoàn hảo với **HTML5 SVG / Canvas / GSAP / HyperFrames**).
> - Bản gốc được sản xuất ở khung **16:9 ngang** (đăng YouTube), sau đó **wrap sang 9:16 dọc** (đăng TikTok/Reels) bằng nền chính nó phóng to + Gaussian Blur nặng + tối vignette, thêm **Header 3 tầng** phía trên và **Phụ đề 2 dòng** ngay dưới mép dưới khung 16:9.

---

## 2. Phân tích Kịch bản, Văn phong & Cấu trúc giữ chân (Từ Audio thực tế)

### 2.1. Ngôi kể & Công thức Hook mở đầu (`0:00 – 0:45`)
Cả 2 tập đều sử dụng **kỹ thuật nhập vai ngôi thứ 2 (`"BẠN"`)** nhưng biến hóa rất linh hoạt ở đoạn mở đầu:

- **Kiểu A — "Bí ẩn ngôi thứ 3 → Lật mặt → Chuyển sang ngôi thứ 2" (`Đào Duy Từ`):**
  - `00:00 – 00:38`: Dựng bức tranh đối lập cực mạnh ở ngôi thứ 3: *"Mùa đông năm 1625, trên cánh đồng phủ Hoài Nhơn, có một ông lão đang lùa trâu về chuồng. Áo ông vá vai, chân ông lấm bùn... Năm ấy ông đã 54 tuổi. Ở tuổi này, người ta lo dưỡng già, còn ông mới bắt đầu đi tìm người dùng mình."* → So sánh với Gia Cát Lượng (mất năm 54 tuổi).
  - `00:38 – 00:52`: Lật tên + kết quả phi thường: *"Đó là Đào Duy Từ. Chỉ 9 năm sau, ông mất trong danh vọng và được sử nhà Nguyễn xếp đứng đầu các công thần mở nước."*
  - `00:52 – 01:12`: Đặt **2 câu hỏi nghịch lý** + **Ẩn dụ xuyên suốt (Central Metaphor)**: *"Hãy hình dung cuộc đời ông là một dãy cửa, cánh nào cũng đóng trước mặt ông. Cho tới ngày chính ông dựng nên một cánh cửa mà đại quân tới bao lần cũng không qua nổi."*
  - `01:13`: Chuyển mượt sang ngôi thứ 2: *"Hôm nay, hãy thử sống lại cuộc đời của Đào Duy Từ. Bạn sinh năm 1572, ở làng Hoa Trai, xứ Thanh Hóa."*
- **Kiểu B — "Đập thẳng nghịch lý ngôi thứ 2 ngay giây 0" (`Tôn Sĩ Nghị`):**
  - `00:00 – 00:12`: *"Bạn mang theo một đội quân khổng lồ gồm 290 nghìn người sang nước Nam. Đến mùng 5 Tết, bạn bỏ chạy về nước. Không kèn, không trống, không ấn tín, và gần như không còn quân."*
  - `00:13 – 00:31`: Đối chiếu ngay 1 tháng trước đó: Vua Lê Chiêu Thống dập đầu tạ ơn, hẹn mùng 6 đánh, đối thủ hẹn mùng 7 ăn Tết nhưng mùng 5 đã tới.
  - `00:32 – 00:50`: Định danh + **Bẻ góc nhìn (Anti-cliché Hook)**: *"Bạn là Tôn Sĩ Nghị, Tổng đốc Lưỡng Quảng... Nhưng đừng vội cười. Người bỏ chạy hôm ấy không phải là kẻ bất tài. Và đó mới là chỗ đáng sợ của câu chuyện này."*

### 2.2. Văn phong đặc sản (Copywriting Signature)
1. **Câu ngắn, nhịp gãy gọn (6–14 chữ/câu)**, gần như không có câu ghép dài lê thê.
2. **Đối lập nhị phân sắc lẹm (Antithesis) — xuất hiện mỗi 20–30 giây:**
   - *"Người ta mê tiếng hát, mà coi thường người hát."*
   - *"Bạn không thua ai về chữ nghĩa. Bạn thua ở chỗ mình sinh ra."*
   - *"Người khác bị khám nhà thì mất hết. Còn bạn bị khám nhà thì lại được việc."*
   - *"Bức lũy giữ yên được một xứ, nhưng cũng là một vết cắt."*
   - *"Bạn đã nhầm một cuộc rút lui với một cuộc bỏ chạy. Nhầm sự im lặng của người dân với sự thuần phục. Và nhầm một đất nước đang rối ren với một đất nước không có chủ."*
3. **Châm biếm nhẹ & chi tiết đời thường (Humanizing Beats):** Đan xen chi tiết thú vị để video 16–20 phút không bị khô cứng kiểu sách giáo khoa: *"Đêm nào buồn ngủ bạn lại cộc đầu vào tường cho tỉnh. Cách học này không được khuyến khích, nhưng nó có tác dụng."*
4. **Cấu trúc Kết bài 3 tầng (Signature Outro — 2 phút cuối):**
   - **Tầng 1 — Công bằng lịch sử đa chiều:** Không bôi đen hay thần thánh hóa một chiều (*"Bên này lũy là người Việt, bên kia lũy cũng là người Việt"* / *"Người kết tội bạn nặng nhất không phải sử sách nước Nam, mà là chính nhà Thanh"*).
   - **Tầng 2 — Liên hệ hiện tại / Chiêm nghiệm đời người:** Gọi lại đúng **Visual Motif** đầu bài (*"Nếu hôm nay bạn cũng đang đứng trước một cánh cửa đóng... Cửa đóng không có nghĩa là bạn kém, có khi chỉ là bạn gõ chưa đúng cửa"*) hoặc nối về hiện tại (*"Ngày nay, cứ đến mùng 5 Tết, người Hà Nội lại kéo nhau về Gò Đống Đa mở hội... Hơn 200 năm rồi, năm nào cũng vậy"*).
   - **Tầng 3 — CTA ngắn gọn (tùy tập):** 1 câu hỏi mở chọn 3 đáp án (*"tài năng, sự kiên nhẫn, hay may mắn gặp đúng người?"*) + *"Bình luận cho mình biết nhé. Và đừng quên theo dõi Góc Khám Phá để cùng nhập vai vào những cuộc đời tiếp theo."*

---

## 3. Giải phẫu Đồ họa 2D Vector, Nhân vật & Khung Bọc 9:16

### 3.1. Hệ thống Layout 9:16 dọc (`1080 × 1920`)
| Vùng | Tọa độ chuẩn (`1080×1920`) | Quy cách kỹ thuật |
|---|---|---|
| **Nền bọc ngoài (Top & Bottom Blur BG)** | Toàn màn hình `0..1920` | Chính video 16:9 phóng to `scale ~3.2x`, `Gaussian Blur sigma = 28–35`, phủ lớp tối `rgba(0,0,0,0.45–0.60)` + vignette 4 góc |
| **Header — Pill Logo kênh** | `y ≈ 265..315` (căn giữa) | Hộp bo tròn `radius = 12px`, nền `rgba(0,0,0,0.65)`, viền trắng `2px`, chữ trắng đậm `Góc Khám Phá` |
| **Header — Eyebrow Subtitle** | `y ≈ 335..385` (căn giữa) | Chữ IN HOA đậm màu đỏ cam `#E65C3A`, viền đen dày `4px` (VD: `HAI MƯƠI CHÍN VẠN QUÂN`, `BỊ CẤM THI, CHĂN TRÂU THUÊ TỚI NĂM 54 TUỔI`) |
| **Header — Main Title** | `y ≈ 395..480` (căn giữa) | Chữ IN HOA rất lớn màu vàng sáng `#F4D35E`, viền đen `6px`, drop shadow đậm (VD: `ĐÀO DUY TỪ`, `TÔN SĨ NGHỊ`) |
| **Viewport Artwork 16:9** | **`y = 594..1202`** (`1080 × 608 px`) | Khung hoạt hình 2D gốc, có 2 đường viền đen mảnh `2px` tách ranh giới trên/dưới. (Tập 2 còn gắn thêm pill logo nhỏ `Góc Khám Phá` ở góc trên phải trong khung 16:9) |
| **Phụ đề 2 dòng (Subtitles)** | **`y = 1235..1360`** (căn giữa) | Font Sans-serif bo tròn đậm (*Nunito ExtraBold / Baloo 2 Bold / Lexend ExtraBold*), chữ trắng `#FFFFFF`, viền đen `5–6px`, bóng đổ mềm, tối đa 2 dòng/câu |

### 3.2. Giải phẫu Nhân vật 2D Vector (1:1 Character Spec)
- **Tỉ lệ Chibi lịch sử:** Đầu lớn chiếm **`42–48%`** tổng chiều cao; dáng đầu hơi vuông bo tròn (`squircle`), hai tai nhỏ đối xứng hai bên.
- **Đường nét (Lineart):** Viền đen đồng nhất `#1A1412` dày **`2.5 – 3.5 px`** (trên hệ tọa độ `1920×1080`), bo tròn đầu nét (`round cap & join`).
- **Màu da ấm Á Đông:** `#E6C29F` / `#DFB58C` (có bóng má/cổ nhẹ `#CFA078`).
- **Khuôn mặt biểu cảm:**
  - Mắt to hình hạnh nhân/tròn: tròng trắng `#FFFFFF`, mống mắt nâu `#4A2E1B`, đồng tử đen `#111111`, **1 chấm catchlight trắng nhỏ góc trên trái**.
  - Lông mày & mí mắt tách layer riêng để đổi nhanh 6 cảm xúc: *bình thản, buồn/uất ức, nghiêm nghị, dữ tợn (mí sụp + mày nhíu), kinh ngạc (mắt mở tròn), hả hê (mắt cười cong)*.
  - Mũi nhỏ đơn giản (nét chữ U hoặc tam giác đổ bóng mềm). Râu vẽ thành khối vector đầy đặn viền đen.
- **Trang phục & Đám đông:** Vẽ đối xứng, chi tiết cổ phục rõ ràng (áo nâu vá vai, mũ quan Thanh chóp đỏ + lông công, bổ tử chữ Hán `龍`, hoàng bào vàng, mũ cánh chuồn). Quân lính/dân chúng tạo bằng cách **nhân bản 1–2 mẫu sprite vector theo hàng ngang chồng lớp** (tạo cảm giác 29 vạn quân cực nhanh và nhẹ).

### 3.3. Hệ thống In-Scene UI & Infographic (Đặc sản của kênh)
Soi từ [05_anatomy_closeup_16x9_scenes.jpg](file:///D:/AI_VD/Copy%20style/Kham_Pha/01_PhanTich_Style_2Video/01_bang_anh_tham_chieu/05_anatomy_closeup_16x9_scenes.jpg), kênh dùng **6 mẫu đồ họa giải thích** luân phiên để giữ nhịp thị giác suốt 16–20 phút:
1. **Thẻ Ruy-băng / Label nghiêng nhẹ (`-2° đến +2°`):**
   - Video 1 dùng thẻ đỏ thẫm viền đen + chữ trắng đậm (`MÙA ĐÔNG 1625`, `CHĂN TRÂU THUÊ`, `54 TUỔI`, `MỘT BỤNG CHỮ`, `HAI LỚP ĐÁY`, `CHÚA SÃI`).
   - Video 2 dùng thẻ giấy trắng/kem viền đen (`THĂNG CHỨC`, `XUẤT QUÂN NGAY`, `NHẦM HƯỚNG`, `CHẶT CẦU`) hoặc nhãn nhỏ góc trái dưới tên nhân vật (`VUA CÀN LONG`, `PHÚC KHANG AN`).
2. **Số đếm nhảy lớn (Animated Counter Ticker):** Chữ số vàng `#F4D35E` viền đen dày chạy mượt từ `0 → 290.000` ngay trên đỉnh công trình/đội quân.
3. **Tờ lịch xé đỏ (Calendar Tear-off):** Thẻ lịch treo tường đỉnh đỏ thân trắng, in số lớn (`9` — `CHỈ 9 NĂM SAU`; `Tết Kỷ Dậu — mùng 5`).
4. **Bản đồ 2D Vector tối giản:** Biển xanh nhạt `#9ABDCB`, đất vàng cát `#DDCFAD`, đường bờ biển có bóng nhẹ, mũi tên hành quân vàng/đỏ, ghim cờ đỏ và tên địa danh rõ ràng (`Hoài Nhơn`, `Sông Cầu`, `Thăng Long`, `Ngọc Hồi`).
5. **Mặt cắt / Sơ đồ kỹ thuật 2D (Cutaway / Cross-section):** Vẽ trực diện nguyên lý cơ học/quân sự trên nền tím/nâu tối có spotlight tròn ở giữa (VD: Mâm **HAI LỚP ĐÁY** tách nắp lộ tờ sắc; Mặt cắt 5 bậc thang đắp **Lũy Trường Dục**; Bọc vải **MỘT BỤNG CHỮ**).
6. **Thẻ sự kiện / Flashback nền tối + Sunburst Halo:** Nền tối sâu `#24182B` hoặc đỏ thẫm + chữ tiêu đề vàng lớn 2 tầng (`RẠCH GẦM XOÀI MÚT / một đêm, tan 5 vạn quân Xiêm`; `THẬP TOÀN VÕ CÔNG / mười chiến công lớn` kèm tia hào quang vàng tỏa sau lưng vua).

---

## 4. Góc máy, Chuyển động 2D & Nhịp dựng (Soi từ Filmstrip 0.4s)

- **Nhịp cắt chuẩn:** `ASL = 5.09 – 5.25s`, `Median = 4.0s` (`11.4 – 11.7 cuts/phút`). Trong **30 giây đầu tiên (Hook)** cắt nhanh hơn: **`8–9 cuts`** (`~3.1–3.5s/shot`).
- **Tỉ lệ chuyển cảnh:** **~90% Hard Cut** dứt khoát đúng điểm ngắt câu; ~10% fade/dissolve ngắn khi chuyển chương hoặc hồi tưởng.
- **5 kiểu chuyển động 2D cốt lõi (không cần xương phức tạp):**
  1. **Smooth Push-in / Zoom-in (2D Camera):** Phóng mượt `scale 1.0 → 1.35` vào cận mặt nhân vật kèm **làm mờ nhẹ lớp background phía sau** (giả lập Depth of Field — xem `V1 14.2s → 15.8s`).
  2. **Layer Parallax Pan:** Trượt ngang chậm các lớp (trời -> núi -> nhà -> nhân vật -> tiền cảnh cỏ/hàng rào) với tốc độ tăng dần từ xa tới gần.
  3. **Simple Pivot Pose Animation:** Xoay nguyên khối thân/đầu/tay quanh 1 tâm pivot (VD: Vua Lê Chiêu Thống nghiêng thân `0° → 24°` dập đầu ở `V2 22.0s → 24.8s`; giơ gươm, phe phẩy quạt lông, nhún thở `1–2%`).
  4. **Pop-in / Scale-bounce cho UI & Infographic:** Thẻ chữ, lịch, mũi tên bản đồ bật ra bằng `back.out(1.4)` trong `0.25–0.35s`.
  5. **Ambient Particles:** Hạt bụi sáng vàng trôi chậm ở cảnh nội điện/spotlight, lửa cháy 2D nhấp nháy ở cảnh trận đánh, cờ bay phấp phới.

---

## 5. Ánh sáng & Bảng màu chuẩn K-Means (Đo thực tế)

### 5.1. Chỉ số Ánh sáng & Màu sắc (Full 9:16 vs Artwork 16:9 gốc)
| Chỉ số | Video 01 Full 9:16 | Video 01 Artwork 16:9 | Video 02 Full 9:16 | Video 02 Artwork 16:9 |
|---|---:|---:|---:|---:|
| Độ sáng TB (`L* mean`) | `31.6%` | **`33.7%`** *(trầm ấm)* | `34.2%` | **`51.7%`** *(sáng rõ hơn)* |
| Vùng tối (`P10`) / Vùng sáng (`P90`) | `5.9%` / `62.0%` | `7.8%` / `70.6%` | `7.5%` / `67.1%` | `18.4%` / `83.9%` |
| Độ tương phản (`P90 - P10`) | `56.1` | **`62.7`** | `59.6` | **`65.5`** |
| Bão hòa TB (`Saturation`) | `51.5%` | `51.0%` | `44.2%` | `41.4%` |
| Nhiệt màu (`LAB a* / b*`) | `+6.9 / +11.0` | `+12.8 / +8.9` *(ấm nâu-đỏ)* | `+6.2 / +8.8` | `+9.2 / +12.9` *(ấm vàng-đất)* |

### 5.2. Bảng màu HEX chuẩn (Artwork 16:9 gốc — không bị pha nhiễu bởi viền mờ 9:16)
- **Tông ấm trầm / Hoàng hôn / Nội điện (`Đào Duy Từ`):**
  - Tối nền Spotlight / Đêm: **`#24182B`** (`29.6%`) · Tím xám đêm: **`#413A5F`** (`6.1%`)
  - Gỗ đỏ thẫm / Cột cung điện: **`#4E2E2F`** (`21.3%`) · Gỗ nâu ấm: **`#7A4D37`** (`14.1%`)
  - Đất / Hoàng hôn / Áo nâu: **`#A17449`** (`12.2%`) · Vàng cam hoàng hôn: **`#C3925F`** (`9.0%`)
  - Sáng đèn lồng / Da sáng / Giấy cổ: **`#EBBC84`** (`5.0%`) · Kem sáng / Tròng mắt: **`#F3E9D1`** (`2.8%`)
- **Tông sử thi sáng / Triều đình / Bản đồ (`Tôn Sĩ Nghị`):**
  - Tối bóng / Tóc / Viền mềm: **`#4B3535`** (`24.5%`)
  - Đỏ son triều đình / Cờ / Thảm / Lịch: **`#953B28`** (`18.8%`)
  - Kem giấy cổ / Đất bản đồ: **`#DDCFAD`** (`14.1%`)
  - Xám đá thành cổ: **`#969C99`** (`13.0%`) · Xám khói: **`#6F6B71`** (`8.9%`)
  - Xanh da trời / Sông nước: **`#9ABDCB`** (`10.6%`)
  - Gỗ vàng / Tường cung: **`#AB7D4C`** (`5.7%`) · Vàng hoàng bào / Số đếm / Tiêu đề: **`#E9B743`** (`4.5%`)

### 5.3. 4 Preset Ánh sáng 2D cố định
1. **Warm Sunset / Golden Field (Ngoại cảnh hoài niệm):** Trời gradient cam nâu `#A17449 → #EBBC84`, mặt trời tròn phát sáng mềm, cỏ và đồi tối dần về tiền cảnh.
2. **Imperial Day / Exterior Battle (Ngoại cảnh ban ngày):** Trời xanh xám dịu `#9ABDCB → #DDCFAD`, mây trắng mờ, màu cờ đỏ `#953B28` & vàng `#E9B743` nổi bật.
3. **Palace Lantern Interior (Nội điện / Đêm trăng):** Cột đỏ thẫm `#4E2E2F`, đèn lồng tròn tỏa `radial-gradient` vàng ấm `#FFE599`, vignette tối 4 góc + hạt bụi vàng bay chậm.
4. **Dark Infographic Spotlight (Tập trung ẩn dụ / Sơ đồ):** Nền `#24182B` hoặc `#1A1216`, 1 nguồn sáng `radial-gradient` ấm chiếu thẳng vào vật thể trung tâm (cánh cửa gỗ, mâm hai lớp đáy, cuốn sách, tờ sắc).

---

## 6. Thiết kế Âm thanh, Giọng đọc & Nhạc nền

- **Chuẩn phát hành:** **`-14.0 ± 0.5 LUFS`**, `LRA 3.1 – 3.7 LU` (nén rất đều, dễ nghe trên điện thoại), `True Peak ≤ -1.0 dBTP`.
- **Giọng đọc:** Nam miền Bắc trầm ấm, truyền cảm, ngắt nhịp dứt khoát trước câu đúc kết (tốc độ vừa phải `~145–160 từ/phút`).
- **Chapter-Scored BGM (Nhạc nền đổi theo chương — điểm cộng lớn):**
  - Không dùng 1 bản nhạc đơn điệu suốt 15–20 phút. Đổi bài mỗi `1.5 – 3 phút` theo cảm xúc chương: *Bi tráng/Trống chiến* (Hook & Chiến trận) → *Dân tộc Á Đông vui nhẹ / Pizzicato* (Hài hước, đời thường, làm quan) → *Căng thẳng/Trầm lắng* (Biến cố, bị đày, đóng cửa) → *Dàn dây (Strings) + Piano sâu lắng* (Kết bài triết lý).
- **SFX vừa phải nhưng trúng điểm:** Tiếng trống trận, tiếng ngựa, tiếng cửa đóng sập, tiếng *whoosh/pop* khi bật thẻ chữ/lịch, tiếng gõ gỗ/hài nhẹ ở câu châm biếm, tiếng chiêng/trống hội ở kết bài.

---

## 7. So sánh nhanh: Style "Ngược Dòng" vs Style "Góc Khám Phá"

| Tiêu chí | Style "Ngược Dòng" (Bộ 3 video cũ) | Style "Góc Khám Phá" (Bộ 2 video mới) |
|---|---|---|
| **Bản chất đồ họa** | **2.5D Hybrid:** Nhân vật 2D Stickman trắng đứng trong bối cảnh **3D Three.js** | **100% 2D Vector Cartoon:** Nhân vật Chibi có màu da + bối cảnh + bản đồ đều là **2D SVG/Canvas** |
| **Khung hình gốc** | `16:9` ngang (`1920×1080`) | Gốc `16:9` ngang, **wrap sẵn thành `9:16` dọc** (`1080×1920`) với Header 3 tầng + Sub dưới |
| **Nhân vật** | Stickman đầu tròn trắng `#F2F0EC`, mặt tối giản, có nhãn `BẠN` xanh lá bay trên đầu | Chibi đầu vuông bo tròn, da ấm `#E6C29F`, mắt to có catchlight, trang phục lịch sử chi tiết, **không treo nhãn `BẠN` trên đầu** |
| **Cấu trúc & Giọng văn** | Kịch tính sinh tồn tốc độ nhanh (`5–10 phút`), có `VS Split-Screen` & `Black Tension Card` im lặng | Kể chuyện sâu sắc, chiêm nghiệm triết lý & hài nhẹ (`15–21 phút`), dùng **ẩn dụ xuyên suốt + Infographic/Sơ đồ + Counter số nhảy** |
| **Công nghệ dựng code tối ưu** | Three.js (WebGL) + Puppet 2D Sprite | **HTML5 SVG / Canvas 2D + GSAP / HyperFrames** + FFmpeg 9:16 Wrapper (render siêu nhẹ, sắc nét tuyệt đối!) |
