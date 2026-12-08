#!/usr/bin/env python3
"""Add missing publications without replacing hand-edited references.

Setup: python -m pip install -r requirements-scholar.txt
Update: python update_from_scholar.py
Edits data/site.json; then run python build_site.py and python generate_cv.py, and publish.
Unreadable citation pages are reported and skipped; existing entries are preserved.
"""

from html import escape, unescape
from pathlib import Path
import json
import random
import re
import time
import unicodedata
from urllib.parse import urlencode, urlsplit

from bs4 import BeautifulSoup
from archive.update_publications import generate_html_li
from generate_cv import extract_publications, publications_html

SCHOLAR_ID = 'xVDuszoAAAAJ'  # Linked from Yanan Wu's UCA faculty page.
DATA_FILE = Path(__file__).resolve().parent / 'data' / 'site.json'


def normalize_title(title):
    # shortcut: matches punctuation/case variants, review genuinely renamed papers manually.
    text = unicodedata.normalize('NFKC', unescape(title)).casefold()
    text = re.sub(r',\s*in\s+[^,]+\bproceedings\.?\s*$', '', text)
    return ''.join(char for char in text if char.isalnum())


def publication_list(content, list_id='publications-list'):
    match = re.search(r'<ul\b[^>]*\bid=[\"\']' + re.escape(list_id) + r'[\"\'][^>]*>(.*?)</ul>', content, re.S)
    if not match:
        raise ValueError('Cannot find publications-list; nothing was changed.')
    return match


def existing_titles(content):
    publication_list(content)
    listing = BeautifulSoup(content, 'html.parser')
    titles = {normalize_title(link.get_text(' ', strip=True)) for link in listing.select(
        '#publications-list li a, #preprints-list li a, #conference-publications-list li a, .masters-thesis a')}
    for item in listing.select('#publications-list li, #preprints-list li, #conference-publications-list li'):
        if item.find('a'):
            continue
        # Unlinked citations use Authors (Year). Title. <em>Venue</em>.
        venue = item.find('em')
        if venue:
            for sibling in list(venue.next_siblings):
                sibling.extract()
            venue.decompose()
        match = re.search(r'\(\d{4}\)\s*\.?\s*(.+)', item.get_text(' ', strip=True), re.S)
        if match:
            titles.add(normalize_title(match.group(1)))
    return titles


def fetch_and_parse_publications(scholar_id, titles):
    from scholarly import scholarly

    scholarly.set_timeout(15)
    scholarly.set_retries(1)
    author = scholarly.search_author_id(scholar_id)
    if normalize_title(author.get('name', '')) != 'yananwu':
        raise ValueError('Scholar profile does not belong to Yanan Wu; stopping.')
    author = scholarly.fill(author, sections=['publications'])
    seen = set(titles)
    publications = []
    for publication in author['publications']:
        title = publication.get('bib', {}).get('title', '')
        key = normalize_title(title)
        if not key or key in seen:
            continue
        time.sleep(random.uniform(1, 3))
        try:
            filled = scholarly.fill(publication)
        except AttributeError as error:
            if "'NoneType' object has no attribute 'text'" not in str(error):
                raise
            details_url = 'https://scholar.google.com/citations?' + urlencode({
                'view_op': 'view_citation', 'user': scholar_id,
                'citation_for_view': publication.get('author_pub_id', ''), 'hl': 'en',
            })
            print(
                f'Warning: skipped "{title}" because Google Scholar did not return a readable citation page.\n'
                'The request may be blocked (HTTP 429 / verification), or the page format changed.\n'
                f'Open this page in your browser: {details_url}\n'
                'Wait before retrying; browser access does not guarantee script access.\n'
                'This citation was not added; continuing with the remaining publications.'
            )
            continue
        bib = filled['bib']
        title = bib.get('title', title)
        key = normalize_title(title)
        if key in seen:
            continue
        year = str(bib.get('pub_year', ''))
        if not re.fullmatch(r'\d{4}', year) or not bib.get('author'):
            raise ValueError(f'Incomplete citation for {title}; no changes written.')
        authors = []
        names = bib['author']
        if isinstance(names, str):
            names = names.split(' and ')
        for name in names:
            parts = name.split()
            if not parts:
                continue
            formatted = parts[0] if len(parts) == 1 else f"{parts[-1]}, {''.join(p[0] + '.' for p in parts[:-1])}"
            formatted = escape(formatted)
            authors.append(f'<b>{formatted}</b>' if formatted == 'Wu, Y.' else formatted)
        url = filled.get('pub_url', '')
        if urlsplit(url).scheme not in ('https', 'http'):
            url = f'https://scholar.google.com/citations?user={scholar_id}'
        publications.append({
            'authors': ', '.join(authors), 'year': int(year), 'title': escape(title),
            'journal': escape(bib.get('journal') or bib.get('conference') or bib.get('publisher') or ''),
            'volume': escape(str(bib.get('volume') or '')),
            'issue': escape(str(bib.get('number') or '')),
            'pages': escape(str(bib.get('pages') or '')), 'doi_url': escape(url, quote=True),
        })
        seen.add(key)
    return sorted(publications, key=lambda pub: pub['year'], reverse=True)


def merge_publications(content, publications):
    seen = existing_titles(content)
    additions = {}
    for publication in sorted(publications, key=lambda pub: pub['year'], reverse=True):
        key = normalize_title(publication['title'])
        if key and key not in seen:
            venue = unescape(publication['journal']).casefold()
            list_id = 'publications-list'
            if 'thesis' in venue:
                raise ValueError('Add this thesis under Education manually; no changes written.')
            if 'arxiv' in venue or 'preprint' in venue:
                list_id = 'preprints-list'
            elif any(word in venue for word in ('conference', 'proceedings', 'abstracts of the ica', 'autocarto')):
                list_id = 'conference-publications-list'
            additions.setdefault(list_id, []).append(generate_html_li(publication))
            seen.add(key)
    if not additions:
        return content
    # Preserve hand-edited entries and their ordering, including entries without years.
    for list_id, entries in additions.items():
        match = publication_list(content, list_id)
        inserted = '\n                    ' + '\n                    '.join(entries)
        content = content[:match.start(1)] + inserted + '\n' + content[match.start(1):]
    return content


def main():
    # The merge logic works on HTML lists, so render the JSON publications as HTML,
    # merge, then read them back; untouched entries round-trip unchanged.
    original = DATA_FILE.read_bytes()
    data = json.loads(original.decode('utf-8'))
    content = publications_html(data['publications'])
    publications = fetch_and_parse_publications(SCHOLAR_ID, existing_titles(content))
    updated = merge_publications(content, publications)
    if updated == content:
        print('No publications added. Check any warnings above; data/site.json unchanged.')
        return
    data['publications'] = extract_publications(BeautifulSoup(updated, 'html.parser'))
    if DATA_FILE.read_bytes() != original:
        raise RuntimeError('data/site.json changed during retrieval; rerun to preserve edits.')
    temporary = DATA_FILE.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    temporary.replace(DATA_FILE)
    print(f'Added {len(publications)} missing publications to data/site.json. Now run build_site.py and generate_cv.py.')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        raise SystemExit(f'Update failed: {error}')
