from playwright.sync_api import Page


class HrmsPayrollPage:
    def __init__(self, page: Page):
        self.page = page
        self.payroll_link = page.get_by_test_id("navPayroll")
        self.month_dropdown = page.get_by_test_id("monthSelect")
        self.year_dropdown = page.get_by_test_id("yearSelect")
        self.view_slip_button = page.get_by_test_id("viewPayslipBtn")
        self.download_slip_button = page.get_by_test_id("downloadPayslip")

    def open(self):
        self.payroll_link.click()

    def select_period(self, month, year):
        self.month_dropdown.select_option(label=month)
        self.year_dropdown.select_option(label=year)
        self.view_slip_button.click()

    def download_slip(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.download_slip_button.click()
