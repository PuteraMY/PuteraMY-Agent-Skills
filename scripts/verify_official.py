#!/usr/bin/env python3
"""Verify the active catalogue against pinned publisher folders and notices."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
PUBLISHERS = {
    'anthropics/skills', 'cloudflare/security-audit-skill', 'emilkowalski/skills',
    'greensock/gsap-skills', 'obra/superpowers', 'vercel-labs/skills',
}


def safe_path(path):
    parts = PurePosixPath(path)
    return bool(parts.parts) and not parts.is_absolute() and '..' not in parts.parts


def fingerprint(path):
    if not path.is_file() or path.is_symlink():
        raise ValueError(f'Not a regular file: {path}')
    return {'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'executable': bool(path.stat().st_mode & 0o111)}


def inventory(folder):
    if not folder.is_dir() or folder.is_symlink():
        raise ValueError(f'Not a regular directory: {folder}')
    paths = list(folder.rglob('*'))
    if any(p.is_symlink() for p in paths):
        raise ValueError(f'Symlink in skill: {folder}')
    return {p.relative_to(folder).as_posix(): fingerprint(p)
            for p in paths if not p.is_dir()}


def verify(root, upstream_root=None):
    data = json.loads((root / 'skills.lock.json').read_text(encoding='utf-8'))
    skills = data['skills']
    if data['version'] != 1 or not skills:
        raise ValueError('Missing or unsupported catalogue')
    active = root / '.agents' / 'skills'
    if active.is_symlink() or {p.name for p in active.iterdir()} != set(skills):
        raise ValueError('Active skill inventory differs from the publisher lock')
    ids = set()
    for name, item in skills.items():
        url, rev, path = (item[k] for k in ('url', 'revision', 'path'))
        publisher = url.removeprefix('https://github.com/')
        if (url != 'https://github.com/' + publisher or publisher not in PUBLISHERS
                or not re.fullmatch(r'[0-9a-f]{40}', rev) or not safe_path(path)
                or not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name)
                or item['license'] not in {'MIT', 'Apache-2.0'}):
            raise ValueError(f'Unapproved or unpinned upstream: {name}')
        ident = (url, path)
        if ident in ids:
            raise ValueError(f'Duplicate upstream skill: {name}')
        ids.add(ident)
        local = inventory(active / name)
        if 'SKILL.md' not in local or local != item['files']:
            raise ValueError(f'File inventory, hashes or modes differ: {name}')
        if not item['legal']:
            raise ValueError(f'Missing publisher license: {name}')
        for rel, expected in item['legal'].items():
            prefix = 'licenses/' + publisher.replace('/', '--') + '/'
            if not safe_path(rel) or not rel.startswith(prefix) or fingerprint(root / rel) != expected:
                raise ValueError(f'Publisher license or notice differs: {name}')
        if upstream_root:
            repo = upstream_root / publisher
            def git(*args):
                return subprocess.check_output(['git', '-C', str(repo), *args])
            if git('rev-parse', 'HEAD').decode().strip() != rev:
                raise ValueError(f'Wrong upstream revision: {publisher}')
            upstream = inventory(repo / path)
            tracked = set(git('ls-tree', '-r', '--name-only', rev, path).decode().splitlines())
            if upstream != local or tracked != {f'{path}/{f}' for f in local}:
                raise ValueError(f'Publisher folder mismatch: {name}')
            # Check committed blobs, not merely the upstream checkout contents.
            for rel, expected in local.items():
                if hashlib.sha256(git('show', f'{rev}:{path}/{rel}')).hexdigest() != expected['sha256']:
                    raise ValueError(f'Publisher blob mismatch: {name}/{rel}')
            for rel, expected in item['legal'].items():
                filename = Path(rel).name
                upstream_rel = f'{path}/{filename}' if filename == 'LICENSE.txt' else filename
                if hashlib.sha256(git('show', f'{rev}:{upstream_rel}')).hexdigest() != expected['sha256']:
                    raise ValueError(f'Publisher legal blob mismatch: {name}/{filename}')
    return len(skills), sum(len(item['files']) for item in skills.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream-root', type=Path, help='Pinned checkouts at OWNER/REPO')
    args = parser.parse_args()
    try:
        count, files = verify(ROOT, args.upstream_root)
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f'FAIL: {exc}')
    check = 'original publisher checkouts' if args.upstream_root else 'publisher lock'
    print(f'PASS: {count} active publisher skills, {files} files checked against {check}.')
