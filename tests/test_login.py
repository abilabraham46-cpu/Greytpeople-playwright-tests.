import pytest
from playwright.sync_api import expect

from pages.hrms_login import HrmsLoginPage


def test_valid_hrms_login(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")


def test_hrms_login_rejects_invalid_password(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "InvalidPassword")

    expect(page).to_have_url("https://www.testerrank.com/hrms/login")
    expect(login_page.login_button).to_be_visible()


def test_hrms_login_rejects_malformed_email(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("not-an-email", "Hrms@123")

    expect(page).to_have_url("https://www.testerrank.com/hrms/login")


def test_hrms_login_with_empty_credentials_stays_on_login(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("", "")

    expect(page).to_have_url("https://www.testerrank.com/hrms/login")


def test_hrms_login_form_shows_email_password_and_sign_in(page):
    login_page = HrmsLoginPage(page)
    login_page.open()

    expect(login_page.email).to_be_visible()
    expect(login_page.password).to_be_visible()
    expect(login_page.login_button).to_be_visible()


@pytest.mark.parametrize(
    ("email", "password"),
    [
        ("rahul@greytpeople.com", ""),
        ("", "InvalidPassword"),
    ],
    ids=["empty-password", "empty-email"],
)
def test_hrms_login_requires_email_and_password(page, email, password):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login(email, password)

    expect(page).to_have_url("https://www.testerrank.com/hrms/login")
