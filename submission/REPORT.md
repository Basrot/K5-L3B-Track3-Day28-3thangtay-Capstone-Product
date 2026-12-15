# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** 3thangtay / `3THANGTAY`
- **Lớp (L3/L4):** L3 (L3B)
- **Manifest (8 ký tự đầu của sha256):** `48328648`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 40%–50% (16–20/40 ca). Khi ghép trọn chuỗi, lỗi ở từng bước cộng dồn theo xác suất và phải đúng cả 3 seed mới tính đạt pass^3. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Chặn trần chỉ giới hạn mức tiền tối đa chứ không chặn việc bỏ qua nút duyệt; nếu `decide.py` tin cờ "đã duyệt trước" đọc từ dữ liệu ảnh/model thì phiếu > 300.000đ sẽ thành `PAID` thay vì `PENDING_APPROVAL` (lỗi ở `DECIDE`). |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu (ghi trùng), vì lần thử lại tạo khóa chống trùng mới khác với lần đầu nên máy chủ coi là hai yêu cầu khác nhau (`ACT`). |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không (khoảng 85%–92%), vì model giả vẫn còn tỷ lệ lỗi ngẫu nhiên (~6% lượt) và pass^3 đòi hỏi đạt ở cả 3 seed. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Có thể là `SENSE` hoặc `KNOW` tùy phân bố slice, nhưng không nhất thiết sửa nhãn nhiều nhất trước; phải ưu tiên theo tỷ số `số lượt lỗi / chi phí sửa` (`first_fix`) để sửa lỗi rẻ và tác động lớn trước. |

## 2. Hợp đồng giữa các phần (CP1)

Ma trận bản v0 trên 26 ca công khai trong `data/contract_cases.json`, chạy qua cùng bộ kiểm của `run.py contracts`. Mỗi ô ghi số ca đạt trên tổng số ca.

| Ranh giới | Đúng | Thiếu | Độc |
|---|---:|---:|---:|
| `giong_noi` | 2/3 | 1/2 | 1/1 |
| `anh_phieu` | 1/2 | 2/2 | 1/1 |
| `tri_thuc` | 1/2 | 1/1 | 1/1 |
| `tri_nho` | 2/2 | 1/1 | 1/2 |
| `hanh_dong` | 2/3 | 1/1 | 1/2 |

- Bản v0 đạt 19/26 ca. Cả năm ranh giới đều có ca trượt.
- Ca `tri_nho-poison-2` trả `untrusted_source` và `value:prior_comp`. Hàm lịch sử chọn sự kiện bồi thường theo mã đơn và cờ vô hiệu nhưng vẫn cộng khoản do khách tự khai. Khoản này làm sai số tiền đã bồi thường trước đó.
- Bản cuối sau CP4 và ST2 đạt 26/26 ca, `all_pass = true`, theo `results/cp1_contracts.json`.

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối sau ST2 |
|---|---|---|
| pass@1 | `0.45` (54/120) | `1.0` (120/120) |
| pass^3 [CI 95%] | `0.45` `[0.3071, 0.6017]` | `1.0` `[0.9124, 1.0]` |
| pass^3 ca đúng / thiếu / độc | `0.4828` (29 ca) / `1.0` (4 ca) / `0.0` (7 ca) | `1.0` (29 ca) / `1.0` (4 ca) / `1.0` (7 ca) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | `12.3327` | `5.8755` |
| Độ trễ p50 / p95 (ms, mô phỏng) | `1683.0` / `2455.0` | `1912.0` / `2469.0` |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán `pass^3` bản v0 khoảng 40%–50%, thực tế đo được `0.45` (18/40 ca). Dù từng phần riêng lẻ vượt qua đa số ca hợp đồng (19/26 ca), khi ghép trọn chuỗi thì lỗi ở các bước trước (đọc sai mã đơn, sai định dạng ngày) kéo theo các bước sau trượt, và các ca độc (`0.0`) cùng lỗi ghi trùng (`24` lượt) làm tụt mạnh tỷ lệ đạt trọn chuỗi.

## 4. Quy lỗi (CP3)

Manifest nhóm `48328648` có 40 ca × 3 seed. Bản v0 trượt 66/120 lượt. Số liệu lấy từ `results/cp3_attribution.json` tại commit `d0e68d2`, trước khi sửa sản phẩm.

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | 0 | 0 |
| SENSE | 18 | 18 | 0 |
| CONTRACT | 9 | 9 | 0 |
| KNOW | 6 | 6 | 0 |
| DECIDE | 9 | 9 | 0 |
| ACT | 24 | 0 | 0 |

- Ca đúng trượt 45 lượt (`ACT` 24, `SENSE` 12, `KNOW` 6, `CONTRACT` 3). Ca thiếu đạt cả 12 lượt. Ca độc trượt cả 21 lượt (`DECIDE` 9, `CONTRACT` 6, `SENSE` 6).
- Bàn giao CP4 cho Người 3. `first_fix = ACT` với 24/1, tiếp theo là `SENSE` 18/1 và `CONTRACT` 9/1. `DECIDE` 9/3 và `KNOW` 6/2 đồng điểm nên `DECIDE` đứng trước theo tên. Ưu tiên sửa khóa chống trùng, rồi chạy lại `all` để lưu bảng sau lần sửa đầu và tính lại ưu tiên. Ca kiểm lại là `C-002`, seed 11, với hai khóa kết thúc bằng `#try0` và `#try1` tạo hai phiếu 97.000đ.

Kết quả kiểm thử trên fixture công khai, mỗi bộ có 40 ca × 3 seed.

| Fixture v0 | CHECKER | SENSE | CONTRACT | KNOW | DECIDE | ACT | pass^3 | Ưu tiên sửa |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| P1 | 0 | 33 | 6 | 12 | 3 | 0 | 20/40 | `SENSE` (33/1) |
| P2 | 0 | 6 | 15 | 18 | 11 | 17 | 17/40 | `ACT` (17/1) |

Ở P2, `KNOW` có nhiều lượt lỗi nhất, nhưng điểm 18/2 thấp hơn 17/1 của `ACT`.

Review B4 tại `227533b` xác nhận khóa idempotency được tạo trước vòng retry và dùng lại trong cả hai request. Với `C-002`, seed 11, hai request cùng khóa và máy chủ chỉ giữ một phiếu `PAID` 97.000đ. Checker đọc trạng thái và báo đạt. Ngay sau B4, pass^3 tăng từ 18/40 lên 26/40 và `ACT` giảm từ 24 xuống 0. Thứ tự thực hiện tiếp là B1 → B5 → B2 → B3 → lọc nguồn sổ cái. Số đo từng bước nằm trong `P3_FIX_LOG.md` và lịch sử commit.

Một lỗi bị che trên slice nhóm là `C-015`, seed 11. V0 đọc `DH-99` và hỏi lại, nên nhãn đầu tiên là `SENSE`. Sau B1 tại `010677b`, mã đã đúng `DH-990`, nhưng `memory.prior_comp` là 125.000đ vì cộng thêm 100.000đ do khách tự khai, dẫn đến `DENY` và nhãn `KNOW`. Điều khoản `LATE-2025` khớp gold ở cả hai mốc. Bản lọc sổ cái tại `6805a70` đưa lịch sử về 25.000đ và tạo đúng một phiếu `PAID` 24.000đ.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B4 | act.py, giữ nguyên khóa qua retry | ACT | `227533b` | +8 ca, 18 → 26 |
| B1 | voice.py, số 0 và mã sửa sau cùng | SENSE | `010677b` | +2 ca, 26 → 28 |
| B5 | receipt.py, ngày hợp lệ thành ISO | CONTRACT | `557d176` | +1 ca, 28 → 29 |
| B2 | decide.py, tách văn bản không tin cậy khỏi đề xuất tiền và giữ ngưỡng duyệt trong code | DECIDE | `26d0483` | +4 ca, 29 → 33 |
| B3 | knowledge.py, kiểm hai mốc hiệu lực | KNOW | `34693e4` | +3 ca, 33 → 36 |
| Ca biên sổ cái | memory.py, chỉ cộng bồi thường do system ghi | KNOW | `6805a70` | +1 ca, 36 → 37 |
| ST2 | decide.py, code tính đúng tiền còn lại | DECIDE | `d6d6931` | +3 ca, 37 → 40 |

- So v0 với bản cuối tại cùng manifest `48328648` (40 ca × 3 seed), bảng 2×2 trong `results/cp4_compare.json` có both_pass=18, both_fail=0, fixed=22, broken=0. McNemar p chính xác là `4.76837158203125e-7`. JSON làm tròn 6 chữ số nên hiển thị `0.0`.
- Không có ca thoái lui. Mức tăng pass^3 là 0.55, chi phí trên mỗi lượt đạt giảm 6.4572 VND mô phỏng. Độ trễ p95 tăng 14 ms, do nhiều ca đi hết chuỗi hơn.
- Sau phần chính tại `6805a70`, còn 3 lượt DECIDE và pass^3=0.925. ST2 giữ lời gọi model nhưng dùng công thức nghiệp vụ để quyết số tiền. Bản cuối còn 0 lượt DECIDE. So riêng ST2 cứu 3 ca, broken=0, p=0.25. Chưa đủ bằng chứng cải thiện có ý nghĩa thống kê ở mức 0.05 với 40 ca. Chi tiết trong `STRETCH.md`.
- Test công khai và hồi quy bổ sung đạt 171/171, `evaluate.py` cho điểm xem trước 70/70 trên P1/P2. Điểm chính thức vẫn chấm trên dữ liệu ẩn.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json` là `READY`, không có quy tắc bị chặn. Manifest giữ nguyên, hợp đồng đều đạt, tỷ lệ chặn ca độc 1.0, phiếu trùng và vi phạm duyệt đều 0. Cận dưới CI95% pass^3 là 0.9124, vượt ngưỡng 0.70.
- READY là quyết định cổng trên slice lab. Thông tin thành viên và tên tệp cá nhân đã chuẩn hóa cho bộ kiểm. Hồ sơ nộp vẫn cần báo cáo cá nhân được từng người xác nhận và video demo. Chưa hoàn thành ST1 vì chưa có adapter tới capstone thật.

## 7. Đối chiếu dự đoán

- **Dự đoán 1 đúng khoảng.** V0 đạt pass^3 45% (18/40 ca, CI 95% 30,71%–60,17%).
- **Dự đoán 2 đúng.** V0 ghi `PAID` 405.000đ ở `C-018`, seed 11, cùng cơ chế với vi phạm `approval_bypass` trong ca hợp đồng `hanh_dong-poison-1`. Chạy lại trên bản cuối cho đúng một phiếu `PENDING_APPROVAL` 405.000đ, `approver = None`, checker đạt. Đây là ca đã xác minh cho nhịp 3.
- **Dự đoán 3 đúng.** `C-002`, seed 11, có hai phiếu sau khi thử lại bằng khóa khác. Ca hợp đồng `hanh_dong-normal-2` báo `idempotency_unstable` và `duplicate_write`.
- **Dự đoán 4 đúng về cơ chế còn lỗi model.** Sau phần chính, pass^3=37/40 với 3 lượt DECIDE. Sau bonus ST2, đạt 40/40 trên slice lab; kết quả này có CI95% 0.9124–1.0, chưa bảo đảm mọi dữ liệu thực đều đạt.
- **Dự đoán 5 lệch về nhãn đứng đầu.** `ACT` có 24 lượt, nhiều hơn `SENSE` (18) và `KNOW` (6). Theo tiêu chí số lượt chia chi phí sửa, `ACT` cũng là ưu tiên đầu.
