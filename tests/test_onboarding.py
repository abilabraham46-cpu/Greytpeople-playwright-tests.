from playwright.sync_api import expect

from pages.hrms_login import HrmsLoginPage
from pages.hrms_onboarding import HrmsOnboardingPage


def test_hrms_onboarding_page(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    onboarding_page = HrmsOnboardingPage(page)
    onboarding_page.open()

    expect(page.get_by_role("heading", name="New Employee Onboarding")).to_be_visible()
    onboarding_page.fill_personal_info(
        "Test Employee",
        "1995-05-15",
        "Male",
        "9876543210",
        "onboarding.test@example.com",
        "123 Test Street",
        "Test Contact - 9876501234",
    )
    onboarding_page.next_step()

    onboarding_page.fill_education_experience(
        "B.E.",
        "Test University",
        "2020",
        "Previous Test Company",
        "QA Engineer",
        "3",
    )
    onboarding_page.next_step()

    onboarding_page.fill_bank_details(
        "Test Bank",
        "123456789012",
        "SBIN0001234",
    )
    onboarding_page.next_step()

    expect(page.get_by_role("heading", name="Step 4: Review & Submit")).to_be_visible()
    expect(page.get_by_text("Test Employee", exact=True)).to_be_visible()
    expect(page.get_by_text("onboarding.test@example.com", exact=True)).to_be_visible()
    expect(page.get_by_text("Test University", exact=True)).to_be_visible()
    expect(page.get_by_text("QA Engineer", exact=True)).to_be_visible()
    expect(page.get_by_text("Test Bank", exact=True)).to_be_visible()
    expect(page.get_by_text("123456789012", exact=True)).to_be_visible()

    onboarding_page.submit()


def test_hrms_onboarding_retains_personal_data_when_navigating_back(
    page,
):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    onboarding_page = HrmsOnboardingPage(page)
    onboarding_page.open()
    onboarding_page.fill_personal_info(
        "Navigation Test Employee",
        "1995-05-15",
        "Male",
        "9876543210",
        "navigation.test@example.com",
        "123 Test Street",
        "Test Contact - 9876501234",
    )
    onboarding_page.next_step()
    expect(
        page.get_by_role("heading", name="Step 2: Education & Experience")
    ).to_be_visible()

    onboarding_page.previous_button.click()

    expect(page.get_by_label("Full Name")).to_have_value("Navigation Test Employee")
    expect(page.get_by_label("Email Address")).to_have_value(
        "navigation.test@example.com"
    )


def test_hrms_onboarding_requires_personal_information(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    onboarding_page = HrmsOnboardingPage(page)
    onboarding_page.open()
    onboarding_page.next_step()

    expect(page.get_by_role("heading", name="New Employee Onboarding")).to_be_visible()
