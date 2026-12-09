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
