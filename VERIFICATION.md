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
