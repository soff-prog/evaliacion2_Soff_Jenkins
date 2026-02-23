from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ContactUsPage:
    URL = "https://webdriveruniversity.com/Contact-Us/contactus.html"

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    first_name = (By.NAME, "first_name")
    last_name = (By.NAME, "last_name")
    email = (By.NAME, "email")
    comments = (By.NAME, "message")
    submit = (By.CSS_SELECTOR, "input[type='submit']")

    success_heading = (By.TAG_NAME, "h1")
    error_text = (By.TAG_NAME, "body")

    def load(self):
        self.driver.get(self.URL)

    def fill_form(self, first: str, last: str, email: str, comments: str):
        self.wait.until(EC.visibility_of_element_located(self.first_name))

        self.driver.find_element(*self.first_name).clear()
        self.driver.find_element(*self.first_name).send_keys(first)

        self.driver.find_element(*self.last_name).clear()
        self.driver.find_element(*self.last_name).send_keys(last)

        self.driver.find_element(*self.email).clear()
        self.driver.find_element(*self.email).send_keys(email)

        self.driver.find_element(*self.comments).clear()
        self.driver.find_element(*self.comments).send_keys(comments)

    def submit_form(self):
        self.driver.find_element(*self.submit).click()

    def get_success_message(self) -> str:
        element = self.wait.until(
            EC.visibility_of_element_located(self.success_heading)
        )
        return element.text.strip()

    def get_error_message(self) -> str:
        element = self.wait.until(
            EC.presence_of_element_located(self.error_text)
        )
        return element.text.strip()