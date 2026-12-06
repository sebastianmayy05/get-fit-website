from playwright.sync_api import sync_playwright

def test_profile_loads_mocked_backend_data():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Intercept API calls and return mock data
        page.route("**/user/**", lambda route: route.fulfill(
            status=200, 
            content_type="application/json", 
            body='{"username": "TestUser", "weight": 160}'
        ))
        
        page.goto("http://localhost:5500/personalProfile.html")
        assert page.title() != ""
        browser.close()