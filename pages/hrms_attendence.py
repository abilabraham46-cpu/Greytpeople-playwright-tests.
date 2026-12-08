from playwright.sync_api import Page

class HrmsAttendancePage:
    def __init__(self, page: Page):
        self.page = page
        self.attendance_link = page.get_by_test_id("navAttendance")
        self.checkin_button = page.get_by_test_id("checkInBtn")
        self.checkout_button = page.get_by_test_id("checkOutBtn")
        self.month_dropdown = page.get_by_test_id("calMonth")
        self.year_dropdown = page.get_by_test_id("calYear")

    def open(self):
        self.attendance_link.click()

    def attendance(self, month, year):
        self.checkin_button.click()
        self.checkout_button.click()
        self.month_dropdown.select_option(label=month)
        self.year_dropdown.select_option(label=year)