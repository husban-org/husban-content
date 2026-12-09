import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / '.github/scripts/build_index.py'


class ArticlePublishing(unittest.TestCase):
    def test_published_index(self):
        self.assertTrue((ROOT / '.nojekyll').is_file())
        with tempfile.TemporaryDirectory() as directory:
            site = Path(directory)
            shutil.copytree(ROOT / 'articles', site / 'articles')
            if (ROOT / 'index.json').exists():
                shutil.copyfile(ROOT / 'index.json', site / 'index.json')
            subprocess.run([sys.executable, SCRIPT], cwd=site, check=True)
            original = json.loads((site / 'index.json').read_text())
            self.assertTrue(original['articles'])
            article = site / 'articles' / 'sample-markdown.md'
            article.write_text('---\ntitle: Sample\n---\n## Published heading\n', encoding='utf-8')
            subprocess.run([sys.executable, SCRIPT], cwd=site, check=True)
            index_bytes = (site / 'index.json').read_bytes()
            index = json.loads(index_bytes)
            entry = next(a for a in index['articles'] if a['id'] == 'sample-markdown')
            self.assertEqual(entry['file'], 'articles/sample-markdown.md')
            self.assertIn('## Published heading', (site / entry['file']).read_text())
            self.assertTrue(all((site / a['file']).is_file() for a in index['articles']))
            self.assertEqual(len({a['id'] for a in index['articles']}), len(index['articles']))
            subprocess.run([sys.executable, SCRIPT], cwd=site, check=True)
            self.assertEqual((site / 'index.json').read_bytes(), index_bytes)


if __name__ == '__main__':
    unittest.main()
