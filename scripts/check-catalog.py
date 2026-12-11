#!/usr/bin/env python3
"""Check every skill, agent and scope without executing upstream code."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
from unittest.mock import patch

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / 'catalog/skills.json').read_text())
assert len(catalog['skills']) == len({x['id'] for x in catalog['skills']}) == 16
module_spec = importlib.util.spec_from_file_location('installer', root / 'scripts/skill.py')
installer = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(installer)

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    project, home = base / 'project', base / 'home'
    project.mkdir()
    home.mkdir()
    env = dict(os.environ, HOME=str(home), PYTHONDONTWRITEBYTECODE='1')
    for agent in installer.AGENT_DIRS:
        listing = subprocess.run([str(root / 'cagent'), 'list', '--agent', agent], cwd=project,
                                 env=env, capture_output=True, text=True, check=True).stdout
        blocks = listing.strip().split('\n\n')[1:5]
        assert [b.splitlines()[0] for b in blocks] == ['Design Skills', 'UI & Systems', 'Motion & FX', '3D & Canvas']
        assert [len(b.splitlines()) - 2 for b in blocks] == [4, 4, 4, 4]
        assert [line.strip().split()[1] for b in blocks for line in b.splitlines()[2:]] == [x['id'] for x in catalog['skills']]
        assert listing.count('chưa cài') == 16
    for entry in catalog['skills']:
        assert entry['description'].strip()
        info = subprocess.run([str(root / 'cagent'), 'info', entry['id'], '--agent', 'claude'],
                              cwd=project, env=env, capture_output=True, text=True, check=True).stdout
        assert info.splitlines()[1] == 'Mô tả: ' + entry['description']
        assert entry['repository'] in info and '--agent claude --apply' in info
        if entry['install_mode'] == 'snapshot':
            repo, source = installer.SOURCES[entry['id']]
            archive_root = repo.split('/')[1] + '-' + entry['commit'] + '/'
            stream = io.BytesIO()
            source_paths = [source] if entry['id'] != 'impeccable' else [d + '/skills/impeccable' for d in dict.fromkeys(installer.AGENT_DIRS.values())]
            with tarfile.open(fileobj=stream, mode='w:gz') as tar:
                for source_path in source_paths:
                    body = b'---\nname: demo\n---\n.claude/skills/ui-ux-pro-max\n' if entry['id'] == 'ui-ux-pro-max' else source_path.encode()
                    for rel, data, mode in [('SKILL.md', body, 0o644), ('scripts/search.py', b'# never execute\n', 0o755)]:
                        member = tarfile.TarInfo(archive_root + source_path + '/' + rel)
                        member.size, member.mode = len(data), mode
                        tar.addfile(member, io.BytesIO(data))
            archive = stream.getvalue()
            entry = dict(entry, archive_sha256=hashlib.sha256(archive).hexdigest())
            url = 'https://codeload.github.com/' + repo + '/tar.gz/' + entry['commit']
        test_root = base / entry['id']
        (test_root / 'catalog').mkdir(parents=True)
        catalog_path = test_root / 'catalog/skills.json'
        catalog_path.write_text(json.dumps({'skills': [entry]}))
        for agent in installer.AGENT_DIRS:
            for scope, target_base in [('project', project), ('global', home)]:
                def download(*args, **kwargs):
                    assert entry['install_mode'] == 'snapshot', 'Local skill must not download anything'
                    assert args[0] == url
                    response = io.BytesIO(archive)
                    response.geturl = lambda: url
                    return response
                argv = ['skill.py', 'install', '--skill', entry['id'], '--agent', agent, '--scope', scope]
                if scope == 'project':
                    argv += ['--project', str(project)]
                dest = installer.destination(target_base, entry['id'], agent, scope)
                with patch.object(installer, 'ROOT', test_root), patch.object(sys, 'argv', argv), \
                     patch.dict(os.environ, env), patch.object(installer.urllib.request, 'urlopen', download), \
                     contextlib.redirect_stdout(io.StringIO()):
                    gitignore = target_base / '.gitignore'
                    before = gitignore.read_bytes() if gitignore.exists() else None
                    installer.main()
                    assert not dest.exists()  # Dry-run.
                    assert (gitignore.read_bytes() if gitignore.exists() else None) == before
                    argv.append('--apply')
                    with patch('builtins.input', return_value='no'):
                        installer.main()
                    assert not dest.exists()
                    with patch('builtins.input', return_value='INSTALL'):
                        installer.main()
                    if scope == 'project':
                        rule = ('/' + dest.relative_to(target_base).as_posix() + '/').encode()
                        assert gitignore.read_bytes().splitlines().count(rule) == 1
                    else:
                        assert not gitignore.exists()
                    body = (dest / 'SKILL.md').read_text()
                    if entry['install_mode'] == 'snapshot':
                        assert (dest / 'scripts/search.py').stat().st_mode & 0o111
                        if entry['id'] == 'ui-ux-pro-max':
                            assert installer.AGENT_DIRS[agent] + '/skills/ui-ux-pro-max' in body
                        if entry['id'] == 'impeccable':
                            assert installer.AGENT_DIRS[agent] + '/skills/impeccable' in body
                    else:
                        assert body.startswith('---\nname: ' + entry['id'] + '\ndescription: ')
                        assert entry['docs'] in body and entry['guide'] in body
                        assert 'không phải skill chính thức' in body
                    assert installer.install_status(target_base, entry['id'], agent, scope) == 'đã cài'
                    try:
                        installer.main()
                    except ValueError as exc:
                        assert 'đã tồn tại' in str(exc)
                    else:
                        raise AssertionError('Overwrite accepted')
                    nested = dest / 'user-notes' / installer.MARKER
                    nested.parent.mkdir()
                    nested.write_text('preserve user file')
                    assert installer.install_status(target_base, entry['id'], agent, scope) == 'đã cài, đã sửa'
                    argv[1] = 'uninstall'
                    try:
                        installer.main()
                    except ValueError as exc:
                        assert 'thay đổi' in str(exc)
                    else:
                        raise AssertionError('User data not protected')
                    nested.unlink()
                    nested.parent.rmdir()
                    argv.remove('--apply')
                    installer.main()
                    assert dest.exists()
                    argv.append('--apply')
                    with patch('builtins.input', return_value='UNINSTALL'):
                        installer.main()
                    assert not dest.exists()
                    assert installer.install_status(target_base, entry['id'], agent, scope) == 'chưa cài'
                    if entry['install_mode'] == 'snapshot':
                        wrong = dict(entry, archive_sha256='0' * 64)
                        catalog_path.write_text(json.dumps({'skills': [wrong]}))
                        argv[1] = 'install'
                        with patch('builtins.input', return_value='INSTALL'):
                            try:
                                installer.main()
                            except ValueError as exc:
                                assert 'SHA256' in str(exc)
                            else:
                                raise AssertionError('Bad digest accepted')
                        catalog_path.write_text(json.dumps({'skills': [entry]}))
    assert installer.destination(home, 'motion', 'antigravity', 'global') == home / '.gemini/config/skills/motion'
    assert installer.destination(project, 'motion', 'antigravity') == installer.destination(project, 'motion', 'codex')
    # Gemini's shared alias must not be reported absent or overwritten.
    alias = installer.destination(project, 'motion', 'codex')
    alias.mkdir(parents=True)
    (alias / 'SKILL.md').write_text('existing shared skill')
    assert installer.install_status(project, 'motion', 'gemini') == 'có qua .agents (ưu tiên)'
    r = subprocess.run([str(root / 'cagent'), 'install', 'motion', '--agent', 'gemini', '--apply'],
                       input='INSTALL\n', cwd=project, env=env, capture_output=True, text=True)
    assert r.returncode != 0 and 'đã có bản qua .agents' in r.stderr
    assert (alias / 'SKILL.md').read_text() == 'existing shared skill'
    (alias / 'SKILL.md').unlink()
    assert installer.install_status(project, 'motion', 'gemini') == 'xung đột tại .agents'
    assert not installer.destination(project, 'motion', 'gemini').exists()
    assert not list(home.rglob('SKILL.md'))
print('------------------------------------------------------------------------------------')
print('PASS: 16 skills × 4 agents × 2 scopes; dry-run/cancel/install/uninstall, variants, status, data protection, digest rejection and Gemini alias protection.')
