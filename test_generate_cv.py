"""Run with python test_generate_cv.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
from bs4 import BeautifulSoup
from generate_cv import extract_info_from_html, generate_cv_html, load_info


with TemporaryDirectory() as directory:
    source = Path(directory) / 'index.html'
    source.write_text('''<title>Example - CV</title>
        <h2>Education</h2><p class="large">• 2019–2024 Ph.D.
        <a href="#">Example University</a>, USA<br>• 2017–2019 M.A.</p>
        <h2>Appointments</h2><p class="large">• 2025–now Professor,
        Geography Department</p>
        <section id="service"><h3>2026</h3><ul><li>Paper judge</li></ul>
        <h3>2022</h3><ul><li>Student assistant</li></ul></section>
        <section id="grants"><h3>External Grants</h3>
        <h4>2026</h4><ul><li>Travel grant</li></ul>
        <h4>2024</h4><ul><li>Earlier grant</li></ul>
        <h3>Internal Grants</h3><h4>2025</h4><ul><li>Faculty grant</li></ul></section>
        ''', encoding='utf-8')
    info = extract_info_from_html(source)
    assert info['education'] == ['2019–2024 Ph.D. Example University, USA', '2017–2019 M.A.']
    assert info['appointments'] == ['2025–now Professor, Geography Department']
    page = BeautifulSoup(generate_cv_html(info), 'html.parser')
    assert [node.get_text() for node in page.select('.date')] == ['2019–2024', '2017–2019', '2025–now']
    service = page.find('h2', string='Academic Service').parent
    assert [node.get_text() for node in service.select('h3')] == ['2026', '2022']
    assert 'Travel grant' in page.get_text()
    grants = page.find('h2', string='Grants').parent
    assert [node.get_text() for node in grants.select('h3, h4, li')] == [
        'External Grants', '2026', 'Travel grant', '2024', 'Earlier grant',
        'Internal Grants', '2025', 'Faculty grant']
    assert 'Paper judge' in page.get_text()
    info['appointments'] = ['2024 (Summer) GIS Analyst, City of Lewisville']
    page = BeautifulSoup(generate_cv_html(info), 'html.parser')
    appointment = page.select('.dated-entry')[-1]
    assert appointment.select_one('.date').get_text() == '2024 (Summer)'
    assert appointment.find('div').get_text() == 'GIS Analyst, City of Lewisville'
print('CV extraction and rendering checks passed')

info = load_info()
assert [sum(pub['category'] == label for pub in info['publications']) for label in
        ('Journal Articles', 'Preprints', 'Conference Papers and Abstracts')] == [7, 1, 4]
assert sum(pub['subsection'] == 'Under review' for pub in info['publications']) == 1
assert any("Thesis title:" in entry for entry in info['education'])
assert info['contact']['email'] == 'ywu@uca.edu'
generate_cv_html(info)
assert not any("Master's thesis" in pub['text'] for pub in info['publications'])
