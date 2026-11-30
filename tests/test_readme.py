# Copyright 2026 Captain James
# SPDX-License-Identifier: Apache-2.0
"""The README is the PyPI project page, where a relative link does not resolve."""

from __future__ import annotations

import re
import unittest

from tests.support import ROOT

# An inline link `[text](target)` or a reference definition `[label]: target`.
INLINE = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+[^)]*)?\)")
DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+.*)?$", re.MULTILINE)
ALLOWED = ("http://", "https://", "mailto:", "#")


class ReadmeLinkTests(unittest.TestCase):
    def test_every_link_target_is_absolute_an_anchor_or_mailto(self) -> None:
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        targets = INLINE.findall(text) + DEFINITION.findall(text)
        self.assertTrue(targets, "the README has no links to check")
        relative = [target for target in targets if not target.startswith(ALLOWED)]
        self.assertEqual([], relative, "PyPI does not resolve relative links; use absolute URLs")


if __name__ == "__main__":
    unittest.main()
