# Independent plugin versions Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Tách version plugin khỏi tag marketplace trước khi release `v2.3.0`, để chỉ plugin đổi mới bị bump và người dùng chỉ update plugin đó.

**Architecture:** Tag `vX.Y.Z` và `CHANGELOG.md` vẫn là release của cả repo. Mỗi `plugin.json` giữ version riêng. `versionFiles` trống nên `git-release` không bump plugin theo tag. CI `--tag` kiểm tra heading changelog khớp tag, không so `plugin.json` với tag.

**Tech Stack:** JSON config, Python `scripts/validate.py`, GitHub Actions, Markdown docs.

**Spec:** `docs/superpowers/specs/2026-12-12-independent-plugin-versions-design.md`

## Global Constraints

- Không bump cả 6 plugin lên `2.3.0`. Giữ version hiện tại: release-kit `2.3.0`, plane-kit `0.3.0`, context-kit/deploy-kit/quality-kit/report-kit `0.1.0`.
- Không bỏ field `version` trong `plugin.json`.
- Không thêm `version` vào entry của `.claude-plugin/marketplace.json`.
- Không sửa hành vi `git-release` cho repo khác; chỉ đổi config và kiểm tra của repo này.
- Không sửa `CHANGELOG.md` trong kế hoạch này.
- Không merge `main`, không tạo tag.
- Không dùng `git add .` / `-A`. Commit Conventional Commits bằng tiếng Anh.
- Cổng kiểm tra: `python3 scripts/validate.py`.
- Làm trên nhánh cắt từ `dev`, không commit thẳng lên `dev`.
- Nguồn lệnh/skill nằm dưới `plugins/`. Không sửa `build/codex`.

## Review Focus

- Tag `v2.3.0` trong khi plane-kit vẫn `0.3.0` và plugin mới vẫn `0.1.0`: CI `--tag` phải pass. Pinned ở Task 1.
- Tag không có heading `## [vX.Y.Z]` trong `CHANGELOG.md`: CI `--tag` phải fail. Pinned ở Task 1.
- Một `plugin.json` mất version hoặc version không phải `X.Y.Z`: `validate.py` vẫn fail. Pinned ở Task 1.
- `versionFiles: []`: config vẫn validate; `git-release` bỏ bước bump. Pinned ở Task 2.
- README hoặc `validate.py` còn câu tag phải khớp Release Kit: cổng phải fail. Pinned ở Task 1 và Task 2.

---

### Task 1: CI tag kiểm tra changelog, không khớp plugin.json

**Files:**
- Modify: `scripts/validate.py:1-6`, `scripts/validate.py:74-87`, `scripts/validate.py:657-662`
- Modify: `.github/workflows/validate.yml:20-22`
- Test: `scripts/validate.py` (các `check` mới trong `test_manifests` / hàm tag)

**Interfaces:**
- Consumes: `--tag` dạng `vX.Y.Z`; `CHANGELOG.md`; mọi `plugins/*/.claude-plugin/plugin.json`
- Produces: `test_manifests(tag)` không so version plugin với tag; `test_release_tag(tag)` fail khi thiếu `## [<tag>]` trong `CHANGELOG.md`

- [ ] **Step 1: Write the failing checks**

Trong `scripts/validate.py`, thêm các `check` sau, trước khi đổi hành vi cho pass:

```python
src = Path(__file__).read_text()
check("other plugins version independently" not in src,
      "validate.py no longer treats repo tags as release-kit's")
check('entry["name"] == "release-kit"' not in src,
      "validate.py --tag does not special-case release-kit")
```

Thêm hàm:

```python
def test_release_tag(tag):
    print("release tag")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    check(f"## [{tag}]" in changelog, f"CHANGELOG.md has ## [{tag}]")
```

Và trong `main()`, sau `test_manifests(args.tag)`:

```python
if args.tag:
    test_release_tag(args.tag)
```

- [ ] **Step 2: Run checks to verify they fail**

Run: `python3 scripts/validate.py --tag v2.3.0`
Expected: FAIL vì `validate.py` vẫn chứa `other plugins version independently` và `entry["name"] == "release-kit"`.

- [ ] **Step 3: Implement the tag policy in `scripts/validate.py`**

- Docstring dòng 5: `--tag v1.2.0` kiểm tra `CHANGELOG.md` có `## [v1.2.0]`.
- `test_manifests`: xóa comment và nhánh so `data["version"] == tag.lstrip("v")` cho release-kit. Giữ check tên plugin và `SEMVER`.
- `argparse --tag` help: `release tag; CHANGELOG.md must contain ## [tag]`.
- Giữ `test_release_tag` như Step 1.

- [ ] **Step 4: Update the workflow step name**

Trong `.github/workflows/validate.yml`, đổi:

```yaml
      - name: Tag matches plugin.json
        if: startsWith(github.ref, 'refs/tags/v')
        run: python3 scripts/validate.py --tag "${{ github.ref_name }}"
```

thành:

```yaml
      - name: Tag matches CHANGELOG
        if: startsWith(github.ref, 'refs/tags/v')
        run: python3 scripts/validate.py --tag "${{ github.ref_name }}"
```

- [ ] **Step 5: Run checks to verify they pass**

Run: `python3 scripts/validate.py && python3 scripts/validate.py --tag v2.3.0`
Expected: cả hai lệnh in `all checks passed`. `--tag v2.3.0` pass dù plane-kit là `0.3.0`.

Run thêm để chứng minh heading thiếu sẽ fail, không sửa file thật:

```bash
python3 - <<'PY'
from pathlib import Path
text = Path("CHANGELOG.md").read_text()
assert "## [v2.3.0]" in text
print("heading present")
PY
```

Expected: `heading present`.

- [ ] **Step 6: Commit**

```bash
git add scripts/validate.py .github/workflows/validate.yml
git commit -m "$(cat <<'EOF'
fix(ci): stop requiring plugin.json to match the marketplace tag

EOF
)"
```

---

### Task 2: Config và docs theo version plugin độc lập

**Files:**
- Modify: `.claude/release-kit.json`
- Modify: `plugins/release-kit/README.md:231-248`
- Modify: `.claude/context/conventions.md`
- Modify: `README.md` nếu còn câu tag khớp Release Kit
- Test: `scripts/validate.py` đọc `.claude/release-kit.json`

**Interfaces:**
- Consumes: Task 1 `--tag` không so plugin với tag
- Produces: `versionFiles` = `[]`; docs nói bump `plugin.json` của plugin đổi trong cùng PR

- [ ] **Step 1: Write the failing checks**

Thêm vào `scripts/validate.py` (sau `test_schema` hoặc trong `test_manifests`):

```python
cfg = load(ROOT / ".claude" / "release-kit.json")
check(cfg.get("versionFiles") == [], "marketplace versionFiles is empty")
note = cfg.get("versioningNote", "")
check("independent" in note.lower() or "plugin" in note.lower(),
      "versioningNote describes per-plugin versions")
readme = (ROOT / "plugins/release-kit/README.md").read_text(encoding="utf-8")
check("plugin.json matches the tag" not in readme,
      "release-kit README no longer requires plugin.json to match the tag")
check("version always matches the tag" not in readme,
      "release-kit README no longer says the plugin version always matches the tag")
```

- [ ] **Step 2: Run checks to verify they fail**

Run: `python3 scripts/validate.py`
Expected: FAIL vì `versionFiles` hiện có release-kit và README vẫn nói version khớp tag.

- [ ] **Step 3: Update `.claude/release-kit.json`**

Đặt:

```json
  "versioningNote": "git tag vX.Y.Z is the marketplace release; each plugin keeps its own plugin.json version",
  "versionFiles": [],
  "ciTriggerNote": ".github/workflows/validate.yml runs on pushes, PRs and tag pushes; the tag run checks CHANGELOG.md contains the tag heading",
```

Giữ các khóa khác nguyên.

- [ ] **Step 4: Update docs**

`plugins/release-kit/README.md` mục Updating:

- Cache Claude theo `version` trong `plugin.json` của từng plugin.
- Repo này release bằng `git-release`. Tag là version marketplace. Mỗi plugin bump `plugin.json` trong PR đổi plugin đó.
- Pin tag vẫn được; plugin cài từ tag nhận đúng `plugin.json` tại commit đó.
- Câu CI: trên tag, `validate.py --tag` kiểm tra heading changelog.

`.claude/context/conventions.md` dòng version: tag là release marketplace; mỗi plugin version độc lập; CI tag kiểm tra changelog.

`README.md` gốc: chỉ sửa nếu còn câu tag khớp Release Kit.

- [ ] **Step 5: Run checks to verify they pass**

Run: `python3 scripts/validate.py && python3 scripts/validate.py --tag v2.3.0`
Expected: `all checks passed`.

Xác nhận version plugin không đổi:

```bash
python3 - <<'PY'
import json, glob
want = {
  "release-kit": "2.3.0",
  "plane-kit": "0.3.0",
  "context-kit": "0.1.0",
  "deploy-kit": "0.1.0",
  "quality-kit": "0.1.0",
  "report-kit": "0.1.0",
}
for path in sorted(glob.glob("plugins/*/.claude-plugin/plugin.json")):
    data = json.load(open(path))
    assert data["version"] == want[data["name"]], (data["name"], data["version"])
print("plugin versions unchanged")
PY
```

Expected: `plugin versions unchanged`.

- [ ] **Step 6: Commit**

```bash
git add .claude/release-kit.json plugins/release-kit/README.md .claude/context/conventions.md README.md scripts/validate.py
git commit -m "$(cat <<'EOF'
docs: version marketplace plugins independently of the release tag

EOF
)"
```

---

## Self-review

1. Spec coverage: versionFiles trống → Task 2. CI không so plugin với tag → Task 1. Heading changelog → Task 1. Docs/context → Task 2. Giữ version hiện tại → Task 2 step 5. Không merge/tag → Global Constraints.
2. Step scan: mỗi step có lệnh hoặc nội dung cụ thể.
3. Tên hàm: `test_manifests`, `test_release_tag` dùng thống nhất.
4. Review Focus đã gắn vào Task 1 và Task 2.
5. Plan ngắn hơn phần giải thích dài; không chép thân hàm ngoài check cần khóa.
