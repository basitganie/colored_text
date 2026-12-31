import unittest

from color_ur_text import ColoredText


class HighlightTextTests(unittest.TestCase):
    def test_highlights_all_matches_preserving_case(self):
        result = ColoredText.highlight_text("Fox fox FOX", "fox", ColoredText.RED)
        self.assertEqual(result, "\033[31mFox\033[0m \033[31mfox\033[0m \033[31mFOX\033[0m")

    def test_case_sensitive_highlights_only_literal_matches(self):
        result = ColoredText.highlight_text(
            "A.b a.b axb", "a.b", bg_color=ColoredText.BG_YELLOW, case_sensitive=True
        )
        self.assertEqual(result, "A.b \033[43ma.b\033[0m axb")

    def test_empty_or_missing_pattern_leaves_text_unchanged(self):
        for pattern in ("", "cat"):
            self.assertEqual(ColoredText.highlight_text("fox", pattern, ColoredText.RED), "fox")
