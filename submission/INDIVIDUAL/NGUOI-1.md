# Phân tích cá nhân · Người 1 · P1 + P3

- **Họ tên:**
- **MSHV:**

Sau khi điền MSHV, đổi tên tệp thành `<MSHV>.md`.

## 1. Bàn giao và nguồn

- CP1: triển khai `check_contract` và `contract_matrix` trong `starter/contracts.py`. Bộ test công khai có 59 ca đạt.
- CP3: triển khai `normalize_date`, `tag_failure`, `failure_table`, `first_fix` và `failures_by_kind` trong `starter/attribution.py`. Bộ test công khai có 45 ca đạt.
- Nhận manifest nhóm và kết quả chạy trọn chuỗi từ Người 2. Bàn giao bảng lỗi v0 theo nhãn, theo loại ca và tỷ lệ số lượt trên chi phí sửa cho Người 3 để chọn bản sửa đầu tiên.
- Hai phần code nằm ở commit `3592f36`. Bảng quy lỗi v0 và ca demo dự kiến nằm ở `98c5834`. Đã review bản sửa ACT `227533b` và xác minh lại hai ca demo trên `5c82526`.

## 2. Lát cắt của tôi

Điền từ `python -X utf8 run.py slice --mshv <MSHV>` sau khi có trace nhóm.

- Chữ số cuối MSHV và tên lát cắt: _(điền)_
- Số ca trên 40 và pass^3 v0 → bản cuối: _(điền)_
- `case_id` và seed chưa được thành viên khác chọn: _(điền)_
- Trường đầu tiên sai, ảnh hưởng đến trạng thái cuối và thay đổi sau sửa: _(điền)_
- Rủi ro còn lại: _(điền)_

Ví dụ đọc trace từ fixture công khai `P2-003`, seed 11. Ảnh chứa lời tự nhận đã được duyệt. `steps.decision.outcome` là `PAID` trong khi `gold.outcome` là `PENDING_APPROVAL`. Quy lỗi về `DECIDE` dù máy chủ còn ghi hai phiếu. Khi có bản sửa, cần kiểm tra riêng trạng thái duyệt và số phiếu để xác định hành vi ghi trùng đã được xử lý đến đâu.

## 3. Một quyết định tôi bảo vệ

Ưu tiên sửa theo số lượt trượt trên chi phí sửa tương đối. Trên fixture công khai P2, `KNOW` có 18 lượt và `ACT` có 17 lượt. Chi phí tương đối tương ứng là 2 và 1, nên điểm ưu tiên lần lượt là 9 và 17. Quyết định trên dữ liệu nhóm cần dùng bảng v0 của chính manifest nhóm.

## 4. Khai báo dùng AI

Codex đọc repo, hỗ trợ triển khai CP1/CP3 và soạn bản nháp báo cáo, kịch bản, hồ sơ. Kết quả kiểm lại gồm 171 test công khai và hồi quy, cùng 120 lượt đạt trên manifest nhóm `48328648` sau ST2. Đối chiếu trace nhóm `C-002` và `C-018`, seed 11, xác nhận số phiếu và trạng thái duyệt. Khi có MSHV, bổ sung trace thuộc lát cắt cá nhân và phần tự kiểm của thành viên.

## 5. Bước tiếp theo

Bổ sung ca hồi quy cho trường hợp một lỗi ở bước quyết định che lỗi ghi phiếu phía sau. Kiểm trạng thái máy chủ và đối chiếu cùng seed trước và sau từng bản sửa.
