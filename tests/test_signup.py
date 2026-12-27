"""Run with: uv run python -m unittest discover tests"""

import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import requests
from streamlit import cache_resource
from streamlit.testing.v1 import AppTest

from tofu_signup.soap import Outcome, SoapResponse, classify

KEY = "test-key-" + "x" * 24
SETTINGS = {"TOFU_SIGNUP_KEY": KEY, "TOFU_SOAP_USER": "u", "TOFU_SOAP_PASS": "p", "TOFU_DEBUG": "0"}
CREATED = SoapResponse(200, False, "Account created: BOB401", "")


class PageTest(unittest.TestCase):
    def open(self, key=None, **settings):
        cache_resource.clear()
        patcher = patch.dict(os.environ, SETTINGS | settings)
        patcher.start()
        self.addCleanup(patcher.stop)
        page = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
        if key is not None:
            page.query_params["k"] = key
        page.run()
        self.assertFalse(page.exception)
        return page

    def submit(self, page, name, password, **execute):
        page.text_input[0].set_value(name)
        page.text_input[1].set_value(password)
        with patch("tofu_signup.soap.execute", **execute) as sent:
            page.button[0].click().run()
        self.assertFalse(page.exception)
        return sent

    def test_no_form_without_the_key(self):
        for key in (None, "", "wrong", KEY + "x", "é"):
            self.assertEqual(len(self.open(key).text_input), 0, key)

    def test_creates_an_account(self):
        page = self.open(KEY)
        sent = self.submit(page, "bob401", "longenough", return_value=CREATED)
        self.assertEqual(sent.call_args.args[3], "account create BOB401 longenough")
        self.assertIn("BOB401", page.success[0].value)
        self.assertEqual(len(page.code), 0)

    def test_shows_the_realmlist_when_set(self):
        page = self.open(KEY, TOFU_REALMLIST="play.example.org")
        self.submit(page, "bob", "longenough", return_value=CREATED)
        self.assertEqual(page.code[0].value, "set realmlist play.example.org")

    def test_server_down(self):
        page = self.open(KEY)
        self.submit(page, "bob", "longenough", side_effect=requests.ConnectionError)
        self.assertIn("not reachable", page.error[0].value)

    def test_bad_input_never_reaches_the_server(self):
        for name, password in (("bob smith", "longenough"), ("bob", "has space1"), ("bob", ""), ("", "longenough"), ("bob", "short77"), ("bob", "x" * 17), ("frostmage", "FrostMage")):
            sent = self.submit(self.open(KEY), name, password, return_value=CREATED)
            sent.assert_not_called()


class ClassifyTest(unittest.TestCase):
    def test_outcomes(self):
        self.assertIs(classify(CREATED), Outcome.CREATED)
        self.assertIs(classify(SoapResponse(401, True, "", "")), Outcome.AUTH_FAIL)
        self.assertIs(classify(SoapResponse(403, True, "", "")), Outcome.AUTH_FAIL)
        self.assertIs(classify(SoapResponse(500, True, "Account with this name already exist!", "")), Outcome.TAKEN)
        self.assertIs(classify(SoapResponse(500, True, "other", "")), Outcome.UNKNOWN)


if __name__ == "__main__":
    unittest.main()
