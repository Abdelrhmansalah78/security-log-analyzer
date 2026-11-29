
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.analyzer import analyze_logs, detect_brute_force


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

    def test_brute_force_detected(self):
        results = detect_brute_force(
            Path("sample_logs/ssh_sample.txt"),
            threshold=3,
            window_minutes=5
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["ip"], "192.0.2.10")
        self.assertEqual(results[0]["attempts"], 3)

    def test_no_alert_outside_time_window(self):
        with TemporaryDirectory() as directory:
            log_file = Path(directory) / "test.txt"

            log_file.write_text(
                "Nov 29 10:00:00 server sshd[1]: Failed password for root from 192.0.2.10 port 50000 ssh2\n"
                "Nov 29 10:06:00 server sshd[2]: Failed password for root from 192.0.2.10 port 50001 ssh2\n"
                "Nov 29 10:12:00 server sshd[3]: Failed password for root from 192.0.2.10 port 50002 ssh2\n",
                encoding="utf-8"
            )

            results = detect_brute_force(
                log_file,
                threshold=3,
                window_minutes=5
            )

            self.assertEqual(len(results), 0)


if __name__ == "__main__":
    unittest.main()
