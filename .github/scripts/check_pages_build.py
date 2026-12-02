"""Compare legacy GitHub Pages output with base; keep build tooling off the site."""
import argparse
import io
from pathlib import Path
import subprocess
import tarfile
import tempfile

IMAGE = 'jekyll/jekyll@sha256:9508bf70bae1340bf50535c9fa122d09b73ca592a8978c6657c0508f59da8c3d'
APPROVED = {'redirectproof/privacy/index.html', 'redirectproof/support/index.html'}
BUILD = r'''
set -eu
mkdir /tmp/site
cd /tmp/site
tar xf -
cd /tmp
printf 'source "https://rubygems.org"\ngroup :jekyll_plugins do\n  gem "github-pages", "= 232"\nend\n' > Gemfile
printf 'url: https://pinestable.github.io\nrepository: pinestable/pinestable.github.io\ntheme: jekyll-theme-primer\n' > pages.yml
config=/tmp/pages.yml
if [ -f /tmp/site/_config.yml ]; then config="$config,/tmp/site/_config.yml"; fi
bundle exec jekyll build --safe --source /tmp/site --destination /tmp/output --config "$config" >&2
cd /tmp/output
tar cf - .
'''


def build(source, destination):
    # Streams work with both local and remote Docker daemons; no host mounts.
    archive = io.BytesIO()
    with tarfile.open(fileobj=archive, mode='w') as tar:
        for path in sorted(source.iterdir()):
            if path.name != '.git':
                tar.add(path, arcname=path.name)
    result = subprocess.run(
        ['docker', 'run', '--rm', '-i', '--entrypoint', 'sh',
         IMAGE, '-c', BUILD], input=archive.getvalue(), stdout=subprocess.PIPE,
        check=True)
    files = {}
    with tarfile.open(fileobj=io.BytesIO(result.stdout)) as tar:
        for member in tar.getmembers():
            if member.isfile():
                name = member.name.removeprefix('./')
                files[name] = tar.extractfile(member).read()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / 'inventory.txt').write_text('\n'.join(sorted(files)) + '\n')
    return files


def check(base, head, source):
    added, removed = set(head) - set(base), set(base) - set(head)
    print('Build inventory delta:', flush=True)
    for name in sorted(added):
        print('+ ' + name, flush=True)
    for name in sorted(removed):
        print('- ' + name, flush=True)
    if added != APPROVED or removed:
        raise SystemExit('FAIL: build must add only the two approved pages and remove nothing')
    # The existing published test script changes to read the relocated fixtures.
    # All other existing output, including test data and site assets, stays exact.
    changed = {name for name in base if base[name] != head[name]}
    if changed - {'tests/test_static_pages.py'}:
        raise SystemExit('FAIL: existing output changed: ' + repr(sorted(changed)))
    for name in APPROVED | {'tests/test_static_pages.py'}:
        if head[name] != (source / name).read_bytes():
            raise SystemExit('FAIL: built bytes differ from source: ' + name)
    print('PASS legacy Jekyll inventory, existing output and approved page bytes')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', required=True, help='Git base commit to build')
    parser.add_argument('--source', type=Path, default=Path.cwd())
    parser.add_argument('--evidence', type=Path, required=True, help='Outside the source tree')
    args = parser.parse_args()
    source = args.source.resolve()
    evidence = args.evidence.resolve()
    if evidence == source or source in evidence.parents:
        parser.error('evidence must be outside the source tree')
    with tempfile.TemporaryDirectory() as tmp:
        base_source = Path(tmp).resolve()
        archive = subprocess.check_output(['git', '-C', str(source), 'archive', args.base])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            for member in tar.getmembers():
                path = base_source / member.name
                if path.resolve() != base_source and base_source not in path.resolve().parents:
                    raise SystemExit('Unsafe archive path')
                if member.isfile():
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(tar.extractfile(member).read())
        base = build(base_source, evidence / 'base')
        head = build(source, evidence / 'head')
        check(base, head, source)


if __name__ == '__main__':
    main()
