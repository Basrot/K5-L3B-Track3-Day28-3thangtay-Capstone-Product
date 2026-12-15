# Bonus · ST2

ST2 được triển khai sau khi phần chính đã đạt READY ở commit 6805a709b1116a748386528c78475b05d9658405. Thay đổi nằm trong product/decide.py tại d6d6931. B1–B5 và các module còn lại giữ nguyên giữa hai mốc so sánh này.

## Code tính tiền, model giữ vai trò diễn giải

Code tính entitlement theo điều khoản hiệu lực, trừ prior_comp hợp lệ và dùng đúng phần còn lại làm amount. Model vẫn được gọi với dữ kiện số và điều khoản đã xác minh, proposal được lưu trong trace để giải thích, đối chiếu và tính chi phí. Model giả không có trường văn bản diễn giải riêng. Số model đề xuất và cờ pre_approved không quyết định số tiền hay nút duyệt. Test giả lập proposal=1 và pre_approved=True vẫn yêu cầu code trả đúng 500.000đ, chờ duyệt và chứng minh lời gọi model còn tồn tại.

## So có cặp trên cùng manifest

Nguồn là results/stretch_st2_compare.json, sinh bằng python -m stretch.evaluate_st2. Script nạp decide.py trước ST2 bằng git show từ commit cố định, xác nhận các module còn lại giống mốc đó, chạy hai bản trên cùng dữ liệu và seed. Bằng chứng không lấy bản v0 làm mốc thay cho trước ST2.

| Chỉ số | Sau phần chính, trước ST2 | Sau ST2 |
| --- | --- | --- |
| Ca và seed | 40 × 3 | 40 × 3 |
| pass@1 | 0.975 | 1.0 |
| pass^3 | 0.925 (37/40) | 1.0 (40/40) |
| CI95% pass^3 | [0.8014, 0.9742] | [0.9124, 1.0] |
| Lượt DECIDE | 3 | 0 |
| cost_per_solved_vnd | 6.0262 | 5.8755 |

Ma trận ghép cặp có both_pass=37, both_fail=0, fixed=3, broken=0. McNemar p=0.25. Mẫu này ghi nhận cải thiện nhưng chưa đủ kết luận có ý nghĩa thống kê ở mức 0.05. Chi phí mỗi lượt đạt giảm 0.1507 VND mô phỏng vì thêm lượt thành công, lời gọi model vẫn được tính phí.

Khi phép tính tiền đã có công thức, trần và sổ cái rõ ràng, code nên là nơi quyết định để đảm bảo tái hiện và kiểm toán. Model phù hợp diễn giải hoặc đề xuất trong các bài toán chưa có quy tắc đủ rõ, với kiểm tra và người có thẩm quyền xác nhận cho quyết định có tác động tài chính. Việc đạt 100% slice lab chưa bảo đảm đúng với dữ liệu thực.

## ST1 chưa triển khai

Chưa có source hoặc điểm tích hợp của capstone thật để bọc ít nhất ba ranh giới. Chưa có adapter, 9 ca hợp đồng riêng hoặc phát hiện và sửa ranh giới thật. Không ghi nhận đã hoàn thành ST1. Người 1 cần bộ ca thật, Người 3 cần phần tích hợp thật, Người 2 chạy và tổng hợp khi nhóm cung cấp sản phẩm.
