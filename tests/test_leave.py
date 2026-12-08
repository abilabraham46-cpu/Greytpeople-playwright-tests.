from datetime import date, timedelta

from playwright.sync_api import expect

from pages.hrms_leave import HrmsLeavePage
from pages.hrms_login import HrmsLoginPage


def test_hrms_leave(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    leave_page = HrmsLeavePage(page)
    leave_page.open()
    leave_date = (date.today() + timedelta(days=2)).isoformat()
    leave_page.leave("Sick Leave",leave_date,leave_date,"High Fever")
    expect(page.get_by_text("Leave application submitted successfully!")).to_be_visible()
    leave_row = page.get_by_role("row").filter(has_text=leave_date)
    expect(leave_row).to_contain_text("Sick Leave")
    expect(leave_row).to_contain_text("Pending")


def test_hrms_leave_cannot_be_submitted_without_required_fields(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    leave_page = HrmsLeavePage(page)
    leave_page.open()
    leave_page.apply_button.click()

    expect(
        page.get_by_text("Leave application submitted successfully!")
    ).not_to_be_visible()


def test_hrms_leave_submits_multi_day_request(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    leave_page = HrmsLeavePage(page)
    leave_page.open()
    leave_page.select_leave.select_option(label="Sick Leave")
    from_date = (date.today() + timedelta(days=3)).isoformat()
    to_date = (date.today() + timedelta(days=5)).isoformat()
    leave_page.fromdate.fill(from_date)
    leave_page.todate.fill(to_date)
    leave_page.reason.fill("Multi-day leave test")
    leave_page.apply_button.click()

    expect(page.get_by_text("Leave application submitted successfully!")).to_be_visible()
    leave_row = page.get_by_role("row").filter(has_text=from_date)
    expect(leave_row).to_contain_text(to_date)
    expect(leave_row).to_contain_text("Pending")
