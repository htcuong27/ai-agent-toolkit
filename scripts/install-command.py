#!/usr/bin/env python3
"""Register the local CLI; never install skills as part of setup."""
import argparse
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description='Đăng ký cagent trên Mac; không cài skill.')
    parser.add_argument('--dry-run', action='store_true', help='Chỉ xem kế hoạch')
    parser.add_argument('--apply', action='store_true', help='Tương thích cách gọi cũ; vẫn xác nhận')
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / 'cagent'
    dest = Path.home() / '.local/bin/cagent'
    config = Path.home() / '.zshrc'
    path_line = 'export PATH="$HOME/.local/bin:$PATH"'
    if os.path.lexists(dest):
        if not dest.is_symlink() or dest.resolve() != source:
            raise ValueError('Đích đã tồn tại; không ghi đè: ' + str(dest))
    config_text = config.read_text() if config.exists() else ''
    needs_path = str(dest.parent) not in os.environ.get('PATH', '').split(os.pathsep) and path_line not in config_text
    print(f'Lệnh: {dest} -> {source}')
    print('------------------------------------------------------------------------------------')
    if needs_path:
        print('Thêm ~/.local/bin vào PATH trong ~/.zshrc (giữ nguyên nội dung cũ).')
    if args.dry_run:
        print('DRY-RUN: không sửa file.')
        return
    if input('Gõ INSTALL để đăng ký cagent: ').strip() != 'INSTALL':
        print('Đã hủy.')
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not os.path.lexists(dest):
        dest.symlink_to(source)
    if needs_path:
        with config.open('a') as handle:
            handle.write('\n# ai-agent-toolkit command\n' + path_line + '\n')
    print('------------------------------------------------------------------------------------')
    print('Đã đăng ký cagent. Mở Terminal mới hoặc chạy: export PATH="$HOME/.local/bin:$PATH"')
    print('------------------------------------------------------------------------------------')
    print('Giữ nguyên thư mục clone; cagent trỏ vào thư mục này.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, EOFError) as exc:
        print('Lỗi: ' + str(exc), file=sys.stderr)
        sys.exit(1)
