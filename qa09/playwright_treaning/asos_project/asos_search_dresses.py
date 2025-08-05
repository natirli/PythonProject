from playwright.sync_api import expect

def test_currency_change(setup_playwright):
    page = setup_playwright
    page.goto("https://www.asos.com")
    page.locator("#women-floor").click()
    page.get_by_role("button", name="New in").click()
    page.get_by_role("link", name="Summer Essentials").click()

    page.locator('[class="RxHz4Yh"]').click()
    israel_button = page.get_by_text("Israel").is_displayed()
    #israel_button.select_option('select#country', 'IL')
    #israel_button.click()
    #israel_button.select_option('select#country', 'IL')

    page.locator('#currency')
    page.wait_for(state='visible')
    page.select_option(value="2")

    update_button = page.get_by_text("UPDATE PREFERENCES")
    expect(update_button).to_be_visible()
    update_button.click()

    page.wait_for_load_state('networkidle')


    expect(page.locator("body")).to_contain_text("ILS")

    print("✅ ILS currency appears on the page.")
