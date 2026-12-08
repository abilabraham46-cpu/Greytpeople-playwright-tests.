from playwright.sync_api import expect

from pages.hrms_login import HrmsLoginPage
from pages.hrms_payroll import HrmsPayrollPage


def test_hrms_payroll_download_slip(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    payroll_page = HrmsPayrollPage(page)
    payroll_page.open()
    payroll_page.select_period("July", "2024")
    expect(payroll_page.month_dropdown.locator("option:checked")).to_have_text("July")
    expect(payroll_page.year_dropdown.locator("option:checked")).to_have_text("2024")
    page.evaluate("window.scrollTo(0, 500)")
    with page.expect_event("dialog") as download_dialog:
        payroll_page.download_slip()
    assert download_dialog.value.message == "Downloading payslip for July 2024..."
