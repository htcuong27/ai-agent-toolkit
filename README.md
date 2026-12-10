# ai-agent-toolkit · v0.1.0

Quản lý **16 skill** cho **Codex, Claude Code và Gemini CLI**, gồm 6 snapshot upstream và 10 skill hướng dẫn do toolkit biên soạn. Cài/gỡ mặc định dry-run và hỏi xác nhận khi dùng `--apply`.

**Cài skill là thêm hướng dẫn cho agent. Không đồng nghĩa đã cài thư viện npm/Python, ứng dụng Blender, model rembg hoặc đã kết nối MCP.** Các bước runtime vẫn nằm trong `cagent info <id>` và skill đã cài.

## Clone và đăng ký cagent

Repo private: cần đăng nhập GitHub với tài khoản có quyền truy cập. Cần macOS, Bash và Python 3.9+; không cần dependency Python ngoài.

```bash
git clone https://github.com/htcuong27/ai-agent-toolkit.git ~/Developer/ai-agent-toolkit
cd ~/Developer/ai-agent-toolkit
./install.sh
```

Gõ `INSTALL` để đăng ký `~/.local/bin/cagent` trỏ vào thư mục clone. Khi thiếu PATH, installer thêm vào cuối `~/.zshrc`, giữ cấu hình cũ. Mở Terminal mới hoặc chạy:

```bash
export PATH="$HOME/.local/bin:$PATH"
cagent
```

Giữ thư mục clone vì lệnh trỏ vào đây. `./install.sh --dry-run` chỉ xem trước. Chạy lại không thêm PATH trùng và không ghi đè lệnh khác. Installer này không cài skill nào.

## Xem nhóm và trạng thái

```bash
cagent list
cagent list --agent claude
cagent list --agent gemini --global
cagent info astryx --agent claude
```

`list` chia bốn nhóm, phân biệt:

- **Nguồn skill**: `upstream` là skill nguồn đã khóa commit/hash; `toolkit guide` là skill hướng dẫn do ai-agent-toolkit biên soạn, không phải skill chính thức của thư viện/MCP.
- **Khả năng cài/gỡ**: cả 16 mục đều cài/gỡ được dưới dạng skill cho cả ba agent.
- **Trạng thái**: `chưa cài`, `đã cài`, `đã cài, đã sửa`, `có sẵn ngoài toolkit` hoặc `có qua .agents`. Đây là trạng thái trong thư mục agent/scope được in ở đầu, không phải toàn bộ plugin hoặc skill đã đổi tên trong ứng dụng.

`info` hiện mô tả ngắn, nguồn, loại skill sẽ cài, đích, trạng thái, giới hạn và lệnh mẫu.

| Nhóm | ID | Skill được cài |
|---|---|---|
| Design Skills | `ui-ux-pro-max` | Upstream: thiết kế UI, data và script tra cứu |
| Design Skills | `impeccable` | Upstream: variant đúng agent; không hook/subagent |
| Design Skills | `hallmark` | Upstream: theme/reference/script, không hook |
| Design Skills | `astryx` | Toolkit guide: thiết lập React, theme, CLI Astryx |
| UI & Systems | `shadcn` | Upstream: skill shadcn; component cài riêng |
| UI & Systems | `tailwind-css` | Toolkit guide: thiết lập Tailwind theo framework |
| UI & Systems | `magic-ui` | Toolkit guide: thêm component qua registry |
| UI & Systems | `figma-context-mcp` | Toolkit guide: package server, token, cấu hình client |
| Motion & FX | `remotion` | Upstream: remotion-best-practices cùng reference |
| Motion & FX | `manim` | Toolkit guide: Manim Community, uv và dependency native |
| Motion & FX | `motion` | Toolkit guide: Motion cho React/JavaScript |
| Motion & FX | `gsap` | Upstream: GSAP Core; các skill chuyên sâu cài riêng |
| 3D & Canvas | `excalidraw` | Toolkit guide: web app hoặc component React |
| 3D & Canvas | `three-js` | Toolkit guide: package three và thiết lập scene |
| 3D & Canvas | `blender-mcp` | Toolkit guide: server cộng đồng, add-on và kết nối |
| 3D & Canvas | `rembg` | Toolkit guide: CLI/thư viện CPU và model |

## Cài/gỡ cho project hiện tại

Chạy tại thư mục gốc project. Nếu không truyền `--agent`, mặc định là `codex` để tương thích lệnh cũ.

```bash
cd /đường/dẫn/project

# Xem trước — không tải hoặc sửa file
cagent install impeccable --agent claude

# Cài thật — gõ INSTALL
cagent install impeccable --agent claude --apply
cagent install ui-ux-pro-max --agent codex --apply
cagent install astryx --agent gemini --apply

# Xem trạng thái tương ứng
cagent list --agent claude
cagent list --agent gemini

# Gỡ đúng skill và agent — gõ UNINSTALL
cagent uninstall impeccable --agent claude --apply
cagent uninstall astryx --agent gemini --apply
```

Skill toolkit guide như `astryx` tạo **SKILL.md thật** cho agent với mô tả, nguồn, điều kiện và hướng dẫn. Không chỉ in hướng dẫn như phiên bản trước; file skill đó có thể cài/gỡ và kiểm tra thay đổi bằng manifest.

## Cài/gỡ global

```bash
cagent install motion --agent claude --global --apply
cagent install three-js --agent gemini --global --apply
cagent install remotion --agent codex --global --apply

cagent list --agent claude --global
cagent uninstall motion --agent claude --global --apply
```

| Agent | Project | Global |
|---|---|---|
| Codex | `<project>/.agents/skills/<id>` | `~/.agents/skills/<id>` |
| Claude Code | `<project>/.claude/skills/<id>` | `~/.claude/skills/<id>` |
| Gemini CLI | `<project>/.gemini/skills/<id>` | `~/.gemini/skills/<id>` |

Gemini còn đọc `.agents/skills`, ưu tiên hơn `.gemini/skills` ở cùng scope. Nếu skill cùng ID đã có ở `.agents`, toolkit báo bản dùng chung và chặn tạo bản Gemini trùng. Gỡ bản dùng chung cần chọn `--agent codex` rõ ràng; gỡ có thể ảnh hưởng cả Codex và Gemini.

Mở phiên agent mới hoặc reload skills theo ứng dụng sau khi cài. Workspace trust/consent của agent vẫn có hiệu lực. Bộ cài đã kiểm tra file và đường dẫn; chưa kiểm chứng việc kích hoạt và thực thi trong cả ba ứng dụng thật.

## Nguồn và an toàn dữ liệu

- Snapshot upstream tải từ HTTPS codeload theo commit đầy đủ và SHA-256 trong `catalog/skills.json`. Chặn nguồn/path ngoài allowlist, redirect, archive sai hash, link và đường dẫn vượt thư mục. Không tự cập nhật `main`.
- Archive tối đa 128 MiB, nội dung skill tối đa 64 MiB. Giữ quyền executable và LICENSE khi có trong nguồn; không chạy script upstream hoặc generator khi cài.
- Impeccable chọn build `.agents`, `.claude` hoặc `.gemini` đúng agent. UI UX Pro Max đổi đường dẫn trong SKILL.md tương ứng. Các snapshot còn lại dùng định dạng skill chung.
- Toolkit guide được tạo từ catalog local, không tải hoặc chạy installer. Ghi rõ xuất xứ toolkit trong nội dung; không mạo nhận là skill chính thức upstream.
- Hash chứng minh tính toàn vẹn snapshot đã chọn, không chứng minh mọi mã upstream an toàn. Khi agent sử dụng skill về sau, script hoặc lệnh trong đó có thể chạy theo quyền của agent. Impeccable có thể tải engine; Hallmark có kiểm tra browser; các guide có ví dụ npm/uv/MCP cần thiết lập riêng.
- Không ghi đè thư mục có sẵn; chặn đích symlink. Mỗi skill có manifest nguồn, agent, đích và hash từng file. Gỡ chỉ khi đúng manifest và nội dung chưa đổi; giữ nguyên các skill khác, thư mục cha và dependency runtime.
- Nếu đã sửa file hoặc tạo cache trong skill, uninstall sẽ chặn. Sao lưu/kiểm tra thủ công; không có `--force`. Manifest không chống người có quyền ghi cùng tài khoản; không chạy đồng thời với tiến trình sửa đích. Lỗi có thể để lại thư mục cha rỗng.

Các script `scripts/install-skill.sh` và `scripts/uninstall-skill.sh` vẫn giữ menu global/project. Dùng `--skill <id> --agent <agent>` để chọn mục; mặc định giữ UI UX Pro Max/Codex. `install.sh --scope ...` cũ đã chuyển sang `scripts/install-skill.sh --scope ...`.

## Gỡ lệnh cagent

Kiểm tra `ls -l ~/.local/bin/cagent`, sau đó `unlink ~/.local/bin/cagent` nếu đúng symlink toolkit. Có thể bỏ dòng PATH do toolkit thêm trong `~/.zshrc` nếu không còn cần. Các skill đã cài không bị gỡ theo.

## Kiểm tra

```bash
bash -n install.sh scripts/*.sh
python3 scripts/check-command.py
python3 scripts/check-catalog.py
python3 scripts/check-demo.py
```

Kiểm tra catalog bao phủ 16 skill × 3 agent × 2 scope bằng archive tổng hợp và thư mục tạm. `check-demo.py` tải snapshot UI UX Pro Max thật một lần; không chạy code upstream hoặc ghi vào cấu hình agent thật. Xem `VERIFICATION.md` để phân biệt kiểm tra file, kiểm tra archive và những phần chưa được thử trong ứng dụng.
