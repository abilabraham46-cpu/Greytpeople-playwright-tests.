from playwright.sync_api import Page

class HrmsDirectoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.directory_link = page.get_by_test_id("navDirectory")
        self.employee_name = page.get_by_test_id("empSearch")
        self.employee_department = page.get_by_test_id("deptFilter")
        self.employee_designation = page.get_by_test_id("desigFilter")

    def open(self):
        self.directory_link.click()

    def search(self,emp_name,emp_dept,emp_desig):
        self.employee_name.fill(emp_name)
        self.employee_department.select_option(label=emp_dept)
        self.employee_designation.select_option(label=emp_desig)
