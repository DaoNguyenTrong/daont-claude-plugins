# Lộ trình marketplace

Mỗi phần có thể triển khai và kiểm thử riêng. Hoàn tất P0 trước khi mở rộng sang các plugin mới.

| Thứ tự | Phạm vi | Điều kiện hoàn thành |
| --- | --- | --- |
| P0.1 | Thống nhất cách dùng Superpowers, Plane và Release Kit trong CLAUDE.md và AGENTS.md | Hai agent nhận cùng hướng dẫn. Chạy lại không nhân đôi nội dung hoặc sửa quy tắc riêng. |
| P0.2 | Thêm git-ship để review, kiểm tra, commit, push và mở PR | Dùng lại branch, commit và kết quả review còn hiệu lực. Dừng khi kiểm tra thất bại. Giữ nguyên quy tắc cho PR đã mở, không merge hoặc tạo tag. |
| P0.3 | Sinh marketplace Codex từ nguồn Claude Code | Hai nền tảng có cùng tập lệnh, skill, mô tả và tài nguyên. Cài thử cả hai plugin trong môi trường tạm. |
| P1.1 | context-kit đọc cấu trúc repo và quy ước, tận dụng CodeGraph khi có | Có thể khởi tạo, cập nhật theo diff và phát hiện tài liệu lỗi thời. Kiểm tra với repo có và không có index. |
| P1.2 | plane-kit hỗ trợ xem việc hôm nay, bắt đầu task và rà soát sprint | Truy vấn đúng project, phát hiện task thiếu thông tin, tái sử dụng branch và tránh tạo trùng. |
| P1.3 | deploy-kit tích hợp Jenkins, bắt đầu bằng xem trạng thái và log | Kiểm thử với build thành công, lỗi và timeout trước khi thêm deploy. Chỉ deploy khi được yêu cầu, production cần duyệt. |
| P2.1 | quality-kit dùng quy tắc riêng từng repo cho review và kiểm tra | Chạy đúng kiểm tra bắt buộc, báo lỗi có vị trí và tránh lặp review của Superpowers. |
| P2.2 | report-kit tổng hợp Git, Plane và Jenkins | Đối chiếu daily và sprint với dữ liệu nguồn, kèm liên kết, chỉ gửi khi được yêu cầu. |

Sau mỗi phần, chạy kiểm tra hồi quy và thử trên một project trước khi áp dụng rộng hơn. P2.2 dùng dữ liệu từ P1.2 và P1.3.
