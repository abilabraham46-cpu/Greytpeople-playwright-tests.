from playwright.sync_api import Page


class HrmsPerformancePage:
    def __init__(self, page: Page):
        self.page = page
        self.performance_link = page.get_by_test_id("navPerformance")
        self.key_achievements = page.get_by_test_id("self-achievements")
        self.areas_of_improvement = page.get_by_test_id("self-improvement")
        self.manager_comments = page.get_by_test_id("manager-comments")
        self.submit_button = page.get_by_test_id("submit-review-btn")

    def open(self):
        self.performance_link.click()

    def set_ratings(
        self,
        technical_skills: int,
        communication: int,
        teamwork: int,
        problem_solving: int,
        time_management: int,
        initiative: int,
    ):
        ratings = {
            "Technical": technical_skills,
            "Communication": communication,
            "Teamwork": teamwork,
            "ProblemSolving": problem_solving,
            "TimeManagement": time_management,
            "Initiative": initiative,
        }

        for category, rating in ratings.items():
            if not 1 <= rating <= 5:
                raise ValueError(f"{category} rating must be between 1 and 5")
            self.page.get_by_test_id(f"rating{category}-star-{rating}").check()

    def fill_self_assessment(self, key_achievements: str, areas_of_improvement: str):
        self.key_achievements.fill(key_achievements)
        self.areas_of_improvement.fill(areas_of_improvement)

    def fill_manager_comments(self, comments: str):
        self.manager_comments.fill(comments)

    def submit(self):
        self.submit_button.click()
