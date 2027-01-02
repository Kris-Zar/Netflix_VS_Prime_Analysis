"""Regression tests for the interactive catalog analysis (no network or real catalog required)."""
import contextlib
import io
import os
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SCRIPT = Path(__file__).resolve().parents[1] / "Netflix_Vs_Amazon.py"
COLUMNS = ["type", "rating", "release_year"]


class CatalogAnalysisTests(unittest.TestCase):
    def run_menu(self, choice, netflix, prime):
        # Use temporary CSVs beside a copy of the actual script and run from a
        # different working directory, just like a user invoking an absolute path.
        plt.close("all")
        self.addCleanup(plt.close, "all")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / SCRIPT.name
            shutil.copyfile(SCRIPT, script)
            pd.DataFrame(netflix, columns=COLUMNS).to_csv(root / "Netflix.csv", index=False)
            pd.DataFrame(prime, columns=COLUMNS).to_csv(root / "Prime.csv", index=False)
            elsewhere = root / "elsewhere"
            elsewhere.mkdir()
            stdout = io.StringIO()
            previous = Path.cwd()
            try:
                os.chdir(elsewhere)
                with patch("builtins.input", return_value=choice), patch.object(plt, "show"), contextlib.redirect_stdout(stdout):
                    runpy.run_path(str(script), run_name="__main__")
            finally:
                os.chdir(previous)
            return stdout.getvalue()

    def test_counts_include_other_and_missing_types(self):
        output = self.run_menu("2", [
            (" Movie ", "PG", 2020), ("TV Show", "PG", 2021),
            ("Other", None, 2021), (None, None, 2021)
        ], [])
        self.assertIn("Total Titles: 4\nMovies: 1\nTV Shows: 1\nOther / missing: 2", output)
        self.assertIn("Total Titles: 0\nMovies: 0\nTV Shows: 0\nOther / missing: 0", output)

    def test_pie_handles_an_empty_catalog(self):
        self.run_menu("1", [("Movie", "PG", 2020), ("Other", None, 2021)], [])
        left, right = plt.gcf().axes
        self.assertEqual(len(left.patches), 2)
        self.assertTrue(any(text.get_text() == "No catalog titles" for text in right.texts))

    def test_ratings_align_labels_and_keep_missing(self):
        self.run_menu("3", [("Movie", "PG", 2020), ("Movie", None, 2021)],
                      [("TV Show", "R", 2020), ("Movie", "R", 2020)])
        ax = plt.gcf().axes[0]
        labels = [tick.get_text() for tick in ax.get_xticklabels()]
        self.assertEqual(labels, ["R", "Missing rating", "PG"])
        self.assertEqual([list(bar.datavalues) for bar in ax.containers], [[0, 1, 1], [2, 0, 0]])

    def test_years_share_a_calendar_window_with_zero_gaps(self):
        self.run_menu("4", [("Movie", "PG", 2024), ("Movie", "PG", 2022)],
                      [("TV Show", "R", 2024)])
        netflix, prime = plt.gcf().axes[0].lines
        self.assertEqual(list(netflix.get_xdata()), list(range(2005, 2025)))
        self.assertEqual(list(prime.get_xdata()), list(netflix.get_xdata()))
        self.assertEqual(list(netflix.get_ydata())[-3:], [1, 0, 1])
        self.assertEqual(list(prime.get_ydata())[-3:], [0, 0, 1])

    def test_invalid_years_do_not_distort_the_calendar_window(self):
        self.run_menu("4", [
            ("Movie", "PG", 2024), ("Movie", "PG", "bad"),
            ("Movie", "PG", "inf"), ("Movie", "PG", 2025.5),
            ("Movie", "PG", 10000), ("Movie", "PG", None),
        ], [("TV Show", "R", 2023), ("Movie", "R", "-inf")])
        netflix, prime = plt.gcf().axes[0].lines
        self.assertEqual(list(netflix.get_xdata()), list(range(2005, 2025)))
        self.assertEqual(list(netflix.get_ydata())[-2:], [0, 1])
        self.assertEqual(list(prime.get_ydata())[-2:], [1, 0])
        self.assertIn("No valid release years", self.run_menu(
            "4", [("Movie", "PG", "inf")], [("Movie", "R", 2024.5)]))

    def test_empty_rating_and_year_data(self):
        self.assertIn("No rating records", self.run_menu("3", [], []))
        self.assertIn("No valid release years", self.run_menu("4", [], []))

    def test_invalid_menu_choice(self):
        self.assertIn("Invalid Code", self.run_menu("99", [], []))


if __name__ == "__main__":
    unittest.main()
