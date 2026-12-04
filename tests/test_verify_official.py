import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from verify_official import verify


class PublisherCatalogueTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(ROOT / '.agents', self.root / '.agents')
        shutil.copytree(ROOT / 'licenses', self.root / 'licenses')
        shutil.copy2(ROOT / 'skills.lock.json', self.root)
        self.skills = self.root / '.agents' / 'skills'

    def test_verified_catalogue(self):
        count, files = verify(self.root)
        self.assertEqual(count, len(list(self.skills.iterdir())))
        self.assertGreaterEqual(files, count)

    def test_unlisted_folder_rejected(self):
        (self.skills / 'local-wrapper').mkdir()
        with self.assertRaisesRegex(ValueError, 'inventory differs'):
            verify(self.root)

    def test_modified_upstream_file_rejected(self):
        (self.skills / 'frontend-design' / 'SKILL.md').write_text('local rewrite')
        with self.assertRaisesRegex(ValueError, 'modes differ'):
            verify(self.root)

    def test_missing_support_file_rejected(self):
        (self.skills / 'frontend-design' / 'LICENSE.txt').unlink()
        with self.assertRaisesRegex(ValueError, 'modes differ'):
            verify(self.root)

    def test_license_tampering_rejected(self):
        (self.root / 'licenses' / 'vercel-labs--skills' / 'LICENSE').write_text('modified')
        with self.assertRaisesRegex(ValueError, 'notice differs'):
            verify(self.root)

    def test_symlink_rejected(self):
        (self.skills / 'frontend-design' / 'unlisted.md').symlink_to('SKILL.md')
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            verify(self.root)
