# Thiết kế: version plugin độc lập với tag marketplace

Trạng thái: đã duyệt · Ngày: 2026-12-12 · Phân loại: nhỏ (đổi policy version trước khi release `v2.3.0`)

## 1. Mục đích

Tag `vX.Y.Z` là version release của cả marketplace. Cache Claude theo `version` trong từng `plugin.json`. Khi chỉ một plugin đổi, chỉ plugin đó được bump, để người dùng chỉ update plugin đó.

Hiện tại `git-release` bump `plugins/release-kit/.claude-plugin/plugin.json` theo tag, và CI `--tag` bắt Release Kit khớp tag. Cách đó gắn version marketplace vào một plugin.

## 2. Mục tiêu

- Tag và `CHANGELOG.md` giữ một dòng version cho cả repo.
- Mỗi plugin giữ dãy version riêng trong `plugin.json`.
- `git-release` không bump `plugin.json` theo tag marketplace.
- CI trên tag không đòi bất kỳ `plugin.json` nào bằng tag.
- Người cài một plugin chỉ thấy bản mới khi `version` của plugin đó đổi.

## 3. Ngoài phạm vi

- Không bump cả 6 plugin lên `2.3.0`.
- Không bỏ field `version` để Claude theo commit SHA.
- Không thêm `version` vào từng entry của `marketplace.json`.
- Không đổi hành vi `git-release` cho repo khác: `versionFiles` vẫn bump file được liệt kê.
- Không merge production hay tạo tag trong thay đổi này.

## 4. Ràng buộc

- Claude lấy version từ `plugin.json` trước. Giữ nguyên `version` thì `claude plugin update` giữ bản cache cũ.
- `versionFiles: []` là hợp lệ; skill bỏ bước bump khi danh sách trống.
- Mỗi `plugin.json` vẫn phải có `version` dạng `X.Y.Z`.
- Production merge và tag vẫn cần duyệt riêng.
- Changelog của release vẫn do `git-release` tổng hợp từ mô tả PR.

## 5. Các hướng đã xét

1. **Một version cho cả marketplace.** Mọi `plugin.json` bump theo tag. Người dùng phải update cả kho khi chỉ một plugin đổi. Đã loại.
2. **Version plugin độc lập.** Tag là release marketplace. Mỗi plugin bump khi plugin đó đổi. Đã chọn.
3. **Bỏ `version`.** Claude theo SHA. Mất pin version và marker `pluginVersion` của plane-kit. Đã loại.

## 6. Thiết kế đã duyệt

- `.claude/release-kit.json`: `versionFiles` = `[]`. `versioningNote` nói tag là version marketplace; mỗi plugin version độc lập.
- `scripts/validate.py --tag`: kiểm tra `CHANGELOG.md` có heading `## [vX.Y.Z]` khớp tag. Không so `plugin.json` với tag. Vẫn kiểm tra mọi plugin có version `X.Y.Z`.
- `.github/workflows/validate.yml`: bước tag đổi tên cho khớp kiểm tra changelog.
- README Release Kit và comment CI: cache theo version từng plugin; bump `plugin.json` trong PR đổi plugin đó.
- `.claude/context/conventions.md`: bỏ câu tag chỉ chi phối Release Kit.
- Version hiện tại giữ nguyên cho `v2.3.0`: release-kit `2.3.0`, plane-kit `0.3.0`, bốn plugin mới `0.1.0`.
- Từ release sau: PR đổi plugin nào thì bump `plugin.json` của plugin đó trong cùng PR.

## 7. Phần để người làm

Câu chữ README và `versioningNote` viết bằng tiếng Anh, cùng giọng tài liệu hiện có. Không sửa `CHANGELOG.md` trong thay đổi này; mục changelog đi ở mô tả PR.
