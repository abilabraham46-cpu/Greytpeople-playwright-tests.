from playwright.sync_api import expect

from pages.hrms_attendence import HrmsAttendancePage
from pages.hrms_login import HrmsLoginPage


def test_hrms_attendance(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    attendance_page = HrmsAttendancePage(page)
    attendance_page.open()
    attendance_page.attendance("August", "2025")
    expect(attendance_page.month_dropdown.locator("option:checked")).to_have_text(
        "August"
    )
    expect(attendance_page.year_dropdown.locator("option:checked")).to_have_text(
        "2025"
    )
    page.evaluate("window.scrollTo(0, 500)")
