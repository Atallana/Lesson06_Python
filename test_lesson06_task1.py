from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_dynamic_loading():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    wait = WebDriverWait(driver, 15)
    # 1. Откройте страницу https://the-internet.herokuapp.com/dynamic_loading/2
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # 2. Найдите и нажмите на кнопку "Start"
    start_btn = driver.find_element(By.XPATH, "//button[text()='Start']")
    start_btn.click()

    # 3. Дождитесь появления текста "Hello World!"
    hello_element = wait.until(
            EC.visibility_of_element_located((
                By.XPATH, "//h4[text()='Hello World!']"))
    )

    # 4. Сделайте скриншот страницы
    driver.save_screenshot("screenshots/full_page_after.png")

    # 5. Проверьте, что появившийся текст равен "Hello World!"
    assert hello_element.text == "Hello World!", f"Текст элемента не 'Hello World!', а '{hello_element.text}'"

    driver.quit()
