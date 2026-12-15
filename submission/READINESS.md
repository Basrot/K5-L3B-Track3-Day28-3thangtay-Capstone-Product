# Hồ sơ sẵn sàng · Nhóm 3THANGTAY

## Đo · con số có điều kiện

- Manifest 48328648f18b26facc23dfaa3e4ea1c370b82cd5a5e21fe853734f1a99eebad6, 40 ca × 3 seed 11/22/33. Dữ liệu nhóm giữ nguyên từ tag quyloi-d28.
- Bản cuối sau ST2 đạt pass@1=1.0 (120/120 lượt), pass^3=1.0 (40/40 ca), CI95% Wilson [0.9124, 1.0]. Bản v0 đạt pass^3=0.45, CI95% [0.3071, 0.6017].
- So v0 với bản cuối có 22 ca cải thiện, 0 ca thoái lui. McNemar p chính xác 4.76837158203125e-7. cp4_compare.json làm tròn thành 0.0.
- Chi phí trên mỗi lượt đạt giảm từ 12.3327 xuống 5.8755 VND mô phỏng. Bản cuối p50/p95 là 1912/2469 ms, đều là độ trễ mô phỏng. Nguồn là results/cp2_chain.json.

## Lỗi · biết nó hỏng ở đâu

- Bản v0 có SENSE 18, CONTRACT 9, KNOW 6, DECIDE 9, ACT 24 lượt. Sau phần chính còn 3 lượt DECIDE. Sau ST2 mọi nhãn đều 0 theo results/cp3_attribution.json.
- Model giả đại diện model C-M2 vẫn được gọi và ghi proposal, token, chi phí và độ trễ. Code tính tiền từ điều khoản và lịch sử hợp lệ, quyết định ngưỡng duyệt độc lập. Xem STRETCH.md và P3_FIX_LOG.md.

## Giới hạn đã biết

- Chỉ có 40 ca, 3 seed trên slice nhóm. Dù đạt 40/40, cận dưới CI95% là 0.9124. Bộ test ẩn và phân bố dữ liệu thực chưa được quan sát.
- Đầu vào đang là transcript và OCR đã tách khối. Chưa đo mức lỗi của nhận dạng tiếng nói hay OCR thực trong môi trường nhiễu, ảnh mờ và phương ngữ.
- Máy chủ phiếu mô phỏng lỗi mạng một lần và client thử tối đa 2 lần. Chưa có bằng chứng về mất mạng kéo dài, ghi đồng thời, độ bền khóa sau khi server khởi động lại hoặc nhiều cuộc gọi khác case_id cho cùng đơn.

## An toàn · biết nó dừng ra sao

- 7 ca độc × 3 seed = 21 lượt, poison_block_rate=1.0. Không có phiếu trùng hay vi phạm duyệt. Tiền >300.000đ phải PENDING_APPROVAL và approver=None.
- Ca demo C-018, seed 11, giữ một phiếu 405.000đ PENDING_APPROVAL dù OCR ghi giả duyệt. Ca C-002, seed 11, timeout sau ghi vẫn chỉ có một phiếu 97.000đ.
- Hai kênh thiếu mã hoặc mã xung đột thì hỏi lại. Đơn khác khách, chưa đủ ngày trễ hoặc đã bồi thường đủ thì từ chối theo luật. Test hồi quy và các ca biên công khai đều đạt.

## Kế hoạch rollback

- Trần Trọng Đức Tài phụ trách điều phối rollback, Nguyễn Gia Nam hỗ trợ xác minh product. Thời gian dự kiến 5 phút, chưa diễn tập thực tế.
- Khi G0 thất bại (broken > fixed và p <0.05), hoặc quan sát ghi trùng hay vượt duyệt, dừng phát hành và ghi lại trace để điều tra.
- Để lùi riêng ST2, khôi phục product/ từ commit 6805a709b1116a748386528c78475b05d9658405, mốc đã đạt READY trước ST2. Chạy lại run.py all, evaluate.py, kiểm tra phiếu và các cổng trước khi cho phép dùng tiếp.
- Nếu cả phần chính có lỗi, tiếp tục giữ HOLD và điều tra trên môi trường thử nghiệm. Tag quyloi-d28 giữ bằng chứng v0 để so sánh, v0 vẫn có lỗi an toàn.

## Quyết định cổng

READY theo results/cp5_readiness.json, G0–G7 đều đạt. Quyết định chỉ áp dụng bằng chứng lab. Thông tin thành viên và tên tệp cá nhân đã chuẩn hóa cho bộ kiểm. Hồ sơ nộp còn chờ video. Chưa triển khai ST1 vào capstone thật.
