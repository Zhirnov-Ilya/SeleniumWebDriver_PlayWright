import pytest
import re
from playwright.sync_api import Page, expect


def test_select_menu_playwright(page: Page):
    page.goto("https://demoqa.com/select-menu")

    # 1) Select Value
    page.locator('//*[@id="withOptGroup"]').click()
    page.locator('//div[@role="listbox"]').wait_for()
    page.locator('//div[@role="option" and text()="Group 1, option 2"]').click()

    # 2) Select One
    page.locator('//*[@id="selectOne"]').click()
    page.locator('//div[@role="listbox"]').wait_for()
    page.locator('//div[@role="option" and text()="Prof."]').click()

    # 3) Multiselect
    page.locator('//div[contains(text(), "Select...")]/..').click()
    page.locator('//div[@role="listbox"]').wait_for()
    page.locator('//div[@role="option" and text()="Green"]').click()

    # Проверка 
    expect(page.locator('//div[@role="option" and text()="Green"]')).to_have_count(0)
    



@pytest.mark.parametrize("full_name, email, current, permanent, should_pass", [
    ("Ivan Ivanov", "ivan@mail.ru", "Correct Address", "Also Correct Address", True),
    ("Maria Ivanova", "maria@test.com", "Correct Address", "Also Correct Address", True),
    ("Alex Ivanov", "alex.mail.ru", "Correct Address", "Also Correct Address", False),
    ("Olga Ivanova", "olga@mail", "Correct Address", "Also Correct Address", False),
])
def test_text_box_playwright(page: Page, full_name, email, current, permanent, should_pass):
    page.goto("https://demoqa.com/text-box")

    page.fill("#userName", full_name)
    page.fill("#userEmail", email)
    page.fill("#currentAddress", current)
    page.fill("#permanentAddress", permanent)
    
    page.click("#submit")

    if should_pass:
        output = page.locator("#output")
        output.wait_for(state="visible")
        

        expect(output).to_contain_text(full_name)
        expect(output).to_contain_text(email)
        expect(output).to_contain_text(current)
        expect(output).to_contain_text(permanent)

    else:
        email_field = page.locator("#userEmail")
        expect(email_field).to_have_class(re.compile(r"field-error"))
