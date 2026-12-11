#!/usr/bin/env python3
"""Check clone → install → PATH command with isolated home and project."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    clone = base / 'clone with spaces'
    shutil.copytree(root, clone, ignore=shutil.ignore_patterns('.git', '__pycache__'))
    home = base / 'home'
    home.mkdir()
    config = home / '.zshrc'
    config.write_text('# existing user config\n')
    env = dict(os.environ, HOME=str(home))
    def setup(*args, answer='', success=True):
        r = subprocess.run([str(clone / 'install.sh'), *args], input=answer, text=True,
                           capture_output=True, env=env, cwd=base)
        assert (r.returncode == 0) == success, r.stdout + r.stderr
        return r.stdout
    setup('--dry-run')
    assert not (home / '.local').exists()
    setup(answer='no\n')
    assert not (home / '.local').exists()
    setup(answer='INSTALL\n')
    link = home / '.local/bin/cagent'
    assert link.resolve() == clone / 'cagent'
    assert config.read_text().startswith('# existing user config\n')
    before = config.read_text()
    setup(answer='INSTALL\n')
    assert config.read_text() == before
    env['PATH'] = str(link.parent) + os.pathsep + env['PATH']
    project = base / 'project'
    project.mkdir()
    for args in [(), ('--help',), ('list',), ('install', 'ui-ux-pro-max')]:
        r = subprocess.run(['cagent', *args], cwd=project, env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert 'ui-ux-pro-max' in r.stdout
        if args in [(), ('--help',)]:
            assert 'cagent install ui-ux-pro-max --agent antigravity --global --apply' in r.stdout
            assert 'cagent uninstall ui-ux-pro-max --apply' in r.stdout
            assert 'chỉ xem trước' in r.stdout
    assert not list(project.iterdir())
    link.unlink()
    link.write_text('another command')
    setup(answer='INSTALL\n', success=False)
    assert link.read_text() == 'another command'
print('------------------------------------------------------------------------------------')
print('PASS: setup dry-run/cancel/install/reinstall, PATH command, existing config preservation, collision refusal.')
