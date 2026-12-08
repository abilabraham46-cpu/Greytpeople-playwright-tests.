from playwright.sync_api import Page


class HrmsDashboardPage:
    def __init__(self, page: Page):
        self.dashboard_link = page.get_by_test_id("navDashboard")
        self.logout_button = page.get_by_test_id("logoutBtn")

    def open(self):
        self.dashboard_link.click()

    def logout(self):
        self.logout_button.click()
