import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    return driver

def test_file_upload():
    driver = setup_driver()
    file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
    file_input.send_keys("C:\\Users\\Administrator\\Documents\\test.txt")  # Provide the path to your test file
    driver.implicitly_wait(5)  # Wait for the file to be uploaded
    upload = file_input.get_attribute("value")
    assert "test.txt" in upload  # Check if the file name is present in the input value

   # 提交完成之后的断言
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    driver.implicitly_wait(5)  # Wait for the submission to complete
    assert "Received!" in driver.page_source  # Check if the submission was successful
    driver.quit()