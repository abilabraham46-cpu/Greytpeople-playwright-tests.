import re

from playwright.sync_api import expect

from pages.hrms_directory import HrmsDirectoryPage
from pages.hrms_login import HrmsLoginPage


def test_hrms_directory_search(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    directory_page = HrmsDirectoryPage(page)
    directory_page.open()
    directory_page.search("ar", "Engineering", "DevOps Engineer")
    expect(directory_page.employee_name).to_have_value("ar")
    expect(
        directory_page.employee_department.locator("option:checked")
    ).to_have_text("Engineering")
    expect(
        directory_page.employee_designation.locator("option:checked")
    ).to_have_text("DevOps Engineer")
    employee_rows = page.get_by_test_id("employeeTable").locator("tbody tr")
    expect(employee_rows).not_to_have_count(0)
    for index in range(employee_rows.count()):
        row = employee_rows.nth(index)
        expect(row.locator('[data-testid^="empName-"]')).to_contain_text(
            re.compile("ar", re.IGNORECASE)
        )
        expect(row.locator('[data-testid^="empDept-"]')).to_have_text("Engineering")
        expect(row.locator('[data-testid^="empDesig-"]')).to_have_text(
            "DevOps Engineer"
        )


def test_hrms_directory_search_with_no_matching_employee(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    directory_page = HrmsDirectoryPage(page)
    directory_page.open()
    directory_page.employee_name.fill("NoSuchEmployee-987654")

    employee_rows = page.get_by_test_id("employeeTable").locator("tbody tr")
    expect(employee_rows).to_have_count(1)
    expect(employee_rows).to_contain_text("No employees found matching your criteria.")


def test_hrms_directory_search_by_partial_name(page):
    login_page = HrmsLoginPage(page)
    login_page.open()
    login_page.login("rahul@greytpeople.com", "Hrms@123")
    expect(page).to_have_url("https://www.testerrank.com/hrms")

    directory_page = HrmsDirectoryPage(page)
    directory_page.open()
    directory_page.employee_name.fill("ar")

    employee_rows = page.get_by_test_id("employeeTable").locator("tbody tr")
    expect(employee_rows).not_to_have_count(0)
    for index in range(employee_rows.count()):
        expect(
            employee_rows.nth(index).locator('[data-testid^="empName-"]')
        ).to_contain_text(re.compile("ar", re.IGNORECASE))
