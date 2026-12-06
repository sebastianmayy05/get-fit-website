from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent

def load_soup(filename):
    html = (ROOT / filename).read_text(encoding="utf-8")
    return BeautifulSoup(html, "html.parser")

def test_all_pages_link_stylesheet():
    pages = ["homePage.html", "userLogin.html", "profileCreatorPage.html", "profileSetup.html", "personalProfile.html"]
    for page in pages:
        soup = load_soup(page)
        css = soup.find("link", {"rel": "stylesheet", "href": "styles.css"})
        assert css is not None, f"{page} is missing styles.css"

def test_clemente_images_exist():
    assert (ROOT / "floorplan.png").exists()
    assert (ROOT / "gymHighlighted.png").exists()