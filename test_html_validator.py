from html_validator import validate_html


def test_validate_html_success(tmp_path):
    html = '<html><body><h1>Hello</h1></body></html>'
    path = tmp_path / 'sample.html'
    path.write_text(html, encoding='utf-8')
    assert validate_html(str(path)) == []


def test_validate_html_errors(tmp_path):
    html = '<html><body><h1>Hello</body></html>'
    path = tmp_path / 'broken.html'
    path.write_text(html, encoding='utf-8')
    errors = validate_html(str(path))
    assert 'Mismatched closing tag: </body>' in errors
    assert 'Unclosed tag: <h1>' in errors
