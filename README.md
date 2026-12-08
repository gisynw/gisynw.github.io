# Yanan Wu's Personal Website

Source for [gisynw.github.io](https://gisynw.github.io), the academic website of Yanan Wu (吴亚南), Assistant Professor in the Department of Geography at the University of Central Arkansas.

## Pages

- `index.html`: hero, about, research, 3D maps, publications, grants, awards, students
- `3d-maps.html`: UCA Campus Atlas
- `historical-maps.html`: case study for the IJGIS 2026 georeferencing paper
- `teaching.html`: courses, evaluations, presentations, web maps and tutorials, service
- `cv.html`: generated CV

These HTML files are generated; do not edit them by hand.

## Updating content

CV data (publications, grants, awards, presentations, courses, service) lives in `data/site.json`. Site-only copy is in `build_site.py`, styling in `assets/site.css`, and behaviour in `assets/site.js`.

```powershell
python -m pip install -r requirements-scholar.txt
python update_from_scholar.py   # optional: add new Google Scholar publications to data/site.json
python build_site.py            # rebuild the four pages
python generate_cv.py           # rebuild cv.html
python test_generate_cv.py; python test_update_from_scholar.py
```

The previous single-page site is kept at `archive/index-2025.html`.

## Contact

- **Email**: ywu@uca.edu
- **GitHub**: [gisynw](https://github.com/gisynw)
- **LinkedIn**: [giswu](https://www.linkedin.com/in/giswu/)
- **Medium**: [ywu120766](https://ywu120766.medium.com/)
- **Google Scholar**: [Yanan Wu](https://scholar.google.com/citations?user=xVDuszoAAAAJ&hl=en)
- **Faculty page**: [University of Central Arkansas](https://uca.edu/geography/faculty/yanan-wu/)

## License

This project is licensed under the MIT License - see the LICENSE file for details.
