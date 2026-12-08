"""Offline checks: python test_update_from_scholar.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

import update_from_scholar as updater

assert updater.normalize_title('Analyze dispatches, In\n AutoCarto 2022 Proceedings.') == updater.normalize_title('Analyze dispatches')

content = '<p>Keep me</p><ul id="publications-list"><li><a href="/old">A Co–Location Study</a></li></ul><p>After</p>'
existing = {'bib': {'title': 'a co-location study'}}
new = {'bib': {'title': 'New <Study>', 'author': 'Yanan Wu and Y. Yang', 'pub_year': '2026', 'journal': 'A & B'}, 'pub_url': 'javascript:bad()'}
filled = []
def fill(record, sections=None):
    if sections:
        return {'publications': [existing, new, new]}
    filled.append(record)
    return record

fake = SimpleNamespace(search_author_id=lambda _: {'name': 'Yanan Wu'}, fill=fill,
                       set_timeout=lambda _: None, set_retries=lambda _: None)
with patch.dict('sys.modules', {'scholarly': SimpleNamespace(scholarly=fake)}), patch.object(updater.time, 'sleep'):
    publications = updater.fetch_and_parse_publications(updater.SCHOLAR_ID, updater.existing_titles(content))
assert len(publications) == 1 and len(filled) == 1
unlinked = '<ul id="publications-list"><li>Wu, Y. (2026). New\n &lt;Study&gt;. <em>A &amp; B</em>, 12(3), 45.</li></ul>'
assert updater.normalize_title('New <Study>') in updater.existing_titles(unlinked)
assert updater.merge_publications(unlinked, [publications[0]]) == unlinked
filled.clear()
with patch.dict('sys.modules', {'scholarly': SimpleNamespace(scholarly=fake)}), patch.object(updater.time, 'sleep'):
    result = updater.fetch_and_parse_publications(updater.SCHOLAR_ID,
        updater.existing_titles(content) | updater.existing_titles(unlinked))
assert result == [] and filled == []
def blocked_fill(record, sections=None):
    if sections:
        return {'publications': [new]}
    raise AttributeError("'NoneType' object has no attribute 'text'")

with patch.dict('sys.modules', {'scholarly': SimpleNamespace(scholarly=fake)}), patch.object(updater.time, 'sleep'), patch.object(fake, 'fill', blocked_fill):
    output = StringIO()
    with redirect_stdout(output):
        assert updater.fetch_and_parse_publications(updater.SCHOLAR_ID, set()) == []
    assert 'readable citation page' in output.getvalue()
    assert 'This citation was not added' in output.getvalue()
updated = updater.merge_publications(content, publications)
assert '<b>Wu, Y.</b>' in updated and '<b>Yang' not in updated
assert 'New &lt;Study&gt;' in updated and 'A &amp; B' in updated
assert 'javascript:' not in updated
assert updated.endswith(content[content.index('<li>'):])
assert updater.merge_publications(updated, publications) == updated
assert updater.merge_publications(content, []) == content
categorized = content + '<h3>Preprints</h3><ul id="preprints-list"></ul><h3>Conference Papers and Abstracts</h3><ul id="conference-publications-list"></ul>'
preprint = dict(publications[0], journal='arXiv preprint')
categorized = updater.merge_publications(categorized, [preprint])
assert 'New &lt;Study&gt;' in updater.publication_list(categorized, 'preprints-list').group(1)
assert updater.merge_publications(categorized, [preprint]) == categorized
try:
    updater.merge_publications('<p>No target</p>', publications)
except ValueError:
    pass
else:
    raise AssertionError('Missing target must fail')
with TemporaryDirectory() as directory:
    target = Path(directory) / 'site.json'
    content = '{"publications": []}'
    target.write_text(content, encoding='utf-8')
    with patch.object(updater, 'DATA_FILE', target), patch.object(updater, 'fetch_and_parse_publications', side_effect=RuntimeError('403')):
        try:
            updater.main()
        except RuntimeError:
            pass
    assert target.read_text(encoding='utf-8') == content
print('Scholar deduplication, escaping, preservation, and failure checks passed')

# JSON round trip: rendering then re-reading the real publications changes nothing.
import json
from bs4 import BeautifulSoup
from generate_cv import extract_publications, publications_html
real = json.loads(Path(__file__).with_name('data').joinpath('site.json').read_text(encoding='utf-8'))['publications']
assert extract_publications(BeautifulSoup(publications_html(real), 'html.parser')) == real
print('JSON publication round-trip check passed')
