import datetime as dt
import unittest

from scripts.update_profile_cards import activity_svg, collect_data, stats_svg


class ProfileCardTests(unittest.TestCase):
    def test_stats_reflect_api_values(self):
        profile = {"public_repos": 13, "followers": 0}
        repos = [{"stargazers_count": 1}, {"stargazers_count": 1}]
        svg = stats_svg(profile, repos)
        self.assertIn(">13</text>", svg)
        self.assertIn(">2</text>", svg)
        self.assertIn(">0</text>", svg)
        self.assertIn("GitHub REST API", svg)

    def test_activity_is_labeled_as_public_events_not_all_contributions(self):
        today = dt.date(2026, 12, 21)
        events = [
            {"created_at": "2026-12-20T08:00:00Z"},
            {"created_at": "2026-12-20T09:00:00Z"},
            {"created_at": "2026-01-01T00:00:00Z"},
        ]
        svg = activity_svg(events, today=today)
        self.assertIn("2 public events in the last 90 days", svg)
        self.assertIn("not a count of all GitHub contributions", svg)
        self.assertIn("#8aac62", svg)

    def test_collect_data_paginates_repositories_and_events(self):
        calls = []

        def fake_fetch(url):
            calls.append(url)
            if url.endswith("/users/demo"):
                return {"public_repos": 1, "followers": 0}
            if "/repos?" in url:
                return [{"stargazers_count": 0}]
            if "/events/public?" in url:
                return [{"created_at": "2026-12-20T00:00:00Z"}]
            raise AssertionError(f"unexpected URL: {url}")

        profile, repos, events = collect_data("demo", fetch=fake_fetch)
        self.assertEqual(profile["public_repos"], 1)
        self.assertEqual(len(repos), 1)
        self.assertEqual(len(events), 1)
        self.assertEqual(len(calls), 3)


if __name__ == "__main__":
    unittest.main()
