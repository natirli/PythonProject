from playwright.sync_api import sync_playwright, expect

def test_click_about_us(setup_playwright):

        page = setup_playwright

        # Замените на настоящий URL сайта, где есть кнопка "About Us"
        page.goto("https://www.asos.com")

        # Клик по кнопке "About Us"
        page.click("text=About Us")
        page.wait_for_load_state("load")

        # Проверка, что мы на нужной странице
        assert "asos.com" in page.url

        print("✅ 'About Us' button test passed.")

        page.close()
