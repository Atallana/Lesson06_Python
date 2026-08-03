from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait

def test_session_storage_auth():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    WebDriverWait(driver, 15)
    # Откройте страницу https://gitflic.ru/
    driver.get("https://gitflic.ru/")

    # Установите cookie пользователя 1.
    driver.add_cookie({
        "name": "SESSION",
        "value": "OWI5YzViOWItZDQ3Yi00NGRmLTk1ZjYtYzQ1ZDc4YWE5YjU3",
        "domain": "gitflic.ru"
    })

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 1.
    driver.get("https://gitflic.ru/user/phne-p3zn5wmt")

    # Сохраните текущий URL.
    url_user1 = driver.current_url

    # Разлогиньтесь (очистите куки).
    driver.delete_all_cookies()

    # Установите cookie пользователя 2.
    driver.add_cookie({
        "name": "SESSION",
        "value": "Yzg1YjgwNzYtNWMyNi00MDIxLThkMzEtMGYzODA5Y2Q1N2Vh",
        "domain": "gitflic.ru"
    })

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 2.
    driver.get("https://gitflic.ru/user/atallana777")

    # Сохраните текущий URL.
    url_user2 = driver.current_url

    # Проверьте, что URL для пользователя 1 и пользователя 2 различаются.
    assert url_user1 != url_user2, "URLs должны отличаться"

    driver.quit()
