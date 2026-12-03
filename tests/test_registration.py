from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

def test_successful_registration(driver, page_url):

    driver.get(page_url)

    driver.find_element(
        By.ID, "name"
    ).send_keys("Anitha Kumar")

    driver.find_element(
        By.ID, "email"
    ).send_keys("anitha@example.com")

    driver.find_element(
        By.ID, "phone"
    ).send_keys("9876543210")

    dropdown = Select(
        driver.find_element(By.ID, "course")
    )

    dropdown.select_by_value("python")

    driver.find_element(
        By.ID, "submit-button"
    ).click()

    message = driver.find_element(
        By.ID, "success-message"
    ).text

    assert message == "Registration successful for Anitha Kumar!"
