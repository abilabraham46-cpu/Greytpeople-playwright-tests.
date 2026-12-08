from playwright.sync_api import expect

from pages.hrms_dashboard import HrmsDashboardPage
from pages.hrms_login import HrmsLoginPage
from pages.hrms_performance import HrmsPerformancePage


def test_hrms_performance_review(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    performance_page = HrmsPerformancePage(page)
    performance_page.open()
    expect(page.get_by_role("heading", name="Performance Review")).to_be_visible()

    performance_page.set_ratings(4, 3, 2, 3, 4, 4)
    performance_page.fill_self_assessment(
        "Delivered project milestones and supported teammates.",
        "Continue improving technical documentation.",
    )
    performance_page.fill_manager_comments("Review completed during automation test.")
    for category, rating in {
        "Technical": 4,
        "Communication": 3,
        "Teamwork": 2,
        "ProblemSolving": 3,
        "TimeManagement": 4,
        "Initiative": 4,
    }.items():
        expect(page.get_by_test_id(f"rating{category}-star-{rating}")).to_be_checked()
    expect(performance_page.key_achievements).to_have_value(
        "Delivered project milestones and supported teammates."
    )
    expect(performance_page.areas_of_improvement).to_have_value(
        "Continue improving technical documentation."
    )
    expect(performance_page.manager_comments).to_have_value(
        "Review completed during automation test."
    )
    page.evaluate("window.scrollBy(0, 650)")
    performance_page.submit()

    expect(page.get_by_text("Review submitted successfully")).to_be_visible()
    page.evaluate("window.scrollTo(0, 0)")
    dashboard_page = HrmsDashboardPage(page)
    dashboard_page.logout()
    expect(page).to_have_url("https://www.testerrank.com/hrms/login")


def test_hrms_performance_review_accepts_rating_boundaries(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    performance_page = HrmsPerformancePage(page)
    performance_page.open()
    performance_page.set_ratings(1, 5, 1, 5, 1, 5)

    for category, rating in {
        "Technical": 1,
        "Communication": 5,
        "Teamwork": 1,
        "ProblemSolving": 5,
        "TimeManagement": 1,
        "Initiative": 5,
    }.items():
        expect(page.get_by_test_id(f"rating{category}-star-{rating}")).to_be_checked()
