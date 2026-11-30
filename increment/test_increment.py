#!/usr/bin/env python3
"""
Tests for the Increment extension.

Run with the inkex library available:  python3 -m unittest test_increment
"""

import ast
import gettext
import io
import os
import tempfile
import unittest
from argparse import Namespace
from contextlib import redirect_stderr

from lxml import etree

from increment import IncrementText, TextTransformer, _


def make_transformer(**changes):
    """Return a transformer with the default parameters plus the changes."""
    options = {
        "increment": 1, "counter": False, "count_from": "1",
        "process": "numbers", "pattern": "$", "decimal": ".",
        "stand_alone": True, "force_period": False, "replace_text": False,
        "whole_word": False,
    }
    options.update(changes)
    return TextTransformer(Namespace(**options))


class TransformTestCase(unittest.TestCase):
    """Base class with a helper to check several texts."""

    def check(self, cases, **options):
        """Check pairs of (text, expected) with a new transformer each."""
        for text, expected in cases:
            with self.subTest(text=text, **options):
                result = make_transformer(**options).transform(text)
                self.assertEqual(result, expected)


class StandAloneNumbersTest(TransformTestCase):
    """Numbers mode on texts made of a single number."""

    def test_numbers_are_incremented(self):
        """Signs, spaces and decimals are handled."""
        self.check([
            ("5", "6"), ("-5", "-4"), ("+5", "+6"), (" 12 ", " 13 "),
            ("-1.5", "-0.5"), ("-0.5", "0.5"), ("1.50", "2.50"),
        ])

    def test_other_texts_are_untouched(self):
        """Texts that are not a single number do not change."""
        texts = [
            "$100", "a5", "#12", "x2024", "m²", "H₂", "-²", "-abc",
            "abc 5 def", "1,2,3", "5.", "", " ", "12\n",
        ]
        self.check([(text, text) for text in texts])

    def test_decrement_crosses_zero(self):
        """The sign is right when the result crosses zero."""
        self.check([("0.5", "-0.5"), ("1", "0")], increment=-1)

    def test_leading_zeros(self):
        """Leading zeros are preserved."""
        self.check([("007", "008"), ("-007", "-006"), ("099", "100")])
        self.check([("010", "009"), ("100", "99")], increment=-1)

    def test_separators_removed_by_default(self):
        """Thousands separators are dropped if not requested."""
        self.check([("1,500", "1501"), ("1,000,000", "1000001")])
        self.check([("1.500,5", "1501,5")], decimal=",")

    def test_separators_added_on_request(self):
        """Thousands separators are written if requested."""
        self.check(
            [("1,500", "1,501"), ("999", "1,000"), ("-1000", "-999"),
             ("0007", "0008")],
            force_period=True,
        )
        self.check(
            [("1.234,5", "1.235,5")], decimal=",", force_period=True
        )


class MixedNumbersTest(TransformTestCase):
    """Numbers mode on texts mixing numbers and other characters."""

    def test_every_number_is_incremented(self):
        """Each number in the text changes on its own."""
        self.check(
            [
                ("abc 5 def", "abc 6 def"), ("1,2,3", "2,3,4"),
                ("precio -1.5", "precio -0.5"),
                ("precio -0.5", "precio 0.5"), ("(-5)", "(-4)"),
                ("A-5", "A-6"), ("10-20", "11-21"), ("item 5.", "item 6."),
                ("$-0.5", "$0.5"), ("m² 2", "m² 3"),
            ],
            stand_alone=False,
        )


class CountingTest(TransformTestCase):
    """Counting with numbers and letters."""

    def count(self, texts, **options):
        """Return the texts processed with a single counter."""
        options.setdefault("counter", True)
        options.setdefault("stand_alone", False)
        transformer = make_transformer(**options)
        return [transformer.transform(text) for text in texts]

    def test_numbers(self):
        """The sequence continues across texts."""
        self.assertEqual(
            self.count(["a 9 b 9", "9"], count_from="-1"),
            ["a -1 b 0", "1"],
        )

    def test_step_and_leading_zeros(self):
        """The step and the leading zeros of the start are used."""
        self.assertEqual(
            self.count(["x x x"], process="letters", count_from="008",
                       increment=5),
            ["008 013 018"],
        )

    def test_plus_sign_and_spaces_in_start(self):
        """A plus sign or spaces in the start are accepted."""
        for start in ("+5", " 5"):
            self.assertEqual(
                self.count(["1 1"], count_from=start), ["5 6"]
            )

    def test_letters_follow_spreadsheet_sequence(self):
        """After "z" comes "aa"."""
        self.assertEqual(
            self.count(["1 1 1"], count_from="y"), ["y z aa"]
        )
        self.assertEqual(
            self.count(["1 1"], count_from="AZ"), ["AZ BA"]
        )

    def test_decimals_are_preserved(self):
        """The decimal part of the replaced number is kept."""
        self.assertEqual(self.count(["7.50"]), ["1.50"])

    def test_accented_word_counts_once(self):
        """A word with accented letters is a single match."""
        self.assertEqual(
            self.count(["canción año"], process="letters", count_from="a"),
            ["a b"],
        )

    def test_replace_any_text(self):
        """Every non-blank text is replaced."""
        self.assertEqual(
            self.count(["hola", " ", "A12"], replace_text=True,
                       stand_alone=True),
            ["1", " ", "2"],
        )

    def test_replace_text_needs_counter(self):
        """Replacing text has no effect without counting."""
        self.check(
            [("hola", "hola"), ("A12", "A12")], replace_text=True
        )

    def test_invalid_start(self):
        """An invalid start is rejected."""
        for start in ("", "1.5", "²", "!", "a1", "1,000", "ñ"):
            with self.subTest(start=start):
                with self.assertRaises(ValueError):
                    make_transformer(counter=True, count_from=start)

    def test_start_ignored_without_counter(self):
        """The start is not validated without counting."""
        self.check([("5", "6")], count_from="")

    def test_before_a(self):
        """Texts stay unchanged when the sequence goes before "a"."""
        transformer = make_transformer(
            counter=True, count_from="b", increment=-1, stand_alone=False
        )
        self.assertEqual(transformer.transform("1 1 1"), "b a 1")
        self.assertTrue(transformer.out_of_range)


class LettersTest(TransformTestCase):
    """Letters mode, moving each letter on its own."""

    def test_stand_alone(self):
        """Only texts made of a single word change."""
        self.check(
            [
                ("z", "aa"), ("Z", "AA"), ("abc", "bcd"), ("año", "bñp"),
                ("a-b", "a-b"), ("AZ 1", "AZ 1"), (" a ", " b "),
            ],
            process="letters",
        )

    def test_mixed(self):
        """Every word in the text changes."""
        self.check(
            [("AZ 1", "BAA 1"), ("canción", "dbodjóo"), ("a-b", "b-c")],
            process="letters", stand_alone=False,
        )

    def test_decrement(self):
        # Each letter moves on its own, so "a" has nowhere to go.
        """Letters move backwards, but never before "a"."""
        self.check([("aa", "aa"), ("c", "b"), ("cd", "bc")],
                   process="letters", increment=-1)

    def test_before_a_is_untouched(self):
        """A large decrement leaves the letter unchanged."""
        self.check([("a", "a")], process="letters", increment=-100)


class WholeWordTest(TransformTestCase):
    """Letters mode, treating each word as one value."""

    def test_increment(self):
        """Words move forward as one value, keeping the case."""
        self.check(
            [
                ("z", "aa"), ("aa", "ab"), ("az", "ba"), ("abc", "abd"),
                ("ZZ", "AAA"), ("Az", "Ba"), ("Zz", "Aaa"),
                ("año", "año"), (" a ", " b "),
            ],
            process="letters", whole_word=True,
        )

    def test_decrement(self):
        """Words move backwards as one value."""
        self.check(
            [("aa", "z"), ("ba", "az"), ("Aaa", "Zz"), ("a", "a")],
            process="letters", whole_word=True, increment=-1,
        )

    def test_mixed(self):
        """Every word in the text changes."""
        self.check(
            [("az 5, canción zz", "ba 5, canción aaa")],
            process="letters", whole_word=True, stand_alone=False,
        )

    def test_counting_is_not_affected(self):
        """The option does not change how counting works."""
        self.check(
            [("hola", "y")], process="letters", whole_word=True,
            counter=True, count_from="y",
        )


class PatternTest(TransformTestCase):
    """Pattern mode."""

    def test_numbers_after_pattern(self):
        """Only numbers right after the pattern change."""
        self.check(
            [
                ("$100", "$101"), ("$ 100", "$ 100"), ("$1,500", "$1501"),
                ("$-0.5", "$0.5"), ("$10 y $20", "$11 y $21"),
                ("US$5", "US$6"), ("$100.", "$101."),
                ("$100,00", "$101,00"), ("$007", "$008"), ("100", "100"),
            ],
            process="pattern",
        )

    def test_separators_added_on_request(self):
        """Thousands separators are written if requested."""
        self.check([("$1,500", "$1,501")],
                   process="pattern", force_period=True)

    def test_numeric_pattern(self):
        """A pattern made of digits works."""
        self.check([("111", "112")], process="pattern", pattern="1")

    def test_empty_pattern(self):
        """An empty pattern is rejected."""
        with self.assertRaises(ValueError):
            make_transformer(process="pattern", pattern="")


class DocumentTest(unittest.TestCase):
    """Run the whole extension on an SVG document."""

    SVG = (
        '<svg xmlns="http://www.w3.org/2000/svg">'
        "<style>.a{stroke-width:1px}</style><title>Plan 1</title>"
        '<g id="g"><title>Group 1</title><text id="t">'
        '<tspan id="a">10</tspan> and 7</text></g>'
        '<text id="u">20</text></svg>'
    )

    def run_extension(self, *ids):
        """Return the resulting texts and the messages shown to the user."""
        with tempfile.TemporaryDirectory() as folder:
            source = os.path.join(folder, "in.svg")
            with open(source, "w", encoding="utf-8") as stream:
                stream.write(self.SVG)
            arguments = [f"--id={name}" for name in ids]
            arguments += ["--tab=options", "--stand_alone=false", source]
            output = io.BytesIO()
            messages = io.StringIO()
            with redirect_stderr(messages):
                IncrementText().run(arguments, output=output)
        result = output.getvalue() or self.SVG.encode()
        texts = list(etree.fromstring(result).itertext())
        return texts, messages.getvalue()

    def test_no_selection_changes_nothing(self):
        """Without a selection only a message is shown."""
        texts, messages = self.run_extension()
        self.assertEqual(
            texts,
            [".a{stroke-width:1px}", "Plan 1", "Group 1", "10", " and 7",
             "20"],
        )
        self.assertIn(_("Please select at least one text object."), messages)

    def test_tail_of_selection_is_untouched(self):
        """The text that follows the selection does not change."""
        texts, _ = self.run_extension("a")
        self.assertEqual(texts[3:], ["11", " and 7", "20"])

    def test_nested_selection_is_processed_once(self):
        """Selecting an element and its parent changes it once."""
        texts, _ = self.run_extension("a", "t", "g")
        self.assertEqual(
            texts[1:], ["Plan 1", "Group 1", "11", " and 8", "20"]
        )


class TranslationTest(unittest.TestCase):
    """Spanish catalog."""

    def test_every_visible_text_is_translated(self):
        """All the texts of the .inx and the script have a translation."""
        folder = os.path.dirname(os.path.abspath(__file__))
        spanish = gettext.translation(
            "increment", os.path.join(folder, "locale"), languages=["es"]
        )
        texts = []
        tree = etree.parse(os.path.join(folder, "increment.inx"))
        for element in tree.iter(etree.Element):
            if element.get("translatable") == "no":
                continue
            tag = etree.QName(element).localname
            if tag in ("name", "label", "option"):
                texts.append(element.text)
            if tag == "submenu":
                texts.append(element.get("name"))
            texts.append(element.get("gui-text"))
            texts.append(element.get("gui-description"))
        path = os.path.join(folder, "increment.py")
        with open(path, encoding="utf-8") as stream:
            nodes = ast.walk(ast.parse(stream.read()))
        texts += [
            node.args[0].value for node in nodes
            if isinstance(node, ast.Call)
            and getattr(node.func, "id", "") == "_"
        ]
        for text in filter(None, texts):
            with self.subTest(text=text):
                self.assertNotEqual(spanish.gettext(text), text)


if __name__ == "__main__":
    unittest.main()
