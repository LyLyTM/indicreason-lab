# indicreason-lab

Kiểm chứng số học chính xác các con số headline của arXiv:2612.45210
*Does Reasoning Improve Multilingual Factual Accuracy in LLMs? Evidence
from Indic Languages* (Raviraj Joshi; nộp 28/12/2026).

**Phạm vi trung thực:** chỉ đọc abstract, không tái lập nghiên cứu gốc.
Abstract báo cáo: IndicQuest-v2 gồm 3.471 câu hỏi song song tiếng Anh +
19 ngôn ngữ Indic; 18 model (open-weight và closed-source); độ chính xác
Indic cao nhất: Gemini 3.8 Flash 85,0%, GPT-6 Luna 77,7% (closed-source),
NemoChonk Flash 75,9%, Kimi K3 75,4% (open-weight); ba tầng ngôn ngữ theo
độ chính xác không-reasoning; reasoning tăng trung bình +15,7 điểm ở Indic
so với +6,4 điểm ở tiếng Anh, khoảng cách Anh–Indic trung bình giảm
18,7 → 9,4 điểm, gain lớn nhất ở tầng thấp nhất. Abstract không nêu: điểm
85,0% là có hay không reasoning, điểm từng ngôn ngữ/tầng, kích thước tầng,
số model trong so sánh within-model, CI, chi phí token của reasoning.

## Phát hiện chính

1. **Census:** 3.471 × 20 = 69.420 cặp câu–ngôn ngữ (65.949 Indic); 18
   model trả lời hết là 1.249.560 lượt, cả hai chế độ reasoning/không là
   2.499.120 lượt — abstract không nói mọi model có chạy cả hai chế độ.
2. **Nhất quán nội bộ chính xác:** 15,7 − 6,4 = 9,3 = 18,7 − 9,4. Gain
   Indic gấp 157/64 ≈ 2,45× gain tiếng Anh; khoảng cách còn lại
   94/187 ≈ 50,27% ban đầu — "giảm một nửa" đúng theo nghĩa đen.
3. **Khoảng cách leader:** 7,3 / 1,8 / 0,5 điểm giữa bốn model nêu tên,
   span 9,6 điểm; tỉ lệ lỗi 15,0% vs 24,6% gấp 1,64×, odds ratio
   đầu–cuối ≈ 1,85, cặp open-weight chỉ ≈ 1,03.
4. **Đơn vị độc lập quyết định độ chắc:** SE tại 85% là 0,14 điểm nếu
   tính 65.949 mục Indic độc lập, 0,61 điểm nếu cụm theo 3.471 câu gốc
   (19 bản dịch của cùng một câu không độc lập), và 8,19 điểm nếu cụm
   theo 19 ngôn ngữ. Abstract không cho dữ liệu để chọn.
5. **Chênh 0,5 điểm open-weight không quyết được ý nghĩa:** từ hai biên
   75,9/75,4% trên 65.949 mục, McNemar z ∈ [1,84; 18,16] tuỳ mức chồng
   lấp lỗi; cụm theo câu gốc thì cận dưới sụp dưới 0,5. Ngược lại chênh
   7,3 điểm của leader vẫn z > 5 ngay cả khi cụm theo câu — quyết định
   được từ abstract.
6. **Chặn trung bình từ đại số khoảng cách:** E0 − I0 = 18,7 và
   E1 = E0 + 6,4 ≤ 100 suy ra trung bình Indic không-reasoning
   I0 ≤ 74,9% và có-reasoning I1 ≤ 90,6%. Leader 85,0% nằm dưới trần
   trung bình đó, nhưng abstract không nói 85,0% thuộc chế độ nào; nếu
   là có-reasoning và áp gain trung bình kiểu đồ chơi, mức
   không-reasoning hàm ý là 69,3%.
7. **Tầng và đồ chơi đóng khoảng cách:** 19 ngôn ngữ chia 3 tầng chỉ bảo
   đảm một tầng ≥7 và một tầng ≤6 ngôn ngữ, cỡ tầng thật không suy ra
   được. Đồ chơi tuyến tính: xoá nốt 9,4 điểm còn lại cần thêm
   ≈1,01× mức gain chênh lệch hiện tại — nhưng trần I1 ≤ 90,6% cho thấy
   ngoại suy tuyến tính sẽ chạm trần trước khi khoảng cách về 0 ở phía
   tiếng Anh còn tăng.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, số học `Fraction` chính xác ở mọi chỗ đầu vào là số
nguyên/phần trăm.

## English summary

Exact-arithmetic checks on the headline numbers of arXiv:2612.45210
(abstract only; no reproduction). The reasoning gains are internally
consistent to the digit (15.7 − 6.4 = 18.7 − 9.4 = 9.3), the gap halves to
50.27% of its start, and the leader's 7.3-point margin is decisive under
any error overlap even clustered by the 3,471 source questions — while
the 0.5-point open-weight margin has McNemar z anywhere in [1.84, 18.16]
from the abstract alone. Gap algebra bounds mean Indic accuracy at
≤74.9% without reasoning and ≤90.6% with it.

## Giấy phép

MIT — xem `LICENSE`.
