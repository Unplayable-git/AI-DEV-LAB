import unittest

from agent_network_demo import Coordinator, Result, Task, review


class AgentNetworkTests(unittest.TestCase):
    def setUp(self):
        self.coordinator = Coordinator()

    def test_routes_game_task_to_game_specialist(self):
        result = self.coordinator.assign(Task("game", "prototype a platformer"))
        self.assertEqual(result.specialist, "Game Development")

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            self.coordinator.assign(Task("unknown", "do a thing"))

    def test_review_marks_nonempty_result_as_reviewed(self):
        result = Result("Research", "A concise finding")
        reviewed = review(result)
        self.assertTrue(reviewed.reviewed)

    def test_review_rejects_empty_result(self):
        with self.assertRaises(ValueError):
            review(Result("Research", "   "))


if __name__ == "__main__":
    unittest.main()
