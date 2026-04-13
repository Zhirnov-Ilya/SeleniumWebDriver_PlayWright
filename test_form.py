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

@pytest.mark.parametrize("full_name, email, current_address, permanent_address, should_pass", [

    ("Ivan Ivanov", "ivan@mail.ru", "Correct Adress", "Also Correct Adress", True),
    ("Maria Ivanova", "maria@test.com", "Correct Adress", "Also Correct Adress", True),

    # Incorrect emails
    ("Alex Ivanov", "alex.mail.ru", "Correct Adress", "Also Correct Adress", False),
    ("Olga Ivanova", "olga@mail", "Correct Adress", "Also Correct Adress", False),
])

def test_text_box(driver, full_name, email, current_address, permanent_address, should_pass):

    
    driver.get("https://demoqa.com/text-box")


    driver.find_element(By.ID, "userName").send_keys(full_name)
    driver.find_element(By.ID, "userEmail").send_keys(email)
    driver.find_element(By.ID, "currentAddress").send_keys(current_address)
    driver.find_element(By.ID, "permanentAddress").send_keys(permanent_address)


    submit_btn = driver.find_element(By.ID, "submit")
    submit_btn.click()

    wait = WebDriverWait(driver, timeout=60, poll_frequency=15)

    if should_pass:

        output = wait.until(EC.visibility_of_element_located((By.ID, "output")))
        output_text = output.text

   
        assert full_name in output_text
        assert email in output_text
        assert current_address in output_text
        assert permanent_address in output_text

    else:

        email_field = driver.find_element(By.ID, "userEmail")
        wait.until(lambda d: "field-error" in email_field.get_attribute("class"))
        assert "field-error" in email_field.get_attribute("class")
  

