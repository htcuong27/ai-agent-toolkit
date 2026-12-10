# Kết quả kiểm tra · 2026-12-10

- PASS: `bash -n` cho cả ba shell entrypoint.
- PASS: parse Python AST cho helper và bài kiểm tra; parse catalog JSON.
- PASS: menu tương tác chọn global, dry-run, HOME tạm không có file mới.
- PASS: project có khoảng trắng; dry-run không tạo thư mục; xác nhận sai hủy cài.
- PASS: tải HTTPS archive commit đã khóa, SHA-256 khớp, cài đầy đủ SKILL.md và license vào project tạm.
- PASS: từ chối ghi đè; uninstall dry-run giữ nguyên dữ liệu.
- PASS: chặn gỡ khi có file mới, chặn thư mục không có manifest và chặn đích symlink.
- PASS: gỡ sạch snapshot chưa chỉnh sửa, giữ nguyên home tạm.

Chưa kiểm tra: Codex tự nhận và dùng skill trong phiên thật; cài global thật; Claude/Gemini; race giữa nhiều tiến trình; tình huống mạng lỗi hoặc archive độc hại bằng fault injection. Không chạy code upstream. Không tạo GitHub repo, không ghi vào ~/Developer/ai-agent-toolkit và không cài vào cấu hình agent thật.

## Kiểm tra lệnh cagent

- PASS: list, help, từ chối ID không hỗ trợ; project mặc định là cwd có khoảng trắng.
- PASS: CLI cài/gỡ thật trong project tạm; global dry-run dùng HOME tạm.
- PASS: đăng ký symlink trên Mac, gọi được từ PATH và Zsh mới.
- Chỉ đăng ký CLI; chưa cài skill global hoặc vào project thật.

## Luồng clone → install.sh → cagent

- PASS: shell syntax; setup dry-run/hủy/xác nhận; clone path có khoảng trắng.
- PASS: giữ cấu hình shell cũ, thêm PATH khi thiếu, chạy lại không thêm trùng.
- PASS: gọi cagent qua PATH từ project khác; mặc định chỉ xem trước.
- PASS: từ chối ghi đè lệnh khác; bài kiểm tra cài/gỡ snapshot vẫn đạt.
- install.sh nay đăng ký CLI; menu cài skill cũ nằm ở scripts/install-skill.sh.

## Catalog 8 mục

- PASS: đủ 8 ID, info/source/docs cho từng mục, phân biệt snapshot và hướng dẫn.
- PASS: 4 đường cài/gỡ với archive tổng hợp; giữ executable bit; từ chối SHA-256 sai và giữ file người dùng lồng trong skill.
- PASS: archive thật của Impeccable, Hallmark và shadcn tải từ codeload theo commit, hash khớp catalog; cài/gỡ tại project tạm bằng archive đã tải. Không chạy script upstream.
- PASS: thư viện/MCP chỉ in hướng dẫn; --apply bị chặn; không sửa project.
- PASS: kiểm tra setup command và hồi quy UI UX Pro Max.
- Chưa kiểm tra: agent thực sự dùng các skill mới, engine/hook Impeccable, kiểm tra browser Hallmark, component shadcn, npm/init Astryx/Tailwind/Magic UI, token và kết nối Figma. Bốn mục thư viện/MCP chưa có tự động cài/gỡ.

## Motion/FX, 3D/Canvas và ảnh — catalog 16 mục

- PASS: 16 mục có mô tả, nguồn, docs và info; 6 đường snapshot, 10 đường hướng dẫn.
- PASS: kiểm tra tự động dùng archive tổng hợp cho cả 6 skill: cài/gỡ, executable bit, giữ file người dùng, từ chối hash sai; các hướng dẫn không áp dụng thay đổi.
- PASS: tải archive thật theo commit Remotion/GSAP, hash khớp catalog; cài/gỡ tại project tạm bằng archive đã tải. Reference remotion-create/remotion-render và LICENSE GSAP được giữ.
- PASS: kiểm tra đăng ký command, help/list và shell syntax.
- Chưa kiểm tra: render video/scene, agent dùng skill, thư viện npm/Python, model rembg, kết nối và add-on Blender. Không cài dependency, model hoặc skill vào global/project thật. GSAP chỉ cài Core; Remotion skill không đồng nghĩa runtime.

## Cài/gỡ cho ba agent và trạng thái riêng

- PASS: 16 mục × Codex/Claude Code/Gemini CLI × project/global (96 tổ hợp) bằng archive tổng hợp/thư mục tạm; dry-run, hủy, cài, gỡ, chặn ghi đè, bảo vệ file người dùng và từ chối hash sai.
- PASS: status phân biệt chưa cài/đã cài/đã sửa, hiển thị nguồn skill; Gemini nhận đích dùng chung .agents và chặn tạo bản trùng.
- PASS: 6 archive thật đã tải theo commit/hash catalog, cài/gỡ cho cả 3 agent (18 tổ hợp). Impeccable dùng native variant .agents/.claude/.gemini; UI UX Pro Max giữ nội dung và chuyển đường dẫn khi có; reference Remotion giữ nguyên. Không chạy mã upstream.
- PASS: 10 skill hướng dẫn toolkit được tạo thành SKILL.md, vượt quick_validate (YAML/name/description/body). PyYAML chỉ dùng trong môi trường uv tạm để chạy validator, không thêm dependency cho toolkit.
- PASS: hồi quy đăng ký cagent, menu/script cũ, UI UX Pro Max archive thật và shell syntax.
- Chưa kiểm chứng: tự nạp, kích hoạt và thực thi trong ứng dụng Codex/Claude/Gemini thật; runtime npm/Python, engine/hook, model hay kết nối MCP. Các mục trước đây chỉ hướng dẫn nay cài/gỡ skill hướng dẫn toolkit, không cài/gỡ runtime. Không ghi skill vào cấu hình agent thật.
