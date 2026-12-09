# ai-agent-toolkit · v0.1.0

Demo quản lý skill trong private repository `htcuong27/ai-agent-toolkit`. Chưa cài global, chưa sao chép sang `~/Developer/ai-agent-toolkit`.

## Phạm vi

Chỉ **UI UX Pro Max → Codex**. `configs/claude` và `configs/gemini` là chỗ giữ tài liệu, chưa hỗ trợ cài. Cần macOS, Bash và Python 3.9+ (`python3 --version`); cài thật cần HTTPS tới GitHub. Không cần npm, npx hoặc thư viện Python ngoài.

## Chạy demo

Mở Terminal, `cd` vào thư mục chứa README này:

```bash
./install.sh
```

Menu chọn `1` global hoặc `2` project (mặc định). Chọn project rồi nhập đường dẫn project có sẵn. Lệnh chỉ in kế hoạch; không tải hay sửa file.

```bash
# Xem kế hoạch global — không cài
./install.sh --scope global
# Xem kế hoạch project
./install.sh --scope project --project /absolute/path/to/project
# Cài khi bạn đã review: vẫn phải gõ INSTALL
./install.sh --scope project --project /absolute/path/to/project --apply
# Xem kế hoạch gỡ; thêm --apply và gõ UNINSTALL để gỡ thật
./scripts/uninstall-skill.sh --scope project --project /absolute/path/to/project
```

Global dùng `~/.agents/skills/ui-ux-pro-max`; project dùng `<project>/.agents/skills/ui-ux-pro-max`, theo template Codex chính thức ở commit đã khóa. Kiểm tra trùng skill trong `~/.codex/skills` và cấu hình sẵn có trước khi cài global. Mở phiên Codex mới và kiểm tra skill được nhận sau khi cài. Demo chưa xác minh việc Codex tự nạp skill trên phiên thật.

## Nguồn và kiểm tra

- Nguồn chính thức: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Template Codex: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/src/ui-ux-pro-max/templates/platforms/codex.json
- Commit đầy đủ và SHA-256 archive nằm trong `catalog/skills.json`. Không theo `main` hoặc tự cập nhật.
- Chỉ tải archive từ HTTPS codeload chính thức, từ chối redirect, kiểm tra hash trước khi đọc nội dung. Không chạy script upstream, hook, pip, npm hoặc remote shell. Skill chứa hướng dẫn và Python upstream: agent có thể chạy chúng khi dùng skill về sau; hãy review trước khi cho agent dùng.
- Copy snapshot skill `.claude/skills/ui-ux-pro-max` (data/scripts/references) và LICENSE; đổi đường dẫn `.claude/skills/ui-ux-pro-max` trong SKILL.md thành `.agents/skills/ui-ux-pro-max`. Không thực thi generator upstream.
- SHA-256 bảo vệ tính toàn vẹn của snapshot đã chọn, không chứng minh toàn bộ nội dung upstream an toàn. Khi nâng phiên bản phải review nguồn và cập nhật commit/hash cùng nhau. Không sửa catalog từ nguồn không tin cậy.

## Gỡ an toàn

Không ghi đè đích đã tồn tại. Từ chối đích symlink. Ghi manifest chứa nguồn, đích và hash từng file. Chỉ gỡ thư mục có manifest khớp và nội dung chưa thay đổi; nếu agent tạo cache hoặc bạn chỉnh sửa file, gỡ sẽ bị chặn. Hãy sao lưu/kiểm tra thủ công, không có `--force`. Giữ nguyên thư mục cha và các skill khác.

Manifest là dấu sở hữu cục bộ, không phải chữ ký chống kẻ có quyền ghi cùng tài khoản. Không chạy đồng thời với tiến trình sửa thư mục đích. Lỗi tải/hash không cài skill; lỗi sau bước tạo staging có thể để lại thư mục cha rỗng.

## Chuyển sang local target sau review

Chỉ khi bạn quyết định dùng:

```bash
mkdir -p ~/Developer
# Chạy từ thư mục cha chứa demo; đích phải chưa tồn tại
 test ! -e ~/Developer/ai-agent-toolkit && cp -R ai-agent-toolkit ~/Developer/ai-agent-toolkit
cd ~/Developer/ai-agent-toolkit
./install.sh --scope global
```

Lệnh cuối vẫn dry-run. Repository GitHub được giữ private; không chứa token hoặc đường dẫn cá nhân trong catalog. License upstream được giữ khi cài; chưa chọn license cho toolkit riêng.

## Kiểm tra

```bash
bash -n install.sh scripts/install-skill.sh scripts/uninstall-skill.sh
python3 scripts/check-demo.py
```

Bài kiểm tra dùng thư mục tạm và tải snapshot đã khóa một lần; không chạy code upstream hoặc cài vào home thật. Xem `VERIFICATION.md` để biết kết quả đã chạy.
