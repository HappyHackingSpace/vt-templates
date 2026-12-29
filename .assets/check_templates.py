#!/usr/bin/env python3
"""Check index.yaml files against the template schema.

The vt CLI loads a template with an incomplete finding, because the lab still
starts. The website and the README are built from the same file, so this check
is strict: it finds the mistakes that hide a lab, stop the website build or
leave a page empty.

Run it from the root of the repository:

    python3 .assets/check_templates.py                    # every template
    python3 .assets/check_templates.py cves/vt-2025-29927 # only these

It also finds an id or an advisory number that two templates share. It compares
only the templates of the run, so run it on every template to find these.
"""
import re
import sys
from pathlib import Path

import yaml

TYPES = ('CVE', 'GHSA', 'GHSL', 'Lab', 'Benchmark')
ADVISORIES = ('CVE', 'GHSA', 'GHSL')
LOCATIONS = ('query', 'body', 'header', 'cookie', 'path')
CATEGORIES = ('cves', 'http', 'labs', 'benchmarks')

# The type of each field. A field that is not here is a mistake or was removed.
TEXT, NUMBER, BOOL, TEXTS, MAP, LIST = 'text', 'a number', 'true or false', 'a list of texts', 'a map', 'a list'
TOP = {'id': TEXT, 'info': MAP, 'technical': TEXT, 'impact': TEXT, 'vulnerabilities': LIST, 'poc': MAP,
       'remediation': TEXTS, 'providers': MAP, 'post-install': TEXTS, 'disclosure_timeline': LIST, 'flag': MAP}
INFO = {'name': TEXT, 'description': TEXT, 'author': TEXT, 'type': TEXT, 'targets': TEXTS, 'tags': TEXTS,
        'difficulty': TEXT, 'cve': TEXT, 'ghsa': TEXT, 'ghsl': TEXT, 'cvss': MAP, 'cvss_v4': MAP,
        'affected_versions': TEXTS, 'fixed_version': TEXT, 'patched_versions': TEXTS, 'references': TEXTS,
        'simulated': BOOL}
CVSS = {'score': NUMBER, 'severity': TEXT, 'metrics': TEXT}
FINDING = {'id': TEXT, 'name': TEXT, 'cwe': TEXT, 'description': TEXT, 'method': TEXT, 'endpoint': TEXT,
           'param': TEXT, 'location': TEXT, 'auth_required': BOOL, 'vulnerable': BOOL, 'precondition': TEXT,
           'headers': LIST, 'chain': TEXTS, 'request': TEXT, 'response': TEXT, 'highlight': TEXTS,
           'payloads': LIST, 'payload_details': TEXT, 'indicators': MAP, 'note': TEXT}
INDICATORS = {'success': TEXTS, 'failure': TEXTS}
POC = {'nuclei': TEXTS, 'manual': TEXTS, 'semgrep': TEXTS, 'bambda': TEXTS}
# vt gives every lab its flag as FLAG. The field only says where the lab hides it.
FLAG = {'location': TEXT}
MOVED = {'cwe': 'write it in each finding', 'remedy': 'use remediation, a list', 'references': 'write it in info',
         'authentication': 'use auth_required: true or false', 'curl_examples': 'use poc.manual'}


def is_type(value, kind):
    if kind == TEXT:
        return isinstance(value, str) and value.strip() != ''
    if kind == TEXTS:
        return isinstance(value, list) and value != [] and all(is_type(v, TEXT) for v in value)
    if kind == NUMBER:  # the score is a number or a text such as "9.8"
        return not isinstance(value, bool) and re.fullmatch(r'\d+(\.\d+)?', str(value)) is not None
    return isinstance(value, {BOOL: bool, MAP: dict, LIST: list}[kind])


def check_fields(data, fields, required, where):
    """Yield one error for each unknown, mistyped or missing field of data."""
    for key, value in data.items():
        if key not in fields:
            yield f'{where}{key} is not a field of the schema' + (f': {MOVED[key]}' if key in MOVED else '')
        elif not is_type(value, fields[key]):
            yield f'{where}{key} must be {fields[key]}'
    for key in required:
        if key not in data:
            yield f'{where}{key} is missing'


def check_text(value, where=''):
    """Yield an error for each value that vt refuses to print or JSON can not hold."""
    if isinstance(value, dict):
        for key, child in value.items():
            yield from check_text(child, f'{where}.{key}' if where else str(key))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from check_text(child, f'{where}[{i}]')
    elif isinstance(value, str):
        if re.search(r'[\x00-\x08\x0b-\x1f\x7f-\x9f]', value):
            yield f'{where} holds a control character, and vt hides the lab'
    elif not isinstance(value, (int, float, bool, type(None))):
        yield f'{where} is a date: put it in quotes'


def check_finding(finding, where):
    if not isinstance(finding, dict):
        yield f'{where[:-1]} must be a map'
        return
    yield from check_fields(finding, FINDING, ('id', 'name'), where)
    if isinstance(finding.get('indicators'), dict):
        yield from check_fields(finding['indicators'], INDICATORS, (), f'{where}indicators.')
    if ('method' in finding) != ('endpoint' in finding):
        yield f'{where}method and endpoint go together'
    if 'location' in finding and finding['location'] not in LOCATIONS:
        yield f'{where}location must be one of {", ".join(LOCATIONS)}'
    if 'cwe' in finding and not re.fullmatch(r'CWE-\d+', str(finding['cwe'])):
        yield f'{where}cwe must look like CWE-89'


def check(data, directory):
    """Return the errors of one template. directory is the path that holds its index.yaml."""
    if not isinstance(data, dict):
        return ['the file must be a map']
    errors = list(check_text(data))
    errors += check_fields(data, TOP, ('id', 'info', 'providers'), '')
    if data.get('id') != directory.name:
        errors.append(f'id must be the name of the directory, {directory.name}')

    info = data['info'] if isinstance(data.get('info'), dict) else {}
    errors += check_fields(info, INFO, ('name', 'description', 'author', 'type', 'targets', 'tags'), 'info.')
    for key in ('cvss', 'cvss_v4'):
        if isinstance(info.get(key), dict):
            errors += check_fields(info[key], CVSS, (), f'info.{key}.')
    kind = info.get('type')
    if kind not in TYPES:
        errors.append(f'info.type must be one of {", ".join(TYPES)}')

    poc = data['poc'] if isinstance(data.get('poc'), dict) else {}
    errors += check_fields(poc, POC, (), 'poc.')
    for tool in poc.keys() - {'manual'}:
        for name in poc[tool] if is_type(poc[tool], TEXTS) else []:
            if not (directory / name).is_file():
                errors.append(f'poc.{tool}: the file {name} does not exist')

    if kind in ADVISORIES:
        errors += [f'{key} is missing: type {kind} needs it' for key in ('technical', 'impact', 'vulnerabilities')
                   if key not in data]
        if kind.lower() not in info:
            errors.append(f'info.{kind.lower()} is missing: type {kind} needs it')
        if not poc.keys() & {'nuclei', 'manual'}:
            errors.append(f'poc needs nuclei or manual: type {kind} needs one of them')

    if isinstance(data.get('flag'), dict):
        errors += check_fields(data['flag'], FLAG, ('location',), 'flag.')

    findings = data['vulnerabilities'] if isinstance(data.get('vulnerabilities'), list) else []
    ids = [f.get('id') for f in findings if isinstance(f, dict)]
    for i, finding in enumerate(findings):
        errors += check_finding(finding, f'vulnerabilities[{i}].')
    if len(ids) != len(set(map(str, ids))):
        errors.append('vulnerabilities: two findings have the same id')

    if data.get('providers') == {}:
        errors.append('providers needs at least one provider')
    for name, provider in (data['providers'] if isinstance(data.get('providers'), dict) else {}).items():
        if not isinstance(provider, dict):
            errors.append(f'providers.{name} must be a map')
            continue
        errors += check_fields(provider, {'path': TEXT}, ('path',), f'providers.{name}.')
        if is_type(provider.get('path'), TEXT) and not (directory / provider['path']).is_file():
            errors.append(f'providers.{name}.path: the file {provider["path"]} does not exist')
    return errors


def load(index):
    """Return the data of an index.yaml and the errors that stopped the reading."""
    try:
        return yaml.safe_load(index.read_text(encoding='utf-8')), []
    except (yaml.YAMLError, UnicodeDecodeError) as err:
        return None, [f'the file is not valid YAML: {" ".join(str(err).split())}']


def check_file(index):
    data, errors = load(index)
    return errors or check(data, index.resolve().parent)


def find_duplicates(files):
    """Return the errors of each index.yaml that shares its id or an advisory number with another one.

    files are the paths to compare. The result maps a path to its errors, and
    the comparison ignores the case of the letters.
    """
    owners = {}
    for index in files:
        data = load(index)[0]
        data = data if isinstance(data, dict) else {}
        info = data['info'] if isinstance(data.get('info'), dict) else {}
        values = {'id': data.get('id'), **{f'info.{key.lower()}': info.get(key.lower()) for key in ADVISORIES}}
        for field, value in values.items():
            if is_type(value, TEXT):
                owners.setdefault((field, value.strip().lower()), []).append(index)
    errors = {}
    for (field, _), paths in owners.items():
        for index in paths if len(paths) > 1 else []:
            others = ', '.join(str(p.parent) for p in paths if p != index)
            errors.setdefault(index, []).append(f'{field} is the same as in {others}')
    return errors


def main(args):
    roots = [Path(a) for a in args] or [Path(c) for c in CATEGORIES]
    files = sorted({f for root in roots for f in root.rglob('index.yaml')})
    if not files:
        print('no index.yaml found')
        return 1
    duplicates = find_duplicates(files)
    failed = 0
    for index in files:
        errors = check_file(index) + duplicates.get(index, [])
        failed += bool(errors)
        for err in errors:
            print(f'{index}: {err}')
    print(f'{len(files)} templates checked, {failed} with errors')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
