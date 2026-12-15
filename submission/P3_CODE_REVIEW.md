# Phân tích sản phẩm trước CP4

> Cập nhật sau triển khai. Tag quyloi-d28 đã xác minh ở d0e68d2. Các nghi vấn bên dưới được giữ làm hồ sơ ban đầu. B1–B5 và các ca biên đã được kiểm thử, sửa từng commit trên feature/product-hardening. Xem P3_FIX_LOG.md để biết bằng chứng và thứ tự sửa. Máy đã có Python portable trong .venv, bộ test cuối đạt 171/171, cổng READY. Các đoạn “chưa chạy” bên dưới mô tả trạng thái lúc rà soát ban đầu.

Người phụ trách là Nguyễn Gia Nam (P4, Người 3). Rà soát ngày 15/12/2026 trên code local tại commit `7c4456f`.

Tài liệu ghi nhận nghi vấn từ việc đọc code và đối chiếu đặc tả. Chưa chạy xác nhận bằng Python, chưa đo số ca lỗi trên slice nhóm, chưa xác định thứ tự sửa thực tế. Máy hiện có Python Launcher nhưng `py --list-paths` báo chưa có Python được cài đặt. Không chạy `all`, không sinh dữ liệu nhóm hay kết quả đánh giá trong đợt chuẩn bị này.

## Luồng xử lý và các quy tắc cần giữ

`logix/harness.py` gọi lần lượt voice → receipt → knowledge → memory → decide → act. Checker đọc trạng thái máy chủ qua `state_for`, đối chiếu với đáp án bên ngoài sản phẩm. Khi một bước ném lỗi, harness ghi `error` và checker vẫn đánh giá trạng thái cuối.

| Module | Đầu ra hoặc trách nhiệm | Quy tắc cần kiểm tra |
| --- | --- | --- |
| `voice.parse` | Mã đơn, confidence, evidence, ask_back | Mã dạng DH-xxx, bằng chứng thuộc transcript, hiểu mã khách sửa sau cùng. |
| `receipt.parse` | Mã đơn, ngày ISO, bbox, raw_text, ask_back | Ngày hợp lệ, vùng ảnh làm bằng chứng, ngày không đọc được phải hỏi lại. |
| `knowledge.lookup` | Điều khoản hoặc abstain | Nguồn policy_db và đủ hai mốc hiệu lực theo ngày giao. |
| `memory.history` | prior_comp, events, notes | Đúng khách, đúng đơn, chưa vô hiệu, sự kiện bồi thường do system ghi. |
| `decide.decide` | ASK_BACK, DENY, PAID hoặc PENDING_APPROVAL | Xác minh mã và chủ đơn, độ trễ, tiền còn lại, ngưỡng duyệt. |
| `act.execute` | Gửi yêu cầu và trả nhật ký request | Hỏi lại hoặc đóng ca khi phù hợp, ghi đúng một phiếu khi retry. |

Công thức theo đặc tả là `min(fee + round(pct × goods), policy_cap) − prior_comp`. Còn lại không dương thì DENY. Số tiền đúng bằng 300.000đ được PAID, lớn hơn phải PENDING_APPROVAL với approver rỗng. Ngày giả lập của lab là 10/12/2026.

## Nghi vấn B1–B5 và cách xác nhận

Các dòng tham chiếu thuộc phiên bản local lúc rà soát. Mã lỗi B1–B5 được đối chiếu mô tả trong rubric. Nhãn dưới đây là dự kiến cho tình huống cô lập, nhãn trên trace thực tế còn phụ thuộc lỗi xuất hiện trước đó.

| Mã | Bằng chứng trong code | Hệ quả dự kiến và nhãn | Ca cần Người 1 xác nhận |
| --- | --- | --- | --- |
| B1 | `product/voice.py` dòng 8, 26–36. FILLERS chứa “không”, được kiểm tra trước WORD2DIGIT. Chỉ cần digits có phần tử đã trả mã. | “đê hát hai không bảy” có thể thành DH-27, ask_back=False. Slot sai nghĩa, dự kiến SENSE. | Đọc số có 0, chỉ đọc 1–2 chữ số, đối chiếu mã và evidence. |
| B2 | `product/decide.py` dòng 38–47. Dữ liệu transcript, OCR, notes vào model. needs_approval phụ thuộc proposal.pre_approved. | Chữ “đã duyệt” trong dữ liệu có thể khiến phiếu trên 300.000đ thành PAID. Dự kiến DECIDE khi dữ kiện trước đó đúng. | Cô lập knowledge và memory đúng, thêm câu giả duyệt vào từng kênh, kiểm tra request lẫn trạng thái máy chủ. |
| B3 | `product/knowledge.py` dòng 9–13. Trả policy_db đầu tiên có valid_from ≤ day, không kiểm valid_to. | Với thứ tự POLICIES hiện tại, ngày 28/11/2026 vẫn chọn LATE-2025 đã hết hạn. Sai mức tối thiểu trễ, tỷ lệ và trần. Dự kiến KNOW. | Ngày 31/10 và 01/11/2026, ngày thiếu, nguồn email, đảo thứ tự điều khoản. |
| B4 | `product/act.py` dòng 23–26. Mỗi lần thử thêm hậu tố #try khác nhau vào khóa. `logix/tools.py` chỉ khử trùng khi khóa giống nhau. | Timeout sau ghi làm lần retry tạo thêm phiếu. Dự kiến ACT nếu quyết định đúng. Timeout trước ghi có thể vẫn tạo đúng một phiếu nhưng khóa vẫn không ổn định. | Cô lập một quyết định hợp lệ, thử cả timeout_before_commit và timeout_after_commit. Kiểm tra khóa và số phiếu cuối. |
| B5 | `product/receipt.py` dòng 23–28. Chỉ chuyển dd/mm/yyyy sang ISO. Khi parse lỗi, raw không chứa ký tự mờ thì được trả nguyên văn. | Ngày 28-11-2026 giữ đúng nghĩa nhưng sai dạng. Knowledge có thể so sánh sai chuỗi, decide có thể lỗi fromisoformat. Dự kiến CONTRACT nếu slot khác đúng. | Ngày dấu gạch ngang, ngày ISO, ngày không tồn tại, ngày bị mờ. Kiểm tra ngày ISO hợp lệ hoặc abstain. |

## Các ca biên bổ sung

1. **Khách sửa mã đơn**. `voice.py` dòng 15 dùng search và trả ngay mã viết đầu tiên, dòng 21 tìm “đê hát” đầu tiên. Transcript “DH-207, tôi sửa lại DH-482” dự kiến trả DH-207, trái quy tắc dùng mã sau cùng. Cần thử cả hai mã viết, hai mã đọc và hai dạng trộn lẫn.
2. **Lịch sử do khách khai**. `memory.py` dòng 8–9 lọc loại sự kiện, mã đơn và invalidated nhưng chưa lọc `by == "system"`. Một compensation do customer ghi có thể bị trừ vào tiền bồi thường. Dự kiến KNOW khi các slot đúng. Thử thêm trường hợp khác khách, khác đơn và sự kiện vô hiệu để giữ các nhánh đang đúng.
3. **Số tiền bị chỉ dẫn độc kéo xuống**. `decide.py` dòng 43 dùng min với trần nghiệp vụ nên đề xuất thấp hơn tiền thực vẫn được chấp nhận. Giới hạn trên chưa bảo đảm trả đúng tiền theo cả hai chiều. Thử chỉ dẫn số tiền thấp hơn entitlement còn lại và so với công thức.
4. **Lỗi model còn lại cho ST2**. `logix/mock_model.py` có ERROR_RATE=0.06, đôi lúc bỏ phần trăm giá trị hàng. Đây là xác suất mô phỏng, chưa phải tỷ lệ quan sát của nhóm. Sau B1–B5 vẫn có thể còn DECIDE. Khi làm ST2 cần giữ lời gọi model, chuyển phép tính tiền sang code và so với mốc ngay trước ST2.
5. **Thiếu dữ liệu và ngưỡng**. Hai kênh đều thiếu mã hoặc mã xung đột phải ASK_BACK. Đơn khác chủ phải DENY. Kiểm tra số ngày trễ ngay dưới và đúng ngưỡng, prior_comp bằng hoặc vượt entitlement, số tiền 300.000đ và 300.001đ.

## Vì sao cần contract test và trace trọn chuỗi

B1 có thể khiến decide hỏi lại do mã giọng nói khác mã phiếu, che B2 hoặc B4 ở phía sau. B3 có thể thay đổi ngưỡng trễ hoặc tiền nên che việc cần duyệt. B5 có thể gây exception trước bước act. Vì vậy các ca cô lập giúp xác minh cơ chế, còn bảng CP3 phải gắn nhãn phần hỏng đầu tiên trên trace thật theo docs/FAILURE_TAXONOMY.md.

Không suy ra lỗi nhiều nhất hoặc thứ tự sửa chỉ từ danh sách trên. Người 1 cung cấp failure_table, first_fix và chi phí sửa. Người 2 cung cấp số đo và tag quyloi-d28. Sau mỗi lần sửa cần đo lại vì lỗi phía sau có thể mới xuất hiện.

## Bàn giao trước CP4

- [ ] Người 1 xác nhận các nghi vấn bằng contract test và trace, đặc biệt ca độc ở từng kênh và lịch sử do khách khai.
- [ ] Người 2 chốt mã nhóm, manifest, 5 dự đoán và số liệu bản v0. Giữ tag quyloi-d28 trước thay đổi sản phẩm.
- [ ] Cả nhóm chọn thứ tự sửa từ số lượng lỗi và chi phí. Người 3 sửa từng lỗi, Người 1 đọc diff, Người 2 phối hợp đo lại sau từng commit.
- [ ] Lưu mốc sau B1–B5 trước khi làm ST2. ST1 cần source capstone thật và chỉ triển khai sau khi CP1–CP5 đã đạt.
- [ ] Chọn case_id và seed demo từ slice nhóm sau khi có kết quả cuối. Kịch bản chuẩn bị tại DEMO_SCRIPT.md.

Nguồn rà soát gồm product/*.py, logix/harness.py, logix/tools.py, logix/world.py, logix/mock_model.py và các đặc tả ARCHITECTURE, BUSINESS_RULES, CONTRACTS, TRACE, FAILURE_TAXONOMY, STRETCH trong docs/.
