"""Local standard-library checks. No service calls, installation, or publishing."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / 'skills/reference-to-website/scripts/experiment.py'


class RecordHelperTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def run_helper(self, *args, success=True):
        result = subprocess.run([sys.executable, str(HELPER), *map(str, args)],
                                text=True, encoding='utf-8', capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result

    def test_chinese_capture_and_tamper_detection(self):
        run = self.root / '中文记录'
        source = self.root / '审查.txt'
        source.write_text('问题：空状态材质是否一致？\n结果：尚待浏览器检查。\n', encoding='utf-8')
        self.run_helper('init', run)
        self.run_helper('capture', run, '--kind', 'review', '--file', source,
                        '--note', '中文来源；实际记录；不代表人类认可')
        ledger = json.loads((run / 'ledger.json').read_text(encoding='utf-8'))
        rec = ledger['records'][0]
        self.assertIn('中文来源', rec['note'])
        self.assertEqual(rec['sha256'], hashlib.sha256(source.read_bytes()).hexdigest())
        self.assertEqual((run / rec['file']).read_bytes(), source.read_bytes())
        self.run_helper('validate', run)
        (run / rec['file']).write_text('changed', encoding='utf-8')
        self.run_helper('validate', run, success=False)

    def test_freeze_verify_and_drift(self):
        source = self.root / 'source'
        source.mkdir()
        (source / 'sample.txt').write_text('冻结内容', encoding='utf-8')
        snap = self.root / 'snapshot'
        self.run_helper('freeze', source, snap)
        self.run_helper('verify', snap)
        self.run_helper('freeze', source, snap, success=False)
        (snap / 'payload/sample.txt').write_text('changed', encoding='utf-8')
        self.run_helper('verify', snap, success=False)

    def test_freeze_rejects_empty_nested_and_symlink(self):
        source = self.root / 'source'
        source.mkdir()
        self.run_helper('freeze', source, self.root / 'empty', success=False)
        (source / 'sample.txt').write_text('test', encoding='utf-8')
        self.run_helper('freeze', source, source / 'nested', success=False)
        try:
            (source / 'alias').symlink_to(source / 'sample.txt')
        except (OSError, NotImplementedError):
            self.skipTest('Symlink creation unavailable on this OS/account')
        self.run_helper('freeze', source, self.root / 'linked', success=False)

    def test_ledger_rejects_path_escape(self):
        run = self.root / 'run'
        self.run_helper('init', run)
        outside = self.root / 'outside.txt'
        outside.write_text('outside', encoding='utf-8')
        ledger_path = run / 'ledger.json'
        ledger = json.loads(ledger_path.read_text(encoding='utf-8'))
        ledger['records'] = [{'id': 1, 'kind': 'review', 'file': '../outside.txt',
                              'sha256': hashlib.sha256(outside.read_bytes()).hexdigest(),
                              'note': 'test', 'captured_utc': '2026-01-01T00:00:00+00:00'}]
        ledger_path.write_text(json.dumps(ledger), encoding='utf-8')
        self.run_helper('validate', run, success=False)


class PublicPackageTests(unittest.TestCase):
    def test_local_markdown_links(self):
        for doc in ROOT.rglob('*.md'):
            text = doc.read_text(encoding='utf-8')
            for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)', text):
                url = urlsplit(target)
                if url.scheme or target.startswith('#'):
                    continue
                path = (doc.parent / unquote(url.path)).resolve()
                self.assertTrue(path.is_relative_to(ROOT), (doc, target))
                self.assertTrue(path.exists(), (doc, target))
                if url.fragment and path.suffix == '.md':
                    headings = re.findall(r'^#+\s+(.+)$', path.read_text(encoding='utf-8'), re.M)
                    anchors = {re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in headings}
                    self.assertIn(url.fragment, anchors, (doc, target))

    def test_bilingual_navigation(self):
        for rel in ['README', 'RIGHTS', 'docs/guide', 'docs/method', 'docs/cases',
                    'docs/evidence', 'docs/case-history', 'examples/inputs/README']:
            en, zh = ROOT / (rel + '.md'), ROOT / (rel + '.zh-CN.md')
            self.assertTrue(en.is_file())
            self.assertTrue(zh.is_file())
            self.assertIn(zh.name, en.read_text(encoding='utf-8').splitlines()[0])
            self.assertIn(en.name, zh.read_text(encoding='utf-8').splitlines()[0])

    def test_case_history_links_and_reference_mapping(self):
        references = ['https://www.bilibili.com/video/BV1DM411V72x/',
                      'https://www.bilibili.com/video/BV15HLdz6E99/']
        for lang in ['', '.zh-CN']:
            history_name = f'case-history{lang}.md'
            for doc in [ROOT / f'README{lang}.md', ROOT / f'docs/cases{lang}.md']:
                content = doc.read_text(encoding='utf-8')
                self.assertIn(history_name, content)
                for url in references:
                    self.assertIn(url, content)
            history = (ROOT / 'docs' / history_name).read_text(encoding='utf-8')
            for url in references:
                self.assertIn(url, history)
            self.assertIn('Which reference relationships survive a useful website?', history)
            self.assertIn('How to keep deconstruction usable on phone?', history)
            self.assertNotIn('/workspace/', history)
            self.assertNotIn('incoming-build-request.txt', history)

    def test_actual_prompt_records_and_short_new_input(self):
        for lang in ['', '.zh-CN']:
            history = (ROOT / f'docs/case-history{lang}.md').read_text(encoding='utf-8')
            for text in [
                'Primary request: An isolated original fictional orbital magnetic-memory instrument',
                'Primary request: Fictional orbital transmission observation',
                'Primary request: One astonishing deconstructed folded white porcelain torus',
                'Primary request: A tall impossible column made of floating white limestone fins',
                'Primary request: A highly polished silver sphere burst into exactly 12 large curved fragments',
                'Decision: Limit the diagram layer height to 170px',
                'Decision: increase assembly min-height',
                'Decision: contain stage overflow',
            ]:
                self.assertIn(text, history)
            for forbidden in ['/workspace/', 'transcript_evidence', 'collaboration.send_message']:
                self.assertNotIn(forbidden, history)
        short = '使用 $reference-to-website，参考这个视频的视觉风格和动态效果，做一个作品展示网站。内容用虚构数据，其余由你设计。'
        for rel in ['README.zh-CN.md', 'examples/inputs/README.zh-CN.md']:
            self.assertIn(short, (ROOT / rel).read_text(encoding='utf-8'))

    def test_static_site_assets_and_fragments(self):
        for name in ['nocturne', 'interval']:
            site = ROOT / 'examples' / name
            html = (site / 'index.html').read_text(encoding='utf-8')
            ids = re.findall(r'\bid=[\"\x27]([^\"\x27]+)', html)
            self.assertEqual(len(ids), len(set(ids)), name)
            for target in re.findall(r'\b(?:src|href)=[\"\x27]([^\"\x27]+)', html):
                parsed = urlsplit(target)
                if parsed.scheme or target.startswith('//'):
                    continue
                if parsed.path:
                    self.assertTrue((site / parsed.path).is_file(), (name, target))
                elif parsed.fragment:
                    self.assertIn(parsed.fragment, ids, (name, target))
            self.assertNotIn('.openai', {p.name for p in site.rglob('*')})

    def test_skill_manifest(self):
        skill = (ROOT / 'skills/reference-to-website/SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(skill.startswith('---\n'))
        self.assertIn('name: reference-to-website\n', skill)
        self.assertIn('description: ', skill.split('---', 2)[1])
        self.assertNotIn('TODO', skill)


if __name__ == '__main__':
    unittest.main()
