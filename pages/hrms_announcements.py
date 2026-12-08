from playwright.sync_api import Page


class HrmsAnnouncementsPage:
    def __init__(self, page: Page):
        self.page = page
        self.announcements_link = page.get_by_test_id("navAnnouncements")
        self.priority_filter = page.get_by_test_id("announcement-priority")
        self.read_filter = page.get_by_test_id("filter-read")
        self.medium_read_announcement = page.get_by_test_id("announcement-6")
        self.announcement_details = page.get_by_test_id("announcement-detail-6")

    def open(self):
        self.announcements_link.click()

    def select_medium_priority(self):
        self.priority_filter.select_option(label="Medium")

    def select_read_status(self):
        self.read_filter.click()

    def open_medium_read_announcement(self):
        self.medium_read_announcement.click()
