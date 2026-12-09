#!/usr/bin/env python3
"""Pinned, copy-only skill installer. Python 3.9+, standard library only."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MARKER = '.ai-agent-toolkit.json'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def inventory(root):
    result = {}
    for p in root.rglob('*'):
        if p.is_symlink():
            raise ValueError('Từ chối symlink: ' + str(p))
        if p.is_file() and p.name != MARKER:
            result[str(p.relative_to(root))] = digest(p.read_bytes())
    return result

def main():
    p = argparse.ArgumentParser(description='UI UX Pro Max / Codex; mặc định dry-run')
    p.add_argument('action', choices=['install', 'uninstall'])
    p.add_argument('--scope', choices=['global', 'project'])
    p.add_argument('--project', type=Path)
    p.add_argument('--apply', action='store_true', help='Vẫn yêu cầu gõ xác nhận')
    a = p.parse_args()
    if not a.scope:
        a.scope = {'1': 'global', '2': 'project'}.get(input('1) Global  2) Project [2]: ').strip() or '2')
        if not a.scope:
            p.error('Lựa chọn không hợp lệ')
    if a.scope == 'project':
        project = a.project or Path(input('Đường dẫn project có sẵn: ').strip()).expanduser()
        project = project.expanduser().resolve(strict=True)
        if not project.is_dir() or project == Path.home().resolve() or project == Path('/'):
            p.error('Cần thư mục project cụ thể, không phải home hoặc /')
        base = project
    else:
        if a.project:
            p.error('--project chỉ dùng với --scope project')
        base = Path.home().resolve()
    dest = base / '.agents/skills/ui-ux-pro-max'
    for path in [base / '.agents', base / '.agents/skills', dest]:
        if path.is_symlink():
            raise ValueError('Từ chối đích symlink: ' + str(path))
    spec = json.loads((ROOT / 'catalog/skills.json').read_text())['skills'][0]
    if spec['repository'] != 'https://github.com/nextlevelbuilder/ui-ux-pro-max-skill':
        raise ValueError('Repository không thuộc allowlist chính thức')
    if len(spec['commit']) != 40 or any(c not in '0123456789abcdef' for c in spec['commit']):
        raise ValueError('Commit không hợp lệ')
    print(f"{a.action}: {dest}\nNguồn: {spec['repository']}\nCommit: {spec['commit']}\nSHA256: {spec['archive_sha256']}")
    if a.action == 'install':
        if os.path.lexists(dest):
            raise ValueError('Đích đã tồn tại; không ghi đè')
    else:
        marker = dest / MARKER
        if not dest.is_dir() or not marker.is_file() or marker.is_symlink():
            raise ValueError('Không có manifest của toolkit; từ chối gỡ')
        saved = json.loads(marker.read_text())
        if saved.get('toolkit') != 'ai-agent-toolkit' or saved.get('destination') != str(dest):
            raise ValueError('Manifest không khớp đích')
        if inventory(dest) != saved.get('files'):
            raise ValueError('Skill đã thay đổi; giữ nguyên để bạn sao lưu/kiểm tra thủ công')
    if not a.apply:
        print('DRY-RUN: không tải, không tạo/xóa file. Dùng --apply để chạy có xác nhận.')
        return
    if input('Gõ chính xác ' + a.action.upper() + ' để xác nhận: ') != a.action.upper():
        print('Đã hủy.')
        return
    if a.action == 'uninstall':
        shutil.rmtree(dest)
        print('Đã gỡ đúng thư mục skill; giữ nguyên thư mục cha.')
        return
    url = 'https://codeload.github.com/nextlevelbuilder/ui-ux-pro-max-skill/tar.gz/' + spec['commit']
    with urllib.request.urlopen(url, timeout=60) as response:
        if response.geturl() != url:
            raise ValueError('Từ chối chuyển hướng nguồn')
        archive = response.read(32 * 1024 * 1024 + 1)
    if len(archive) > 32 * 1024 * 1024 or digest(archive) != spec['archive_sha256']:
        raise ValueError('Archive quá lớn hoặc SHA256 không khớp')
    prefix = 'ui-ux-pro-max-skill-' + spec['commit'] + '/.claude/skills/ui-ux-pro-max/'
    # Stage beside destination for an atomic rename; never execute upstream files.
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.toolkit-', dir=dest.parent) as tmp:
        stage = Path(tmp) / 'skill'
        stage.mkdir()
        total = 0
        with tarfile.open(fileobj=io.BytesIO(archive), mode='r:gz') as tar:
            for member in tar:
                if member.name == 'ui-ux-pro-max-skill-' + spec['commit'] + '/LICENSE':
                    if not member.isfile():
                        raise ValueError('LICENSE không hợp lệ')
                    (stage / 'LICENSE.upstream').write_bytes(tar.extractfile(member).read())
                    continue
                if not member.name.startswith(prefix):
                    continue
                rel = Path(member.name[len(prefix):])
                if rel.is_absolute() or '..' in rel.parts:
                    raise ValueError('Đường dẫn archive không an toàn')
                if member.isdir():
                    continue
                if not member.isfile():
                    raise ValueError('Từ chối link/special file trong archive')
                total += member.size
                if total > 64 * 1024 * 1024:
                    raise ValueError('Nội dung giải nén quá lớn')
                target = stage / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(tar.extractfile(member).read())
        skill = stage / 'SKILL.md'
        if not skill.is_file() or not (stage / 'scripts/search.py').is_file():
            raise ValueError('Thiếu cấu trúc skill bắt buộc')
        skill.write_text(skill.read_text().replace('.claude/skills/ui-ux-pro-max', '.agents/skills/ui-ux-pro-max'))
        manifest = dict(toolkit='ai-agent-toolkit', version='0.1.0', destination=str(dest), source=spec, files=inventory(stage))
        (stage / MARKER).write_text(json.dumps(manifest, indent=2) + '\n')
        if os.path.lexists(dest):
            raise ValueError('Đích vừa được tạo bởi tiến trình khác; dừng')
        stage.rename(dest)
    print('Đã cài. Không có script upstream nào được chạy.')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, EOFError, tarfile.TarError) as exc:
        print('Lỗi: ' + str(exc), file=sys.stderr)
        sys.exit(1)
