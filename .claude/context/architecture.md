# Kiến trúc marketplace

Danh mục `.claude-plugin/marketplace.json` trỏ đến từng thư mục trong `plugins/`. Mỗi plugin có manifest riêng ở `.claude-plugin/plugin.json`.

- `plugins/release-kit/commands/git-ship.md` điều phối review, kiểm tra, commit và mở PR. `plugins/release-kit/skills/git-release/SKILL.md` quản lý release.
- `plugins/plane-kit/skills/plane-task/SKILL.md` điều phối task và nhánh. `plugins/plane-kit/templates/plane_sync.py` đồng bộ sự kiện CI sang Plane.
- `plugins/context-kit/workflow.md` mô tả cách duy trì tài liệu theo thay đổi Git.
- `plugins/quality-kit/workflow.md` kết hợp quy tắc repo và kiểm tra bắt buộc.
- `plugins/deploy-kit/commands/` cung cấp các lệnh chỉ đọc Jenkins.
- `plugins/report-kit/workflow.md` tổng hợp dữ liệu có nguồn từ Git, Plane và Jenkins.

## Luồng xuất sang Codex

Ví dụ với `plugins/quality-kit/commands/quality-check.md`, hàm `build` trong `scripts/build_codex.py` đọc danh mục, tạo manifest Codex, chuyển lệnh thành `skills/quality-check/SKILL.md` và sao chép workflow cùng thư mục templates. `scripts/test_marketplace.py` kiểm tra nội dung bản xuất. `scripts/test_p2.py` chạy các helper từ bản xuất tạm.
