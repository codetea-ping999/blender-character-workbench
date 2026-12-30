import copy
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout,redirect_stderr
import io
import json
import workbench as w

class Records(unittest.TestCase):
    def setUp(self): self.data=w.load()
    def mutate(self,key,value):
        d=copy.deepcopy(self.data); d['items'][0][key]=value; return d
    def test_count(self): self.assertEqual(len(self.data['items']),7)
    def test_ids(self): self.assertEqual(set(r['id'] for r in self.data['items']),set(w.STAGES))
    def test_bad_sha(self):
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('commit','main'))
    def test_wrong_url(self):
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('url','https://example.org'))
    def test_duplicate(self):
        d=copy.deepcopy(self.data);d['items'][1]=d['items'][0]
        with self.assertRaises(w.ReviewError):w.validate(d)
    def test_stage(self):
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('stage','lighting'))
    def test_path(self):
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('readme','../README.md'))
    def test_release(self):
        r=copy.deepcopy(self.data['items'][0]['release']);r['prerelease']=True
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('release',r))
    def test_no_runtime_claim(self):
        with self.assertRaises(w.ReviewError):w.validate(self.mutate('verification','tested'))
    def test_materialize_no_readme(self): self.assertIsNone(next(r for r in self.data['items'] if r['id']=='materialize')['readme'])
    def test_catalogs_have_pins(self):
        for lang in ('en','ja'):
            doc=(w.ROOT/'docs'/f'CATALOG.{lang}.md').read_text(encoding='utf-8')
            for r in self.data['items']: self.assertIn(r['commit'],doc)
class Plans(unittest.TestCase):
    def setUp(self):self.data=w.load()
    def test_full_order(self):self.assertEqual([x['stage'] for x in w.plan(self.data,'full-review')['gates']],list(w.GATES))
    def test_shape(self):self.assertEqual([x['id'] for x in w.plan(self.data,'shape-review')['components']],['pymeshfix','qremeshify'])
    def test_motion(self):self.assertIn('Bake', ' '.join(w.plan(self.data,'motion-review')['warnings']))
    def test_overlap(self):self.assertIn('overlaps',' '.join(w.plan(self.data,'material-review',['materialize'])['warnings']))
    def test_unknown(self):
        with self.assertRaises(w.ReviewError):w.plan(self.data,'shape-review',['unknown'])
    def test_export_always(self):
        for p in w.PROFILES:self.assertEqual(w.plan(self.data,p)['gates'][-1]['stage'],'export')
    def test_pending(self):self.assertTrue(all(x['state']=='pending' for x in w.plan(self.data,'full-review')['gates']))
    def test_read_only(self):
        with patch('socket.socket',side_effect=AssertionError),patch('subprocess.Popen',side_effect=AssertionError),redirect_stdout(io.StringIO()) as out:
            self.assertEqual(w.main(['plan','--profile','full-review']),0)
            self.assertEqual(json.loads(out.getvalue())['mode'],'review-only-no-execution')
    def test_cli_validate(self):
        with redirect_stdout(io.StringIO()) as out:self.assertEqual(w.main(['validate']),0)
        self.assertIn('7 locked records',out.getvalue())
if __name__=='__main__':unittest.main()
