import os
import time
import pytest
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import ChromiumDriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    options = Options()
    options.binary_location = os.path.join(os.getcwd(), "chrome-win64", "chrome.exe")
    service = Service(executable_path=os.path.join(os.getcwd(), "chromedriver-win64", "chromedriver.exe"))
    driver = ChromiumDriver(browser_name="Chrome", vendor_prefix="Google", options=options, service=service)
    driver.maximize_window()
    yield driver
    driver.quit() 

def test_select_menu(driver):
    driver.get("https://demoqa.com/select-menu")

    # 1) Select Value Group 1, option 2
    select_value = (By.XPATH, '//*[@id="withOptGroup"]')
    element = driver.find_element(*select_value).click()

    select_value_menu = (By.XPATH, '//*[@id="withOptGroup"]//*[contains(@class, "menu")]')
    wait = WebDriverWait(driver, timeout=60, poll_frequency=15)
    wait.until(EC.visibility_of_all_elements_located(select_value_menu))

    select_value_certain_value = (By.XPATH, '//*[contains(@class, "option") and text() = "Group 1, option 2"]')
    element = driver.find_element(*select_value_certain_value).click()

    # 2) Select One Prof.
    select_one = (By.XPATH, '//*[@id="selectOne"]')
    element = driver.find_element(*select_one)
    element.click()

    select_one_menu = (By.XPATH, '//*[@id="selectOne"]//*[contains(@class, "menu")]')
    wait.until(EC.visibility_of_all_elements_located(select_one_menu))

    select_one_certain_one = (By.XPATH, '//*[contains(@class, "option") and text() = "Prof."]')
    element = driver.find_element(*select_one_certain_one)
    element.click()

    wait.until(EC.invisibility_of_element_located(select_one_menu))

    # 3) Multiselect drop down
    multiselect_locator = (By.XPATH, '//div[contains(text(), "Select...")]/..')
    driver.find_element(*multiselect_locator).click()

    
    menu_locator = (By.XPATH, '//div[@role="listbox"]')
    wait.until(EC.visibility_of_element_located(menu_locator))
    
    driver.find_element(By.XPATH, '//div[@role="option" and text()="Green"]').click()

     # Проверяем, что Green исчез из открытого меню
    green_options = driver.find_elements(By.XPATH, '//div[@role="option" and text()="Green"]')
    assert len(green_options) == 0
    time.sleep(3)





