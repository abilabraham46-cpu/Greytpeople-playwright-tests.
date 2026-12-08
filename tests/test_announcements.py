from playwright.sync_api import expect

from pages.hrms_announcements import HrmsAnnouncementsPage
from pages.hrms_login import HrmsLoginPage


def test_hrms_medium_priority_read_announcement(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    announcements_page = HrmsAnnouncementsPage(page)
    announcements_page.open()
    announcements_page.select_medium_priority()
    announcements_page.select_read_status()

    expect(announcements_page.medium_read_announcement).to_be_visible()
    announcements_page.open_medium_read_announcement()
    expect(announcements_page.announcement_details).to_be_visible()
    expect(announcements_page.announcement_details).not_to_be_empty()


def test_hrms_high_priority_filter_excludes_medium_announcement(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    announcements_page = HrmsAnnouncementsPage(page)
    announcements_page.open()
    announcements_page.priority_filter.select_option(label="High")

    expect(
        announcements_page.priority_filter.locator("option:checked")
    ).to_have_text("High")
    expect(announcements_page.medium_read_announcement).not_to_be_visible()
