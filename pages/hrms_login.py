from playwright.sync_api import Page

class HrmsLoginPage:
    def __init__(self,page:Page):
        self.page = page
        self.email=page.get_by_test_id("email-input")
        self.password=page.locator("#password")
        self.login_button = page.get_by_test_id("login-btn")


    def open(self):
        self.page.goto(
            "https://www.testerrank.com/hrms/login",
            wait_until="load",
        )

    def login(self,em,pwd):
        self.email.fill(em)
        self.password.fill(pwd)
        self.login_button.click()