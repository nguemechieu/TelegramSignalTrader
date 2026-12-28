import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.check_source import check_tree, decode_source, scan_source, ENTRYPOINTS, RUNTIME_HEADERS


class SourceSafetyTests(unittest.TestCase):
    def test_redacts_token_finding(self):
        fake = "123456789:" + "a" * 35
        findings = scan_source("MT4/Include/example.mqh", fake.encode())
        self.assertEqual(findings, ["Telegram-token-like literal"])
        self.assertNotIn(fake, " ".join(findings))

    def test_utf16_detects_token(self):
        fake = "123456789:" + "b" * 35
        self.assertIn("Telegram-token-like literal", scan_source("example.mq5", fake.encode("utf-16")))

    def test_credential_default_is_refused(self):
        self.assertEqual(scan_source(RUNTIME_HEADERS[0], b'input string InpToken="not-a-real-token";'),
                         ["nonempty credential or identity default"])

    def test_routing_default_is_refused(self):
        self.assertEqual(scan_source(RUNTIME_HEADERS[0], b"input long ChatID=-1234567;"),
                         ["nonzero private routing default"])

    def test_blank_inputs_and_zero_destinations_are_allowed(self):
        self.assertEqual(scan_source(RUNTIME_HEADERS[0], b'input string InpToken="";\ninput long ChatID=0;'), [])

    def test_startup_guard_required(self):
        self.assertIn("missing startup configuration guard", scan_source(ENTRYPOINTS[0], b"int OnInit() {}"))
        self.assertEqual(scan_source(ENTRYPOINTS[0], b"if(StringLen(InpToken)==0 || StringLen(InpUserNameFilter)==0)"), [])

    def test_utf8_bom(self):
        self.assertEqual(decode_source(b"\xef\xbb\xbfhello"), "hello")

    def test_missing_source_and_legacy_binaries_block_gate(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            stale = root / "MT4/Experts/TelegramSignalTrader.ex4"
            stale.parent.mkdir(parents=True)
            stale.write_bytes(b"unreviewed")
            problems = check_tree(root)
            self.assertTrue(any("required source missing" in value for value in problems))
            self.assertTrue(any("unreviewed compiled product file" in value for value in problems))


if __name__ == "__main__":
    unittest.main()
