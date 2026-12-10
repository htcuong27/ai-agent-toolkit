# ai-agent-toolkit · v0.1.0

Demo quản lý skill trong private repository `htcuong27/ai-agent-toolkit`. Chưa cài skill global. Trên máy phát triển, toolkit nằm tại `~/Developer/ai-agent-toolkit`; lệnh `cagent` được đăng ký trong `~/.local/bin`.

## Phạm vi

Chỉ **UI UX Pro Max → Codex**. `configs/claude` và `configs/gemini` là chỗ giữ tài liệu, chưa hỗ trợ cài. Cần macOS, Bash và Python 3.9+ (`python3 --version`); cài thật cần HTTPS tới GitHub. Không cần npm, npx hoặc thư viện Python ngoài.

## Clone và cài lệnh một lần

Repo private: cần tài khoản GitHub có quyền truy cập và đã đăng nhập Git/GitHub CLI.

```bash
git clone https://github.com/htcuong27/ai-agent-toolkit.git ~/Developer/ai-agent-toolkit
cd ~/Developer/ai-agent-toolkit
./install.sh
```

Gõ `INSTALL` để xác nhận. Lệnh tạo `~/.local/bin/cagent` trỏ vào thư mục clone; nếu cần, thêm PATH vào cuối `~/.zshrc`, giữ nguyên cấu hình cũ. Mở Terminal mới hoặc chạy:

```bash
export PATH="$HOME/.local/bin:$PATH"
cagent list
```

Xem trước thiết lập: `./install.sh --dry-run`. Chạy lại an toàn nếu symlink đã trỏ đúng clone; từ chối ghi đè lệnh khác. Giữ nguyên thư mục clone vì `cagent` trỏ vào đây. `install.sh` chỉ đăng ký lệnh, không cài skill.

## Lệnh mẫu để copy/paste

Gõ `cagent` hoặc `cagent --help` để xem hướng dẫn và ví dụ ngay trong Terminal:

```bash
cagent
```

### Cài global — dùng chung mọi project

Xem trước:

```bash
cagent install ui-ux-pro-max --global
```

Cài thật (gõ `INSTALL`):

```bash
cagent install ui-ux-pro-max --global --apply
```

Gỡ global (gõ `UNINSTALL`):

```bash
cagent uninstall ui-ux-pro-max --global --apply
```

### Cài cho project hiện tại

```bash
cd /đường/dẫn/project
cagent list
cagent install ui-ux-pro-max            # xem trước
cagent install ui-ux-pro-max --apply    # gõ INSTALL để cài thật
cagent uninstall ui-ux-pro-max          # xem trước gỡ
cagent uninstall ui-ux-pro-max --apply  # gõ UNINSTALL để gỡ
```

Project đích là **thư mục hiện tại**, không tự tìm gốc Git. Thêm `--global` khi muốn cài/gỡ skill cho mọi project. `cagent list` đọc catalog local, không cần mạng; hiện có UI UX Pro Max cho Codex.

Skill global dùng `~/.agents/skills/ui-ux-pro-max`, project dùng `<project>/.agents/skills/ui-ux-pro-max`. Kiểm tra skill trùng trong `~/.codex/skills` trước khi cài global. Sau khi cài, mở phiên Codex mới; chưa kiểm tra Codex tự nạp skill trong phiên thật.

Các script cũ `scripts/install-skill.sh` và `scripts/uninstall-skill.sh` vẫn giữ menu global/project và mặc định dry-run. Thay đổi tương thích: `install.sh --scope ...` cũ chuyển thành `scripts/install-skill.sh --scope ...` hoặc dùng `cagent`.

Gỡ riêng lệnh: kiểm tra `ls -l ~/.local/bin/cagent`, sau đó `unlink ~/.local/bin/cagent` nếu đúng symlink toolkit. Có thể xóa hai dòng chú thích/PATH do toolkit thêm vào `~/.zshrc` nếu không cần. Các skill đã cài vẫn được giữ.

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

## Kiểm tra

```bash
bash -n install.sh scripts/*.sh
python3 scripts/check-command.py
python3 scripts/check-demo.py
```

Bài kiểm tra dùng thư mục tạm và tải snapshot đã khóa một lần; không chạy code upstream hoặc cài vào home thật. Xem `VERIFICATION.md` để biết kết quả đã chạy.
