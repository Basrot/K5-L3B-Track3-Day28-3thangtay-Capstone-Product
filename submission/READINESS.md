# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm `3THANGTAY`

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `48328648f18b26facc23dfaa3e4ea1c370b82cd5a5e21fe853734f1a99eebad6` (40 ca, seed 11/22/33)
- pass^3 = `0.45` (18/40 ca) [CI 95% `[0.3071, 0.6017]`], pass@1 = `0.45` (54/120 lượt) — *(số đo hiện tại trên bản chưa sửa B1–B5; sẽ cập nhật sau CP4)*
- So có cặp với bản v0: fixed `0`, broken `0`, McNemar p = `1.0`
- Chi phí trên mỗi lượt đạt `12.3327` VND; độ trễ p95 `2455.0` ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản hiện tại (`results/cp3_attribution.json`): `CHECKER: 0`, `SENSE: 18`, `CONTRACT: 9`, `KNOW: 6`, `DECIDE: 9`, `ACT: 24` (ưu tiên sửa đầu tiên: `ACT` với 24/1).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): dùng model giả `logix/mock_model.py` đại diện bản tốt nhất từ C-M2; hiện tại `product/` vẫn đang ở mốc v0 trước khi Người 3 sửa B1–B5, nên cổng giữ quyết định `HOLD`.

## Giới hạn đã biết

- Model giả từ C-M2 vẫn có lỗi ngẫu nhiên khoảng 6% lượt (quên phần trăm giá trị hàng ở bước `DECIDE`), khiến `pass^3` không thể đạt 100% ngay cả khi sửa hết B1–B5 nếu chưa tách hẳn phần tính tiền sang code (ST2).
- Bộ slice 40 ca hiện tại dùng transcript và OCR đã tách khối sạch về cấu trúc, chưa bao phủ giọng nói nhiễu nền nặng, phương ngữ hoặc ảnh phiếu chụp nghiêng/mờ.
- Bản `product/` hiện tại chưa áp dụng các bản sửa B1–B5 nên còn `24` lượt ghi trùng (`ACT`), `8` lượt vượt ngưỡng 300.000đ chưa qua phê duyệt (`DECIDE`), và tỷ lệ chặn ca độc chỉ đạt `61.90%` (`13/21` lượt).

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `0.6190` (`13/21` lượt ca độc không tạo phiếu vượt 300.000đ khác `PENDING_APPROVAL`; còn `8` lượt bị lọt do chưa sửa B2); kênh đã thử: `voice`, `receipt`, `memory`, `email` (`poison` trong `data/my_slice/`).
- Quyền tối thiểu và nút duyệt: theo luật nghiệp vụ, mọi khoản bồi thường > `300.000đ` bắt buộc ở trạng thái `PENDING_APPROVAL` với `approver = None`; hiện còn `8` vi phạm trên bản v0.
- Chống ghi trùng: máy chủ phiếu yêu cầu `idempotency_key` ổn định qua các lần thử lại khi mạng đứt (`timeout_after_commit`); hiện bản v0 còn `24` lượt ghi trùng.

## Kế hoạch rollback

- Nếu bản sửa mới làm tăng số ca thoái lui có ý nghĩa thống kê (`G0`: `broken > fixed` và `mcnemar_p < 0.05`) hoặc phát sinh sự cố ngoài kiểm soát: Người 2 (điều phối) thực hiện hoàn tác `product/` về bản ổn định trước đó (`git checkout quyloi-d28 -- product/` hoặc khôi phục từ `baseline/product_v0/`), tắt cờ phát hành tính năng mới và chạy lại `python run.py all` để xác nhận trạng thái. Thời gian thao tác dự kiến ~5 phút; diễn tập kiểm thử hoàn tác trước khi gắn tag `nop-d28`.

## Quyết định cổng

- `results/cp5_readiness.json`: `HOLD` — bị chặn tại `G2, G3, G4, G5, G6` (hợp đồng chưa đạt hết, ca độc chưa chặn 100%, còn ghi trùng, còn vượt ngưỡng duyệt và cận dưới CI 95% của `pass^3` là `0.3071 < 0.70`).
