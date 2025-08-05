from playwright.sync_api import sync_playwright,expect


def test_second(setup_playwright):

    page = setup_playwright

    # Открыть сайт ASOS
    page.goto("https://www.asos.com/")

    # Ввести запрос в строку поиска
    page.fill('input[type="search"]', 'summer dress')
    page.keyboard.press("Enter")
    page.wait_for_timeout(3000)

    # Подождать загрузку результатов
    expect(page.locator('p:has-text("summer dress")')).to_be_visible()


    page.close()
