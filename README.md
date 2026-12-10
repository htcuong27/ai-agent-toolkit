# ai-agent-toolkit · v0.1.0

Demo quản lý skill trong private repository `htcuong27/ai-agent-toolkit`. Chưa cài skill global. Trên máy phát triển, toolkit nằm tại `~/Developer/ai-agent-toolkit`; lệnh `cagent` được đăng ký trong `~/.local/bin`.

## Phạm vi

Catalog có đủ **16 mục** từ các nhóm UI, Motion/FX, 3D/Canvas và ảnh. Sáu mục hỗ trợ cài/gỡ snapshot skill cho **Codex**; mười mục thư viện/ứng dụng/MCP có hướng dẫn thiết lập theo project. `configs/claude` và `configs/gemini` chưa hỗ trợ cài. Cần macOS, Bash và Python 3.9+ (`python3 --version`); cài thật cần HTTPS tới GitHub. Không cần npm, npx hoặc thư viện Python ngoài.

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

## Danh sách đầy đủ

`cagent list` chia thành bốn phần: **Design Skills**, **UI & Systems**, **Motion & FX**, **3D & Canvas**, theo danh sách gốc. Mỗi phần hiện ID, loại công cụ và cách cài; dùng ID với `cagent info` hoặc `cagent install` như trước.

```bash
cagent list
cagent info impeccable
cagent info astryx
```

| ID | Nội dung | Cagent hỗ trợ |
|---|---|---|
| `ui-ux-pro-max` | Skill thiết kế | Cài/gỡ project hoặc global |
| `impeccable` | Skill tinh chỉnh UI | Cài/gỡ project hoặc global, không cài hook/subagent |
| `hallmark` | Skill thiết kế | Cài/gỡ project hoặc global, không cài hook |
| `astryx` | Design system Meta | Hướng dẫn npm/init và React 19+ |
| `shadcn` | Skill chính thức của shadcn/ui | Cài/gỡ skill; component UI thiết lập riêng |
| `tailwind-css` | CSS framework | Hướng dẫn theo framework; có ví dụ Vite |
| `magic-ui` | Registry component | Hướng dẫn shadcn init/add theo component |
| `figma-context-mcp` | Framelink MCP của GLips | Hướng dẫn package, token và cấu hình client |
| `remotion` | Skill tổng hợp về video React | Cài/gỡ skill cùng reference; runtime cài riêng |
| `manim` | Manim Community cho video giải thích | Hướng dẫn uv và dependency macOS |
| `motion` | Animation web, spring và gestures | Hướng dẫn cài package motion |
| `gsap` | Skill GSAP Core chính thức | Cài/gỡ Core; các skill chuyên sâu/runtime cài riêng |
| `excalidraw` | Canvas sơ đồ nét tay | Web app hoặc hướng dẫn nhúng React |
| `three-js` | Thư viện 3D trong trình duyệt | Hướng dẫn cài package three |
| `blender-mcp` | MCP for Blender của cộng đồng | Hướng dẫn server, add-on và kết nối client |
| `rembg` | Tách nền ảnh bằng Python | Hướng dẫn CLI/thư viện với CPU backend |

`cagent info <id>` hiện mô tả ngắn về công dụng và nội dung sẽ cài ngay đầu kết quả, sau đó là nguồn, tài liệu, điều kiện và lệnh mẫu cho mọi mục. Với mười mục hướng dẫn, `cagent install <id>` chỉ in hướng dẫn; `--apply` và uninstall bị từ chối để không báo cài thành công giả. Không tự sửa dependency, source hoặc cấu hình MCP của project.

```bash
cagent install impeccable --apply
cagent install hallmark --apply
cagent install shadcn --apply
```

Mỗi lệnh hỏi xác nhận `INSTALL`; thêm `--global` để dùng chung các project. Tránh cài chồng nhiều skill thiết kế có phạm vi kích hoạt tương tự; gọi tên skill bạn muốn dùng trong prompt.

```bash
cagent info astryx
cagent info shadcn
cagent info tailwind-css
cagent info magic-ui
cagent info figma-context-mcp
```

Các lệnh npm/npx trong hướng dẫn là ví dụ thủ công từ nguồn upstream, không thuộc cơ chế cài snapshot đã khóa của cagent. Review source và chọn phiên bản package trước khi chạy. Thiết lập project và MCP vẫn cần kiểm tra trong ứng dụng thực tế.

## Motion, 3D và ảnh — lệnh mẫu

```bash
cagent info remotion
cagent install remotion --apply
cagent info gsap
cagent install gsap --apply
```

`remotion` copy skill tổng hợp `remotion-best-practices` với toàn bộ reference trong thư mục upstream đó vào `.agents/skills/remotion`; chưa tạo project hay cài Remotion runtime. `gsap` copy **GSAP Core** vào `.agents/skills/gsap`; chưa cài các skill timeline, ScrollTrigger, React, plugins hoặc package `gsap`. Thêm `--global` nếu muốn cài skill dùng chung.

```bash
cagent info manim
cagent info motion
cagent info excalidraw
cagent info three-js
cagent info blender-mcp
cagent info rembg
```

Các mục trên cung cấp hướng dẫn, không tự cài Homebrew/npm/uv, add-on Blender, tải model hoặc sửa cấu hình MCP. Blender MCP là dự án cộng đồng `ahujasid/mcp-for-blender`, không thuộc Blender Foundation; không yêu cầu một model Gemini cụ thể. `manim` ở đây là bản Community; `rembg` có thể tải model khi sử dụng lần đầu. Các điều kiện này hiện trong `info` trước lệnh mẫu.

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

Project đích là **thư mục hiện tại**, không tự tìm gốc Git. Thêm `--global` khi muốn cài/gỡ skill cho mọi project. `cagent list` đọc catalog local, không cần mạng; hiện có 16 mục với loại và chế độ cài hiển thị rõ.

Skill global dùng `~/.agents/skills/ui-ux-pro-max`, project dùng `<project>/.agents/skills/ui-ux-pro-max`. Kiểm tra skill trùng trong `~/.codex/skills` trước khi cài global. Sau khi cài, mở phiên Codex mới; chưa kiểm tra Codex tự nạp skill trong phiên thật.

Các script cũ `scripts/install-skill.sh` và `scripts/uninstall-skill.sh` vẫn giữ menu global/project và mặc định dry-run. Thay đổi tương thích: `install.sh --scope ...` cũ chuyển thành `scripts/install-skill.sh --scope ...` hoặc dùng `cagent`.

Gỡ riêng lệnh: kiểm tra `ls -l ~/.local/bin/cagent`, sau đó `unlink ~/.local/bin/cagent` nếu đúng symlink toolkit. Có thể xóa hai dòng chú thích/PATH do toolkit thêm vào `~/.zshrc` nếu không cần. Các skill đã cài vẫn được giữ.

## Nguồn và kiểm tra

- Nguồn chính thức: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Template Codex: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/src/ui-ux-pro-max/templates/platforms/codex.json
- Commit đầy đủ và SHA-256 archive nằm trong `catalog/skills.json`. Không theo `main` hoặc tự cập nhật.
- Chỉ tải archive từ HTTPS codeload chính thức, từ chối redirect, kiểm tra hash trước khi đọc nội dung. Không chạy script upstream, hook, pip, npm hoặc remote shell khi cài snapshot. Skill chứa hướng dẫn và Python upstream: agent có thể chạy chúng khi dùng skill về sau; hãy review trước khi cho agent dùng.
- Copy snapshot từ source_path đã khóa trong catalog và giữ LICENSE. Riêng UI UX Pro Max đổi đường dẫn `.claude/skills/ui-ux-pro-max` trong SKILL.md thành `.agents/skills/ui-ux-pro-max`. Giữ quyền thực thi của script cần thiết, không chạy generator upstream. Giới hạn tải archive 128 MiB, nội dung skill 64 MiB.
- Impeccable copy theo hướng dẫn manual upstream: không có hook/subagent; launcher có thể tải engine khi agent dùng skill. Hallmark cần môi trường browser/Node cho một số kiểm tra. Skill shadcn có thể gọi CLI khi dùng nhưng cài skill chưa cài component. Xem notice của từng mục trước khi xác nhận.
- SHA-256 bảo vệ tính toàn vẹn của snapshot đã chọn, không chứng minh toàn bộ nội dung upstream an toàn. Khi nâng phiên bản phải review nguồn và cập nhật commit/hash cùng nhau. Không sửa catalog từ nguồn không tin cậy.

## Gỡ an toàn

Không ghi đè đích đã tồn tại. Từ chối đích symlink. Ghi manifest chứa nguồn, đích và hash từng file. Chỉ gỡ thư mục có manifest khớp và nội dung chưa thay đổi; nếu agent tạo cache hoặc bạn chỉnh sửa file, gỡ sẽ bị chặn. Hãy sao lưu/kiểm tra thủ công, không có `--force`. Giữ nguyên thư mục cha và các skill khác.

Manifest là dấu sở hữu cục bộ, không phải chữ ký chống kẻ có quyền ghi cùng tài khoản. Không chạy đồng thời với tiến trình sửa thư mục đích. Lỗi tải/hash không cài skill; lỗi sau bước tạo staging có thể để lại thư mục cha rỗng.

## Kiểm tra

```bash
bash -n install.sh scripts/*.sh
python3 scripts/check-command.py
python3 scripts/check-catalog.py
python3 scripts/check-demo.py
```

Bài kiểm tra dùng thư mục tạm và tải snapshot đã khóa một lần; không chạy code upstream hoặc cài vào home thật. Xem `VERIFICATION.md` để biết kết quả đã chạy.
