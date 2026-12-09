#!/usr/bin/env python3
"""Integration checks isolated from real agent configurations."""
import os
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    home = base / 'home'
    home.mkdir()
    project = base / 'project with spaces'
    project.mkdir()
    env = dict(os.environ, HOME=str(home), PYTHONDONTWRITEBYTECODE='1')
    def run(action='install', args=(), answer='', success=True):
        command = [str(root / 'scripts' / (action + '-skill.sh')), '--scope', 'project', '--project', str(project), *args]
        r = subprocess.run(command, input=answer, text=True, capture_output=True, env=env)
        assert (r.returncode == 0) == success, r.stdout + r.stderr
        return r.stdout + r.stderr
    dest = project / '.agents/skills/ui-ux-pro-max'
    assert 'DRY-RUN' in run()
    assert not (project / '.agents').exists()
    run(args=['--apply'], answer='no\n')
    assert not dest.exists()
    run(args=['--apply'], answer='INSTALL\n')
    assert (dest / 'SKILL.md').is_file()
    assert (dest / 'LICENSE.upstream').is_file()
    run(success=False)  # Never overwrite.
    run('uninstall')
    assert dest.exists()
    (dest / 'added.txt').write_text('preserve me')
    run('uninstall', args=['--apply'], answer='UNINSTALL\n', success=False)
    assert (dest / 'added.txt').exists()
    (dest / 'added.txt').unlink()
    run('uninstall', args=['--apply'], answer='UNINSTALL\n')
    assert not dest.exists()
    dest.mkdir()
    run('uninstall', success=False)  # Unowned directory.
    dest.rmdir()
    dest.symlink_to(home, target_is_directory=True)
    run(success=False)
    assert not list(home.iterdir())
    print('PASS: dry-run, cancellation, pinned download/install, no overwrite, uninstall dry-run, modified/unowned protection, clean uninstall, symlink refusal; real home untouched.')
