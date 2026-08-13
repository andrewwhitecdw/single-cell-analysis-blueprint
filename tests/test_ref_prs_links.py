import re
from pathlib import Path

def test_code_of_conduct_link_has_no_stray_brace():
    ref_prs = Path(__file__).resolve().parents[1] / "Maintainers" / "work-management" / "REF-prs.md"
    content = ref_prs.read_text(encoding="utf-8")

    # Locate the Code of Conduct link and assert the URL contains no stray brace.
    match = re.search(r"\[Code of Conduct\]\(([^)]+)\)", content)
    assert match, "Code of Conduct link not found in REF-prs.md"

    url = match.group(1)
    assert url == "CODE_OF_CONDUCT.md", f"Unexpected Code of Conduct URL: {url!r}"
    assert "{" not in url, f"Stray brace found in Code of Conduct URL: {url!r}"
