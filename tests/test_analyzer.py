
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.analyzer import analyze_logs


class TestSSHLogAnalyzer(unittest.TestCase):

    def test_failed_login_counts(self):
        results = analyze_logs(
            Path("sample_logs/ssh_sample.txt")
        )

        self.assertEqual(sum(results.values()), 4)
        self.assertEqual(results["192.0.2.10"], 3)
        self.assertEqual(results["203.0.113.15"], 1)

    def test_successful_login_not_counted(self):
        with TemporaryDirectory() as directory:
            log_file = Path(directory) / "test.txt"

            log_file.write_text(
                "Accepted password for user from "
                "192.0.2.10 port 50000 ssh2\n",
                encoding="utf-8"
            )

            results = analyze_logs(log_file)

            self.assertEqual(sum(results.values()), 0)


if __name__ == "__main__":
    unittest.main()
