# Quy ước phát triển

- Sửa nguồn trong `plugins/`. Theo `README.md`, chạy `python3 scripts/build_codex.py` để tạo lại `build/codex`. Thư mục này được thay thế khi build.
- Mỗi lệnh dùng tên tệp kebab-case và frontmatter có description. `scripts/build_codex.py` lấy tên skill từ tên tệp. Xem `plugins/quality-kit/commands/quality-check.md`.
- Chạy `python3 scripts/validate.py` từ gốc repo với Python 3, jsonschema, Git và Bash. `.github/workflows/validate.yml` kiểm tra cả phiên bản khi có tag. Theo `.claude/release-kit.json`, tag chỉ chi phối phiên bản Release Kit.
- Theo `AGENTS.md` và `plugins/release-kit/commands/git-commit.md`, dùng Conventional Commits bằng tiếng Anh. Giữ lại base của nhánh và trailer Plane nếu có. Cần duyệt trước khi merge production và tạo tag.
