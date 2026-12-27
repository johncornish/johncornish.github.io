import os
import tempfile
import unittest
from publish import Path, publish, dt, json


class Queue(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(tmp.name)
        for folder in ('_posts', '_staged', '_data'):
            Path(folder).mkdir()
        Path('_data/publication.json').write_text('{}')
        self.now = dt.datetime(2026, 12, 28, 14, tzinfo=dt.timezone.utc)
        self.body = '---\nlayout: post\ntitle: Example\n---\nHello\n'

    def test_order_date_and_retry(self):
        Path('_staged/10-next.md').write_text(self.body)
        Path('_staged/2-first.md').write_text(self.body.replace('layout:', 'date: 2020-01-01\nlayout:'))
        publish(self.now)
        publish(self.now)
        self.assertIn('date: 2026-12-28 07:00:00 -0700', Path('_posts/2026-12-28-first.md').read_text())
        self.assertEqual(json.loads(Path('_data/publication.json').read_text())['remaining'], 1)
        publish(self.now + dt.timedelta(days=7))
        self.assertIn('date: 2027-01-04', Path('_posts/2027-01-04-next.md').read_text())

    def test_optional_prefix_and_denver_midnight(self):
        for name in ['0-first.md', '12second.md', 'Third Title.md']:
            Path('_staged', name).write_text(self.body)
        for i, name in enumerate(['first.md', 'second.md', 'Third Title.md']):
            now = dt.datetime(2027, 7, 6, 5, 59, tzinfo=dt.timezone.utc) + dt.timedelta(weeks=i)
            publish(now)
            date = (now - dt.timedelta(days=1)).date()
            post = Path('_posts', f'{date}-{name}').read_text()
            self.assertIn(f'date: {date} 23:59:00 -0600', post)
            self.assertIn('title: Example', post)

    def test_empty_and_duplicate(self):
        publish(self.now)
        for name in ['01-a.md', '1-b.md']:
            Path('_staged', name).write_text(self.body)
        with self.assertRaises(ValueError):
            publish(self.now)
        self.assertFalse(list(Path('_posts').iterdir()))

if __name__ == "__main__":
    unittest.main()
