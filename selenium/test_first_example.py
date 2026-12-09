from selenium import webdriver
from selenium.webdriver.common.by import By

def test_eight_components():
    # Start the driver session
    driver = setup()

    # request information about browser
    title = driver.title
    assert title == "Web form"

    # wait
    driver.implicitly_wait(0.5)

    # Find elements
    text_box = driver.find_element(by=By.NAME, value="my-text")
    submit_button =  driver.find_element(by = By.CSS_SELECTOR, value="button")

    # Act on an element
    text_box.send_keys("Selenium")
    driver.implicitly_wait(10)
    submit_button.click()

    message = driver.find_element(by=By.ID, value="message")
    value = message.text
    assert value == "Received!"
    teardown(driver)

    driver.quit()

def setup():
    driver = webdriver.Chrome()
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    return driver

def teardown(driver):
    driver.quit()