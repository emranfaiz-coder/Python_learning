import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = None


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="firefox")


@pytest.fixture(scope="function")
def browserinvoke(request):
    global driver
    browser_name = request.config.getoption("browser_name")

    # Create Chrome options
    options = Options()

    # Disable Chrome password manager + popup + notifications
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
    }

    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--disable-features=PasswordManagerUI")

    if browser_name == "chrome":
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    elif browser_name == "edge":
        driver = webdriver.Edge()

    elif browser_name == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError("Invalid browser. Use: chrome / edge / firefox")

    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver
    driver.quit()
