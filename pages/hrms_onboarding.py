from playwright.sync_api import Page


class HrmsOnboardingPage:
    def __init__(self, page: Page):
        self.page = page
        self.onboarding_link = page.get_by_test_id("navOnboarding")
        self.previous_button = page.get_by_role("button", name="Previous")
        self.next_button = page.get_by_role("button", name="Next")
        self.submit_button = page.get_by_role("button", name="Submit Application")

    def open(self):
        self.onboarding_link.click()

    def fill_personal_info(
        self, full_name, date_of_birth, gender, phone, email, address, emergency_contact
    ):
        self.page.get_by_label("Full Name").fill(full_name)
        self.page.get_by_label("Date of Birth").fill(date_of_birth)
        self.page.get_by_label("Gender").select_option(label=gender)
        self.page.get_by_label("Phone Number").fill(phone)
        self.page.get_by_label("Email Address").fill(email)
        self.page.get_by_test_id("address").fill(address)
        self.page.get_by_label("Emergency Contact").fill(emergency_contact)

    def fill_education_experience(
        self,
        qualification,
        institution,
        year_of_passing,
        previous_company="",
        designation="",
        years_of_experience="",
    ):
        self.page.get_by_label("Highest Qualification").select_option(label=qualification)
        self.page.get_by_label("University / Institution").fill(institution)
        self.page.get_by_label("Year of Passing").fill(year_of_passing)
        self.page.get_by_label("Previous Company").fill(previous_company)
        self.page.get_by_label("Designation").fill(designation)
        self.page.get_by_label("Years of Experience").fill(years_of_experience)

    def fill_bank_details(self, bank_name, account_number, ifsc_code):
        self.page.get_by_label("Bank Name").fill(bank_name)
        self.page.get_by_label("Account Number").fill(account_number)
        self.page.get_by_label("IFSC Code").fill(ifsc_code)

    def next_step(self):
        self.next_button.click()

    def submit(self):
        self.submit_button.scroll_into_view_if_needed()
        self.submit_button.click()
