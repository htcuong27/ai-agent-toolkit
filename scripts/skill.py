#!/usr/bin/env python3
"""Copy pinned upstream skills or local guidance skills without running installers."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tarfile
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MARKER = '.ai-agent-toolkit.json'
AGENT_DIRS = {'codex': '.agents', 'claude': '.claude', 'gemini': '.gemini', 'antigravity': '.agents'}
SOURCES = {
    'ui-ux-pro-max': ('nextlevelbuilder/ui-ux-pro-max-skill', '.claude/skills/ui-ux-pro-max'),
    'impeccable': ('pbakaus/impeccable', '.agents/skills/impeccable'),
    'hallmark': ('Nutlope/hallmark', 'skills/hallmark'),
    'shadcn': ('shadcn-ui/ui', 'skills/shadcn'),
    'remotion': ('remotion-dev/skills', 'skills/remotion-best-practices'),
    'gsap': ('greensock/gsap-skills', 'skills/gsap-core'),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root):
    result = {}
    for p in root.rglob('*'):
        if p.is_symlink():
            raise ValueError('Từ chối symlink: ' + str(p))
        if p.is_file() and p != root / MARKER:
            result[str(p.relative_to(root))] = digest(p.read_bytes())
    return result


def destination(base, skill_id, agent, scope='project'):
    folder = '.gemini/config' if agent == 'antigravity' and scope == 'global' else AGENT_DIRS[agent]
    return base / folder / 'skills' / skill_id


def install_status(base, skill_id, agent, scope='project'):
    dest = destination(base, skill_id, agent, scope)
    shared = destination(base, skill_id, 'codex')
    if agent == 'gemini' and os.path.lexists(shared):
        return 'có qua .agents (ưu tiên)' if (shared / 'SKILL.md').is_file() else 'xung đột tại .agents'
    if not os.path.lexists(dest):
        return 'chưa cài'
    if dest.is_symlink():
        return 'có symlink ngoài toolkit'
    try:
        marker = dest / MARKER
        if marker.is_symlink():
            return 'có sẵn ngoài toolkit'
        saved = json.loads(marker.read_text())
        if isinstance(saved, dict) and saved.get('toolkit') == 'ai-agent-toolkit' and saved.get('destination') == str(dest):
            return 'đã cài' if inventory(dest) == saved.get('files') else 'đã cài, đã sửa'
    except (OSError, ValueError):
        pass
    return 'có sẵn ngoài toolkit'


def write_guidance(stage, spec):
    description = spec['description']
    frontmatter = f"---\nname: {spec['id']}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n"
    body = (
        f"\n# {spec['id']}\n\n"
        "Skill hướng dẫn do ai-agent-toolkit biên soạn từ nguồn bên dưới; không phải skill chính thức của upstream. "
        "Việc có skill này không có nghĩa thư viện, ứng dụng hay MCP đã được cài/kết nối.\n\n"
        f"{description}\n\n"
        "Áp dụng khi người dùng yêu cầu thiết lập hoặc làm việc với công cụ này. "
        "Chọn hướng dẫn phù hợp với framework/môi trường của project; dùng tài liệu nguồn để tra API chi tiết.\n\n"
        f"Nguồn: {spec['repository']}\nTài liệu: {spec['docs']}\n\n"
        f"## Điều kiện và phạm vi\n\n{spec['notice']}\n\n"
        f"## Thiết lập và sử dụng\n\n{spec['guide']}\n"
    )
    (stage / 'SKILL.md').write_text(frontmatter + body)


def extract_snapshot(stage, spec, agent):
    repo, source_path = SOURCES[spec['id']]
    if spec['repository'] != 'https://github.com/' + repo or spec['source_path'] != source_path:
        raise ValueError('Repository/source path không thuộc allowlist chính thức')
    if not re.fullmatch('[0-9a-f]{40}', spec['commit']):
        raise ValueError('Commit không hợp lệ')
    if spec['id'] == 'impeccable':
        source_path = AGENT_DIRS[agent] + '/skills/impeccable'
    url = 'https://codeload.github.com/' + repo + '/tar.gz/' + spec['commit']
    with urllib.request.urlopen(url, timeout=60) as response:
        if response.geturl() != url:
            raise ValueError('Từ chối chuyển hướng nguồn')
        archive = response.read(128 * 1024 * 1024 + 1)
    if len(archive) > 128 * 1024 * 1024 or digest(archive) != spec['archive_sha256']:
        raise ValueError('Archive quá lớn hoặc SHA256 không khớp')
    archive_root = repo.split('/')[1] + '-' + spec['commit'] + '/'
    prefix = archive_root + source_path + '/'
    total = 0
    with tarfile.open(fileobj=io.BytesIO(archive), mode='r:gz') as tar:
        for member in tar:
            if member.name in [archive_root + name for name in ('LICENSE', 'LICENSE.md', 'LICENSE.txt')]:
                if not member.isfile() or member.size > 1024 * 1024:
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
            target.chmod(0o755 if member.mode & 0o111 else 0o644)
    skill = stage / 'SKILL.md'
    if not skill.is_file() or (spec['id'] == 'ui-ux-pro-max' and not (stage / 'scripts/search.py').is_file()):
        raise ValueError('Thiếu cấu trúc skill bắt buộc')
    if spec['id'] == 'ui-ux-pro-max':
        skill.write_text(skill.read_text().replace('.claude/skills/ui-ux-pro-max', AGENT_DIRS[agent] + '/skills/ui-ux-pro-max'))


def add_gitignore_rule(path, rule):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError('Cần .gitignore là file thường: ' + str(path))
    with path.open('a+b') as handle:
        handle.seek(0)
        content = handle.read()
        entry = rule.encode('utf-8')
        if entry in content.splitlines():
            return
        newline = b'\r\n' if b'\r\n' in content else b'\n'
        separator = newline if content and not content.endswith(b'\n') else b''
        handle.write(separator + entry + newline)


def main():
    catalog = json.loads((ROOT / 'catalog/skills.json').read_text())
    specs = {item['id']: item for item in catalog['skills']}
    p = argparse.ArgumentParser(description='Cài/gỡ skill cho Codex, Claude Code, Gemini CLI và Antigravity; mặc định dry-run')
    p.add_argument('action', choices=['install', 'uninstall'])
    p.add_argument('--skill', choices=specs, default='ui-ux-pro-max')
    p.add_argument('--agent', choices=AGENT_DIRS, default='codex')
    p.add_argument('--scope', choices=['global', 'project'])
    p.add_argument('--project', type=Path)
    p.add_argument('--apply', action='store_true', help='Vẫn yêu cầu gõ xác nhận')
    a = p.parse_args()
    spec = specs[a.skill]
    if not re.fullmatch('[a-z0-9-]{1,63}', a.skill):
        raise ValueError('Skill ID không hợp lệ')
    if not a.scope:
        a.scope = {'1': 'global', '2': 'project'}.get(input('1) Global  2) Project [2]: ').strip() or '2')
        if not a.scope:
            p.error('Lựa chọn không hợp lệ')
    if a.scope == 'project':
        project = a.project or Path(input('Đường dẫn project có sẵn: ').strip()).expanduser()
        base = project.expanduser().resolve(strict=True)
        if not base.is_dir() or base in [Path.home().resolve(), Path('/')]:
            p.error('Cần thư mục project cụ thể, không phải home hoặc /')
    else:
        if a.project:
            p.error('--project chỉ dùng với --scope project')
        base = Path.home().resolve()
    dest = destination(base, a.skill, a.agent, a.scope)
    for path in (dest, *dest.parents):
        if path == base:
            break
        if path.is_symlink():
            raise ValueError('Từ chối đích symlink: ' + str(path))
    print('------------------------------------------------------------------------------------')
    print(f"{a.action}: {dest}\nAgent: {a.agent}\nNguồn tham chiếu: {spec['repository']}")
    print('------------------------------------------------------------------------------------')
    if spec['install_mode'] == 'snapshot':
        print(f"Skill upstream — commit: {spec['commit']}\nSHA256: {spec['archive_sha256']}")
    else:
        print('Skill hướng dẫn do toolkit tạo; chưa cài runtime/dependency hoặc kết nối MCP.')
    if a.scope == 'project' and a.agent in ('codex', 'antigravity'):
        print('Thư mục project dùng chung cho Codex, Antigravity và Gemini CLI.')
    if spec.get('notice'):
        print('Lưu ý: ' + spec['notice'])
    gitignore = base / '.gitignore' if a.action == 'install' and a.scope == 'project' else None
    if gitignore is not None:
        rule = '/' + dest.relative_to(base).as_posix() + '/'
        print(f'Git ignore: {gitignore} → {rule}')
    if a.action == 'install':
        if os.path.lexists(dest):
            raise ValueError('Đích đã tồn tại; không ghi đè')
        if a.agent == 'gemini' and os.path.lexists(destination(base, a.skill, 'codex')):
            raise ValueError('Gemini đã có bản qua .agents/skills (ưu tiên hơn .gemini); không tạo bản trùng. Kiểm tra bằng cagent list --agent gemini.')
    else:
        marker = dest / MARKER
        if not dest.is_dir() or not marker.is_file() or marker.is_symlink():
            raise ValueError('Không có manifest của toolkit tại đích chọn; từ chối gỡ')
        saved = json.loads(marker.read_text())
        if not isinstance(saved, dict) or saved.get('toolkit') != 'ai-agent-toolkit' or saved.get('destination') != str(dest):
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
        print('Đã gỡ đúng thư mục skill; giữ nguyên thư mục cha và runtime/dependency.')
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.toolkit-', dir=dest.parent) as tmp:
        stage = Path(tmp) / 'skill'
        stage.mkdir()
        if spec['install_mode'] == 'snapshot':
            extract_snapshot(stage, spec, a.agent)
        else:
            write_guidance(stage, spec)
        manifest = dict(toolkit='ai-agent-toolkit', version='0.1.0', agent=a.agent,
                        destination=str(dest), source=spec, files=inventory(stage))
        (stage / MARKER).write_text(json.dumps(manifest, indent=2) + '\n')
        if os.path.lexists(dest):
            raise ValueError('Đích vừa được tạo bởi tiến trình khác; dừng')
        stage.rename(dest)
        if gitignore is not None:
            try:
                add_gitignore_rule(gitignore, rule)
            except (OSError, ValueError):
                dest.rename(stage)
                raise
    print('------------------------------------------------------------------------------------')
    print('Đã cài skill. Không có script upstream hoặc dependency installer nào được chạy.')
    print('------------------------------------------------------------------------------------')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, EOFError, tarfile.TarError) as exc:
        print('Lỗi: ' + str(exc), file=sys.stderr)
        sys.exit(1)
