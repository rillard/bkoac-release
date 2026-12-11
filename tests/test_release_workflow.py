"""Run the workflow's draft step against local assets and an offline GitHub CLI."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / '.github/workflows/release.yml'
ASSETS = ('BKOAC-macOS-arm64.dmg', 'BKOAC-Windows-x64.zip')
FAKE_GH = """
import os
import json
from pathlib import Path
import sys

args = sys.argv[1:]
assert os.environ['GH_REPO'] == 'rillard/bkoac-release'
with Path('calls').open('a') as log:
    print(json.dumps(args), file=log)
if args[0] == 'api':
    assert args == ['api', '--paginate', '--slurp', 'repos/rillard/bkoac-release/releases?per_page=100']
    print(Path('releases').read_text())
elif args[:2] in (['release', 'upload'], ['release', 'create']):
    assert args[2] == 'v2'
    assert all(Path(arg).stat().st_size for arg in args[3:7])
else:
    raise AssertionError(args)
"""


@unittest.skipUnless(os.name == 'posix' and shutil.which('bash'), 'Requires Bash')
class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        gh = self.root / 'gh'
        gh.write_text(f'#!{sys.executable}\n' + FAKE_GH)
        gh.chmod(0o755)
        for name in ASSETS:
            data = name.encode()
            digest = hashlib.sha256(data).hexdigest()
            (self.root / name).write_bytes(data)
            newline = '\r\n' if name.endswith('.zip') else '\n'
            (self.root / (name + '.sha256')).write_bytes(f'{digest}  {name}{newline}'.encode())
        step = WORKFLOW.read_text().split('      - name: Create or refresh draft\n')[1]
        self.script = textwrap.dedent(step.split('        run: |\n')[1])

    def run_step(self, pages):
        (self.root / 'releases').write_text(json.dumps(pages))
        env = dict(os.environ, PATH=f'{self.root}:{os.environ["PATH"]}',
                   GH_REPO='rillard/bkoac-release', RELEASE_TAG='v2', GITHUB_SHA='a' * 40)
        result = subprocess.run(['bash', '-c', self.script], cwd=self.root, env=env,
                                text=True, capture_output=True)
        log = self.root / 'calls'
        calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        return result, calls

    def test_new_version_creates_draft_on_public_commit(self):
        result, calls = self.run_step([[{'tag_name': 'v1', 'draft': True}]])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[1][:3], ['release', 'create', 'v2'])
        self.assertEqual(set(calls[1][3:7]), {*ASSETS, *(name + '.sha256' for name in ASSETS)})
        self.assertIn('--draft', calls[1])
        self.assertEqual(calls[1][calls[1].index('--target') + 1], 'a' * 40)

    def test_existing_draft_receives_new_files(self):
        result, calls = self.run_step([[], [{'tag_name': 'v2', 'draft': True}]])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[1][:3], ['release', 'upload', 'v2'])
        self.assertIn('--clobber', calls[1])

    def test_existing_public_release_is_preserved(self):
        result, calls = self.run_step([[{'tag_name': 'v2', 'draft': False}]])
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(len(calls), 1)
        self.assertIn('already published', result.stderr)

    def test_corrupt_package_fails_before_release_changes(self):
        (self.root / ASSETS[1]).write_bytes(b'changed')
        result, calls = self.run_step([])
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(calls, [])


if __name__ == '__main__':
    unittest.main()
