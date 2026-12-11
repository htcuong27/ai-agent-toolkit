# ai-agent-toolkit · v0.1.0

Quản lý **16 skill** cho **Codex, Claude Code, Gemini CLI và Antigravity**, gồm 6 snapshot upstream và 10 skill hướng dẫn do toolkit biên soạn. Cài/gỡ mặc định dry-run và hỏi xác nhận khi dùng `--apply`.

**Cài skill là thêm hướng dẫn cho agent. Không đồng nghĩa đã cài thư viện npm/Python, ứng dụng Blender, model rembg hoặc đã kết nối MCP.** Các bước runtime vẫn nằm trong `cagent info <id>` và skill đã cài.

## Cài cagent bằng npm

Trên macOS, cần npm và Python 3.9+. Cài bản phát hành từ npm registry:

```bash
npm install -g @htcuong27/cagent
cagent list
```

```bash
npm install -g @htcuong27/cagent@latest  # Cập nhật
npm list -g @htcuong27/cagent            # Xem phiên bản
npm uninstall -g @htcuong27/cagent       # Gỡ CLI
```

Để cài hoặc cập nhật theo nhánh `main` trên GitHub, chạy `npm install -g 'git+https://github.com/htcuong27/ai-agent-toolkit.git#main'`. npm tự lấy mã nguồn và cài gói vào thư mục global.

## Đăng ký từ clone bằng install.sh

Cần macOS, Bash và Python 3.9+.

```bash
git clone https://github.com/htcuong27/ai-agent-toolkit.git ~/Projects/Personal/ai-agent-toolkit
cd ~/Projects/Personal/ai-agent-toolkit
./install.sh
```

Gõ `INSTALL` để đăng ký `~/.local/bin/cagent` trỏ vào thư mục clone. Khi thiếu PATH, installer thêm vào cuối `~/.zshrc`, giữ cấu hình cũ. Mở Terminal mới hoặc chạy:

```bash
export PATH="$HOME/.local/bin:$PATH"
cagent
```

Giữ thư mục clone vì lệnh trỏ vào đây. `./install.sh --dry-run` chỉ xem trước. Chạy lại không thêm PATH trùng và không ghi đè lệnh khác. Installer này không cài skill nào.

## Lệnh thường dùng

```bash
cagent list
cagent info 1
cagent install 1 2 3 --apply
cagent uninstall ui-ux-pro-max --apply
```

Các lệnh trên dùng Codex và project hiện tại. Gõ `cagent` để xem ví dụ ngay trong Terminal. Bỏ `--apply` để xem trước, hoặc giữ và gõ `INSTALL` hay `UNINSTALL` để xác nhận.

Dùng số ID trong `cagent list` hoặc tên skill. Có thể trộn cả hai, ví dụ `cagent install 1 hallmark --apply`. Một lệnh dùng chung agent và phạm vi, hỏi xác nhận một lần rồi cài tuần tự. Nếu lỗi giữa chừng, các skill đã cài thành công vẫn được giữ.

## Xem nhóm và trạng thái

```bash
cagent list
cagent list --agent claude
cagent list --agent gemini --global
cagent info astryx --agent claude
```

`list` chia bốn nhóm, phân biệt:

- **Nguồn skill**: `upstream` là skill nguồn đã khóa commit/hash; `toolkit guide` là skill hướng dẫn do ai-agent-toolkit biên soạn, không phải skill chính thức của thư viện/MCP.
- **Khả năng cài/gỡ**: cả 16 mục đều cài/gỡ được dưới dạng skill cho cả bốn agent.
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

Chạy tại thư mục gốc project. Khi cài thật, cagent thêm đường dẫn chính xác của skill (ví dụ `/.agents/skills/remotion/`) vào `.gitignore`, giữ nguyên nội dung cũ và tránh thêm trùng. Gỡ skill giữ lại dòng ignore để dùng khi cài lại. Cài global và dry-run không sửa `.gitignore`. Các file đã được Git theo dõi vẫn được theo dõi. Nếu không truyền `--agent`, mặc định là `codex` để tương thích lệnh cũ.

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
cagent install ui-ux-pro-max --agent codex --global --apply
cagent uninstall ui-ux-pro-max --agent codex --global --apply

cagent install ui-ux-pro-max --agent antigravity --global --apply
cagent uninstall ui-ux-pro-max --agent antigravity --global --apply
```

Dùng `--agent claude` hoặc `--agent gemini` cho Claude Code hoặc Gemini CLI. Ví dụ, `cagent list --agent antigravity --global` xem trạng thái skill global của Antigravity.

| Agent | Project | Global |
|---|---|---|
| Codex | `<project>/.agents/skills/<id>` | `~/.agents/skills/<id>` |
| Claude Code | `<project>/.claude/skills/<id>` | `~/.claude/skills/<id>` |
| Antigravity | `<project>/.agents/skills/<id>` | `~/.gemini/config/skills/<id>` |
| Gemini CLI | `<project>/.gemini/skills/<id>` | `~/.gemini/skills/<id>` |

Ở cấp project, Codex và Antigravity dùng cùng bản trong `.agents/skills/`. Cài một lần là đủ và gỡ qua một trong hai lựa chọn sẽ xóa bản dùng chung. Ở global, chúng có hai đích riêng theo [tài liệu Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) và [tài liệu Antigravity](https://antigravity.google/docs/skills/#skills-by-surface). Antigravity dùng nội dung snapshot dành cho thư mục `.agents`.

Gemini còn đọc `.agents/skills`, ưu tiên hơn `.gemini/skills` ở cùng scope. Nếu skill cùng ID đã có ở `.agents`, toolkit báo bản dùng chung và chặn tạo bản Gemini trùng. Để gỡ bản dùng chung, chọn Codex hoặc Antigravity ở cấp project, hoặc Codex ở cấp global. Gemini cũng sẽ mất bản skill dùng chung đó.

Mở phiên agent mới hoặc reload skills theo ứng dụng sau khi cài. Workspace trust/consent của agent vẫn có hiệu lực. Bộ cài đã kiểm tra file và đường dẫn; chưa kiểm chứng việc kích hoạt và thực thi trong cả bốn ứng dụng thật.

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

Kiểm tra catalog bao phủ 16 skill × 4 agent × 2 scope bằng archive tổng hợp và thư mục tạm. `check-demo.py` tải snapshot UI UX Pro Max thật một lần; không chạy code upstream hoặc ghi vào cấu hình agent thật. Xem `VERIFICATION.md` để phân biệt kiểm tra file, kiểm tra archive và những phần chưa được thử trong ứng dụng.
