# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: 3thangtay
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): 3THANGTAY

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Thiều Thế Ngọc | 2202603788 | P1 + P3 | Kiểm thử và phân tích lỗi |
| Trần Trọng Đức Tài | 2202603732 | P2 + P5 | Đo lường, điều phối và nộp bài |
| Nguyễn Gia Nam | 2202603761 | P4 | Sửa sản phẩm và chạy demo |

Cột MSHV dùng dạng chỉ gồm chữ số, theo cách chuẩn hóa của lệnh `run.py slice` (bỏ ký tự không phải chữ số). Tên tệp trong `submission/INDIVIDUAL/` dùng cùng mã này để `submit-check` tìm đúng hồ sơ. MSHV gốc `2A202603788`, `2A202603732`, `2A202603761` được giữ trong nội dung báo cáo cá nhân tương ứng. Các số thứ tự bên dưới theo thứ tự dòng trong bảng.

## Phần chính

### Người 1 · Kiểm thử và phân tích lỗi

- [ ] **CP1** — Viết `check_contract` và `contract_matrix` trong [contracts.py](starter/contracts.py). Kiểm tra 5 ranh giới với ca đúng, thiếu và độc. Ghi các vi phạm của bản v0.
- [ ] **CP3** — Viết [attribution.py](starter/attribution.py). Xác định phần hỏng đầu tiên mỗi lượt, lập bảng nhãn và đề xuất thứ tự sửa theo số lỗi và chi phí. Bàn giao bảng cho Người 3.
- [ ] **CP4** — Đọc từng thay đổi trước khi Người 3 commit. Ghi lại bảng nhãn sau lần sửa đầu và bản cuối, chỉ ra lỗi trước đó bị che.
- [ ] Viết mục 2, 4, 7 của `submission/REPORT.md`. Dẫn nhịp 3 với một ca bị chặn từ dữ liệu nhóm.

### Người 2 · Đo lường và điều phối

- [ ] **CP0** — Chốt mã nhóm, tạo `TEAM.txt`, chạy `gen-data`, `init-report` và `preflight` qua `python run.py`. Tổng hợp 5 dự đoán của nhóm trước lần chạy `all` đầu tiên.
- [ ] **CP2** — Viết [full_chain.py](starter/full_chain.py). Đo 40 ca × 3 seed, báo cáo pass@1, pass^3, khoảng tin cậy Wilson 95%, chi phí và độ trễ p50/p95.
- [ ] **CP4** — Viết [compare.py](starter/compare.py). So sánh trên cùng manifest, báo số ca cải thiện, số ca thoái lui và p-value McNemar.
- [ ] **CP5** — Viết [readiness.py](starter/readiness.py) theo [G0–G7](docs/READINESS_GATE.md). Hoàn tất `submission/READINESS.md` với ít nhất 3 giới hạn, kế hoạch rollback và quyết định khớp kết quả chạy.
- [ ] Viết mục 1, 3, 6 của báo cáo. Dẫn nhịp 4–5 về số liệu, giới hạn và bước tiếp. Tổng hợp code, quản lý hai tag và kiểm tra bài nộp.

### Người 3 · Sản phẩm và demo

- [ ] **Trước CP4** — Đọc [luật nghiệp vụ](docs/BUSINESS_RULES.md), rà soát 6 module trong [product/](product/) và chuẩn bị ca biên. Giữ nguyên bản v0 đến khi có tag quy lỗi.
- [ ] **CP4** — Sửa B1–B5 theo bảng ưu tiên. Kiểm tra mã đơn có số 0, ca độc, điều khoản mới, mất mạng sau khi ghi và ngày dạng `dd-mm-yyyy`.
- [ ] Mỗi lỗi một commit. Chạy `python run.py all` sau từng lần sửa, ghi số ca cứu được và mã commit vào mục 5 của báo cáo. Phối hợp Người 2 kiểm tra phiếu trùng và phê duyệt.
- [ ] Viết `submission/DEMO_SCRIPT.md`, dẫn nhịp 1–2 về vấn đề và ca chạy live. Quay video dự phòng nhịp 2–3 cùng Người 1, tối đa 6 phút, thêm link vào kịch bản.

## Bonus nhóm · Tối đa +10

Chỉ bắt đầu khi CP1–CP5 đã đạt. Ưu tiên ST2 nếu thời gian hạn chế. Người 2 tổng hợp bằng chứng vào `submission/STRETCH.md` theo [đề bonus](docs/STRETCH.md).

| Phần | Người 1 | Người 2 | Người 3 |
| --- | --- | --- | --- |
| **ST2 (+4)** | Kiểm tra bảng nhãn sau sửa còn 0 lỗi DECIDE. | Lưu mốc sau B1–B5 **trước ST2**. So sánh mốc này với bản ST2 bằng McNemar và `cost_per_solved_vnd`. | Sửa `product/decide.py` để code tính tiền từ điều khoản và lịch sử. Giữ lời gọi model để diễn giải. Giải thích lựa chọn này. |
| **ST1 (+6)** | Viết `stretch/contract_cases.json` với ít nhất 9 ca trên 3 ranh giới thật, mỗi ranh giới đủ đúng, thiếu, độc. Lấy ca độc từ kênh thật. | Chạy kiểm thử cùng Người 1, xuất ma trận `results/stretch_contracts.json` và ghi bằng chứng trước/sau. | Tích hợp capstone thật vào `stretch/my_product/` với 6 module cùng chữ ký, ít nhất 3 ranh giới thật. Sửa ít nhất một ranh giới gãy. |

## Mốc bàn giao và nộp bài

| Phút | Việc cần chốt |
| --- | --- |
| 0–15 | Cả nhóm thống nhất 5 dự đoán, Người 2 chốt dữ liệu nhóm. |
| 15–90 | Người 1 hoàn tất CP1, Người 2 hoàn tất CP2, Người 3 rà soát nghiệp vụ. |
| 90–125 | Người 1 chốt bảng lỗi v0. Người 2 chạy `all`, commit và đẩy tag **`quyloi-d28` trước khi sửa sản phẩm**. |
| 125–195 | Cả nhóm sửa, kiểm tra từng lỗi và chốt quyết định CP5. |
| 195–240 | Diễn tập 5 nhịp, hoàn tất hồ sơ cá nhân và kiểm tra bài. Người 2 đẩy tag **`nop-d28`** cùng nhánh chính. |

**Mỗi người** chạy `python run.py slice --mshv <MSHV>`, viết `submission/INDIVIDUAL/<MSHV>.md`, khai báo AI và chuẩn bị vấn đáp 3 phút. Nếu trùng lát cắt, chọn các trace khác nhau. Mỗi người nộp link repo và SHA 40 ký tự của tag cuối lên LMS.

**Kiểm tra lần cuối** theo [hướng dẫn nộp](SUBMISSION.md). Chỉ nộp khi `submit-check` báo **SẴN SÀNG NỘP**.

```bash
python run.py all
python evaluate.py
python run.py submit-check
```

Giữ nguyên tệp FROZEN và dữ liệu đã đóng băng. Không chỉnh tay `results/`, đọc `gold` trong sản phẩm hay viết cứng đáp án theo slice. Xem [quy định](RULES.md) và [rubric](RUBRIC.md).
