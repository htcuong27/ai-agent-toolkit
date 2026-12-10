#!/usr/bin/env python3
"""Exercise each catalog route and installer using synthetic archives, never upstream code."""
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
assert len(catalog['skills']) == 16
assert len({x['id'] for x in catalog['skills']}) == 16
listing = subprocess.run([str(root / 'cagent'), 'list'], capture_output=True, text=True, check=True).stdout
blocks = listing.strip().split('\n\n')
assert [block.splitlines()[0] for block in blocks] == ['Design Skills', 'UI & Systems', 'Motion & FX', '3D & Canvas']
assert [len(block.splitlines()) - 1 for block in blocks] == [4, 4, 4, 4]
assert [line.strip().split()[0] for block in blocks for line in block.splitlines()[1:]] == [entry['id'] for entry in catalog['skills']]
spec = importlib.util.spec_from_file_location('installer', root / 'scripts/skill.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    project = base / 'project'
    project.mkdir()
    home = base / 'home'
    home.mkdir()
    env = dict(os.environ, HOME=str(home))
    for entry in catalog['skills']:
        info = subprocess.run([str(root / 'cagent'), 'info', entry['id']], cwd=project, env=env,
                              capture_output=True, text=True)
        assert info.returncode == 0 and entry['repository'] in info.stdout, info.stderr
        assert entry['description'].strip()
        assert info.stdout.splitlines()[1] == 'Mô tả: ' + entry['description']
        if entry['install_mode'] == 'guide':
            for extra, code in [([], 0), (['--apply'], 2), (['--global', '--apply'], 2)]:
                result = subprocess.run([str(root / 'cagent'), 'install', entry['id'], *extra],
                                        cwd=project, env=env, capture_output=True, text=True)
                assert result.returncode == code, result.stderr
            result = subprocess.run([str(root / 'cagent'), 'uninstall', entry['id'], '--apply'],
                                    cwd=project, env=env, capture_output=True, text=True)
            assert result.returncode == 2
            continue
        # A minimal archive at the pinned repo's expected paths verifies routing,
        # safe copy, executable permissions, integrity refusal and clean removal.
        repo, source = installer.SOURCES[entry['id']]
        archive_root = repo.split('/')[1] + '-' + entry['commit'] + '/'
        stream = io.BytesIO()
        with tarfile.open(fileobj=stream, mode='w:gz') as tar:
            for rel, data, mode in [('SKILL.md', b'---\nname: demo\n---\n', 0o644),
                                    ('scripts/search.py', b'# fixture, never execute\n', 0o755)]:
                member = tarfile.TarInfo(archive_root + source + '/' + rel)
                member.size, member.mode = len(data), mode
                tar.addfile(member, io.BytesIO(data))
        archive = stream.getvalue()
        modified = dict(entry, archive_sha256=hashlib.sha256(archive).hexdigest())
        test_root = base / entry['id']
        (test_root / 'catalog').mkdir(parents=True)
        catalog_path = test_root / 'catalog/skills.json'
        catalog_path.write_text(json.dumps({'skills': [modified]}))
        url = 'https://codeload.github.com/' + repo + '/tar.gz/' + entry['commit']
        def download(*args, **kwargs):
            response = io.BytesIO(archive)
            response.geturl = lambda: url
            return response
        argv = ['skill.py', 'install', '--skill', entry['id'], '--scope', 'project', '--project', str(project), '--apply']
        with patch.object(installer, 'ROOT', test_root), patch.object(sys, 'argv', argv), \
             patch('builtins.input', return_value='INSTALL'), patch.object(installer.urllib.request, 'urlopen', download), contextlib.redirect_stdout(io.StringIO()):
            installer.main()
            dest = project / '.agents/skills' / entry['id']
            assert (dest / 'SKILL.md').is_file()
            assert (dest / 'scripts/search.py').stat().st_mode & 0o111
            nested = dest / 'user-notes' / installer.MARKER
            nested.parent.mkdir()
            nested.write_text('preserve nested user file')
            argv[1] = 'uninstall'
            try:
                installer.main()
            except ValueError as exc:
                assert 'thay đổi' in str(exc)
            else:
                raise AssertionError('Nested user file was not protected')
            nested.unlink()
            nested.parent.rmdir()
            with patch('builtins.input', return_value='UNINSTALL'):
                installer.main()
            assert not dest.exists()
            argv[1] = 'install'
            modified['archive_sha256'] = '0' * 64
            catalog_path.write_text(json.dumps({'skills': [modified]}))
            try:
                installer.main()
            except ValueError as exc:
                assert 'SHA256' in str(exc)
            else:
                raise AssertionError('Bad digest accepted')
            assert not dest.exists()
    assert not list(home.iterdir())
    assert not list((project / '.agents/skills').iterdir())
print('PASS: 16 catalog routes; 6 skill installs/uninstalls, executable permissions and digest rejection; 10 guided routes never apply.')
