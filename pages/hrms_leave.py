from playwright.sync_api import Page

class HrmsLeavePage:
    def __init__(self,page:Page):
        self.page = page
        self.leave_link=page.get_by_test_id("navLeave")
        self.select_leave=page.get_by_test_id("leaveType")
        self.fromdate=page.get_by_test_id("leaveFrom")
        self.todate=page.get_by_test_id("leaveTo")
        self.halfday=page.get_by_test_id("halfDay")
        self.reason=page.get_by_test_id("leaveReason")
        self.apply_button=page.get_by_test_id("applyLeaveBtn")
        self.approve_button=page.get_by_test_id("approveBtn-1")
        self.reject_button=page.get_by_test_id("rejectBtn-2")
        self.approve_button2=page.get_by_test_id("approveBtn-3")

    def open(self):
        self.leave_link.click()

    def leave(self,sl,frmd,tod,rsn):
        self.select_leave.select_option(label=sl)
        self.fromdate.fill(frmd)
        self.todate.fill(tod)
        self.halfday.click()
        self.reason.fill(rsn)
        self.apply_button.click()
        self.approve_button.click()
        self.reject_button.click()
        self.approve_button2.click()