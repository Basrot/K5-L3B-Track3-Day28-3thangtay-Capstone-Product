# Nhật ký sửa sản phẩm của Người 3

Nguyễn Gia Nam, nhóm 3THANGTAY. Tag quyloi-d28 trỏ tới d0e68d2, chứa kết quả v0 trước sửa. Nhánh làm việc là feature/product-hardening. Mọi lần đo đều dùng manifest 48328648f18b26facc23dfaa3e4ea1c370b82cd5a5e21fe853734f1a99eebad6, 40 ca × seed 11/22/33. Kết quả từng lần được sinh bằng run.py all và lưu trong commit tương ứng, không sửa tay JSON.

## Trước và sau từng thay đổi

| Mốc | Commit | pass^3 | SENSE | CONTRACT | KNOW | DECIDE | ACT | first_fix tiếp theo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v0 | d0e68d2 | 0.45 | 18 | 9 | 6 | 9 | 24 | ACT |
| B4 | 227533b | 0.65 | 18 | 9 | 6 | 9 | 0 | SENSE |
| B1 | 010677b | 0.7 | 0 | 9 | 12 | 15 | 0 | CONTRACT |
| B5 | 557d176 | 0.725 | 0 | 0 | 12 | 19 | 0 | DECIDE |
| B2 | 26d0483 | 0.825 | 0 | 0 | 12 | 3 | 0 | KNOW |
| B3 | 34693e4 | 0.9 | 0 | 0 | 3 | 3 | 0 | KNOW |
| ledger | 6805a70 | 0.925 | 0 | 0 | 0 | 3 | 0 | DECIDE |
| ST2 | d6d6931 | 1.0 | 0 | 0 | 0 | 0 | 0 | None |

B4 giữ khóa idempotency ổn định qua retry. B1 giữ chữ số 0, yêu cầu đủ ba chữ số, chọn mã khách nói sau cùng và giữ evidence đúng đoạn gốc. B5 chuẩn hóa ngày dd/mm/yyyy, dd-mm-yyyy, ISO, hỏi lại khi ngày không hợp lệ. B2 chỉ đưa các trường nghiệp vụ đã xác minh vào đề xuất tiền, quyết định duyệt bằng code. B3 kiểm cả valid_from và valid_to, chọn điều khoản hiệu lực mới nhất. Ca biên memory chỉ dùng compensation do system ghi của đúng khách và đơn, chưa bị vô hiệu.

Số lượt lỗi ở một nhãn có thể tăng khi bước trước được sửa. Ví dụ C-015, seed 11, chuyển từ SENSE sang KNOW sau B1. Khi mã DH-990 được đọc đúng, bước trí nhớ cộng thêm 100.000đ do khách tự khai vào lịch sử. Bộ lọc nguồn sổ cái sửa lỗi này tại 6805a70.

## Kiểm chứng

Python portable 3.12.10 và pytest được cài riêng trong .venv, thư mục này bị Git bỏ qua. Bản v0 có 7 test CP4 thất bại, còn 134 test thuộc CP1, CP2, CP3, compare và readiness đều đạt. Từng nhóm test bổ sung được chạy thất bại trước sửa và đạt sau sửa. Test bổ sung ở submission/test_product_regressions.py để giữ nguyên tests/ đóng băng.

Sau phần chính tại 6805a70, 170 test đều đạt, điểm máy công khai 70/70, cổng READY. Sau ST2 có 171 test đạt, 26/26 ca hợp đồng đạt, pass^3=1.0 trên slice nhóm và cả P1/P2. Không còn nhãn lỗi, phiếu trùng hay vi phạm duyệt trên các lượt được đo. Kết quả công khai chưa thay thế chấm ẩn hoặc kiểm tra sản phẩm thật.

Lệnh tái hiện trong môi trường đã cài Python và pytest như SETUP.md, hoặc thay python bằng ./.venv/python.exe trên máy này.

```powershell
python -m pytest tests submission/test_product_regressions.py -q
python run.py all
python evaluate.py
python -m stretch.evaluate_st2
python submission/demo_case.py --case-id C-002 --seed 11
python submission/demo_case.py --case-id C-018 --seed 11
```

## Phần còn cần phối hợp

- Chưa có source capstone thật để làm ST1. Chưa tạo adapter hoặc nhận điểm ST1.
- Chưa quay video demo và chưa diễn tập nhóm với người thật.
- TEAM.md còn thiếu tên, MSHV của Người 1. Hai MSHV hiện có chứa chữ A, trong khi bộ đọc TEAM.md của lab yêu cầu toàn chữ số. Cần nhóm thống nhất cách ghi theo hướng dẫn lab để submit-check nhận đủ thành viên. Không thay mã học viên của người khác trong đợt sửa này.
- Báo cáo cá nhân của Nam là bản nháp do Codex soạn từ bằng chứng đã chạy. Nam cần đọc, xác nhận và hiểu code để vấn đáp.
