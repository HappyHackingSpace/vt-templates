"""Tests of check_templates.py. Run from the root: python3 -m unittest discover .assets"""
import contextlib
import copy
import datetime
import io
import tempfile
import unittest
from pathlib import Path

import yaml

import check_templates
import update_readme

GOOD = {
    'id': 'vt-2025-1',
    'info': {'name': 'n', 'description': 'd', 'author': 'a', 'type': 'CVE', 'targets': ['t'], 'tags': ['g'],
             'cve': 'CVE-2025-1', 'cvss': {'score': 9.8, 'severity': 'critical'}},
    'technical': 't', 'impact': 'i',
    'vulnerabilities': [
        {'id': 'a', 'name': 'n', 'cwe': 'CWE-89', 'method': 'POST', 'endpoint': '/login', 'param': 'user',
         'location': 'body', 'auth_required': False, 'request': 'POST /login HTTP/1.1\n'},
        {'id': 'b', 'name': 'n', 'auth_required': True, 'vulnerable': False}],
    'poc': {'nuclei': ['x.nuclei.yaml'], 'manual': ['Open /login.']},
    'providers': {'docker-compose': {'path': 'docker-compose.yaml'}},
}


class CheckTemplates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name, 'vt-2025-1')
        self.dir.mkdir()
        for name in ('docker-compose.yaml', 'x.nuclei.yaml'):
            (self.dir / name).touch()

    def errors(self, change=lambda t: None):
        data = copy.deepcopy(GOOD)
        change(data)
        return check_templates.check(data, self.dir)

    def test_good_templates(self):
        self.assertEqual(self.errors(), [])
        self.assertEqual(self.errors(lambda t: t['vulnerabilities'][0].pop('cwe')), [], 'cwe is optional')
        self.assertEqual(self.errors(lambda t: t['vulnerabilities'][0].pop('auth_required')), [], 'auth_required is optional')
        self.assertEqual(self.errors(lambda t: t['vulnerabilities'][0].pop('location')), [], 'param may stand alone')
        self.assertEqual(self.errors(lambda t: t['vulnerabilities'][0].pop('param')), [], 'location may stand alone')
        self.assertEqual(self.errors(lambda t: t['poc'].pop('nuclei')), [], 'manual alone is enough')
        self.assertEqual(self.errors(lambda t: t['info']['cvss'].update(score='9.8')), [])
        self.assertEqual(self.errors(lambda t: t.update(flag={'location': '/flag'})), [], 'a lab may hide a flag')

        def lab(t):
            t['info']['type'] = 'Lab'
            for key in ('technical', 'impact', 'vulnerabilities', 'poc'):
                del t[key]
        self.assertEqual(self.errors(lab), [], 'a lab needs no finding')

    def test_bad_templates(self):
        first = lambda t: t['vulnerabilities'][0]
        for want, change in {
            'info.cwe is not a field of the schema: write it in each finding': lambda t: t['info'].update(cwe='CWE-89'),
            'remedy is not a field': lambda t: t.update(remedy='x'),
            'credentials is not a field': lambda t: t.update(credentials=[]),
            'info.description is missing': lambda t: t['info'].pop('description'),
            'info.description must be text': lambda t: t['info'].update(description=' '),
            'info.targets is missing': lambda t: t['info'].pop('targets'),
            'info.type must be one of': lambda t: t['info'].update(type='Generic'),
            'info.cve is missing: type CVE': lambda t: t['info'].pop('cve'),
            'info.ghsa is missing: type GHSA': lambda t: t['info'].update(type='GHSA'),
            'info.cve must be text': lambda t: t['info'].update(cve=['x']),
            'info.cvss.score must be a number': lambda t: t['info']['cvss'].update(score='high'),
            'technical is missing': lambda t: t.pop('technical'),
            'impact is missing': lambda t: t.pop('impact'),
            'vulnerabilities is missing': lambda t: t.pop('vulnerabilities'),
            'vulnerabilities must be a list': lambda t: t.update(vulnerabilities=first(t)),
            'vulnerabilities[0] must be a map': lambda t: t.update(vulnerabilities=['x']),
            'vulnerabilities[0].name is missing': lambda t: first(t).pop('name'),
            'vulnerabilities[0].auth_required must be true': lambda t: first(t).update(auth_required='yes'),
            'vulnerabilities[0].authentication is not': lambda t: first(t).update(authentication={}),
            'vulnerabilities[0].request must be text': lambda t: first(t).update(request={'method': 'GET'}),
            'vulnerabilities[0].locaton is not': lambda t: first(t).update(locaton='body'),
            'location must be one of': lambda t: first(t).update(location='form'),
            'method and endpoint go together': lambda t: first(t).pop('method'),
            'cwe must look like': lambda t: first(t).update(cwe='89'),
            'two findings have the same id': lambda t: first(t).update(id='b'),
            'poc needs nuclei or manual': lambda t: t.pop('poc'),
            'poc.manual must be a list of texts': lambda t: t['poc'].update(manual='x'),
            'the file y.yaml does not exist': lambda t: t['poc'].update(nuclei=['y.yaml']),
            'providers.docker-compose.port is not': lambda t: t['providers']['docker-compose'].update(port=80),
            'providers.docker-compose must be a map': lambda t: t['providers'].update({'docker-compose': 'x'}),
            'providers needs at least one': lambda t: t.update(providers={}),
            'indicators.success must be a list': lambda t: first(t).update(indicators={'success': 1}),
            'the file other.yaml does not exist': lambda t: t['providers']['docker-compose'].update(path='other.yaml'),
            'id must be the name of the directory': lambda t: t.update(id='vt-other'),
            'flag must be a map': lambda t: t.update(flag='/flag'),
            'flag.location is missing': lambda t: t.update(flag={}),
            'flag.location must be text': lambda t: t.update(flag={'location': ' '}),
            'flag.format is not a field': lambda t: t.update(flag={'location': '/flag', 'format': 'x'}),
            'request holds a control character': lambda t: first(t).update(request='GET /\r\n'),
            'is a date: put it in quotes': lambda t: t.update(disclosure_timeline=[{'date': datetime.date(2026, 1, 2)}]),
        }.items():
            with self.subTest(want):
                errors = self.errors(change)
                self.assertTrue(any(want in e for e in errors), errors)

    def test_broken_files_do_not_stop_the_check(self):
        for value in (None, [], 'text', {'id': None}, {'info': [], 'poc': [], 'providers': [], 'vulnerabilities': {}},
                      {'info': {'type': ['CVE']}}, {'info': {'type': 'CVE'}, 'vulnerabilities': [{'id': [1]}, None]}):
            with self.subTest(value):
                self.assertTrue(check_templates.check(value, self.dir))
        index = self.dir / 'index.yaml'
        index.write_text('id: [')
        self.assertIn('not valid YAML', check_templates.check_file(index)[0])

    def write(self, directory, change=lambda t: None):
        """Write GOOD, after change, as the template of directory. Return the path of its index.yaml."""
        data = copy.deepcopy(GOOD)
        data['id'] = Path(directory).name
        change(data)
        path = self.dir.parent / directory
        path.mkdir(parents=True)
        for name in ('docker-compose.yaml', 'x.nuclei.yaml'):
            (path / name).touch()
        (path / 'index.yaml').write_text(yaml.safe_dump(data), encoding='utf-8')
        return path / 'index.yaml'

    def test_duplicates(self):
        first = self.write('cves/vt-2025-1')
        same_id = self.write('labs/vt-2025-1', lambda t: t['info'].update(cve='CVE-2025-9'))
        same_cve = self.write('cves/vt-2025-2', lambda t: t['info'].update(cve='cve-2025-1 '))
        self.write('cves/vt-2025-3', lambda t: t['info'].update(cve='CVE-2025-3'))
        broken = self.dir.parent / 'cves/vt-2025-4/index.yaml'
        broken.parent.mkdir()
        broken.write_text('id: [')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check_templates.main([str(self.dir.parent)]), 1)
        self.assertEqual(sorted(line for line in out.getvalue().splitlines() if 'the same as' in line), sorted([
            f'{first}: id is the same as in {same_id.parent}',
            f'{same_id}: id is the same as in {first.parent}',
            f'{first}: info.cve is the same as in {same_cve.parent}',
            f'{same_cve}: info.cve is the same as in {first.parent}']))
        self.assertIn('5 templates checked, 4 with errors', out.getvalue())


class Readme(unittest.TestCase):
    def test_icon(self):
        self.assertEqual([update_readme.icon(c) for c in ('cves', 'http', 'labs', 'benchmarks')], ['🔴', '🔴', '🧪', '📊'])


if __name__ == '__main__':
    unittest.main()
