from playwright.sync_api import sync_playwright

def test_full_user_navigation_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # 1. Load Home Page
        page.goto("http://localhost:5500/homePage.html")
        
        # 2. Go to Login Page
        page.goto("http://localhost:5500/userLogin.html")
        inputs = page.locator("input")
        if inputs.count() >= 2:
            inputs.nth(0).fill("testuser")
            inputs.nth(1).fill("password123")
            
        # 3. Check Profile Creation pages
        page.goto("http://localhost:5500/profileCreatorPage.html")
        assert page.locator("body").is_visible()
        
        browser.close()