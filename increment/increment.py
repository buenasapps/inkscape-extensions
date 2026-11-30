#!/usr/bin/env python3
# coding=utf-8
#
# Copyright (C) 2022 Esteban C., buenasapps@yahoo.com
# https://github.com/buenasapps/inkscape-extensions
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin Street, Fifth Floor,
# Boston, MA  02110-1301, USA.
#
"""
Inkscape extension that increments, decrements or counts the numbers and
letters found in the selected text objects.

Three processes are available:

* numbers: acts on every number, or only on texts made of a single number.
* letters: acts on every word, or only on texts made of a single word.
* pattern: acts on the numbers that come right after a given pattern.

Letters follow the spreadsheet column sequence: ..., y, z, aa, ab, ...
Only the letters A-Z are incremented. By default each letter is incremented
on its own (az -> baa); optionally a whole word is a single value (az -> ba).

Messages are translated with the catalogs in
locale/<language>/LC_MESSAGES/increment.mo, next to this script.
"""

import gettext
import os
import re
import string
from itertools import groupby

import inkex

# The language comes from the environment (Inkscape sets it according to its
# interface language). Without a catalog for it, English is kept.
_ = gettext.translation(
    "increment",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "locale"),
    fallback=True,
).gettext

ALPHABET = string.ascii_lowercase

# Elements whose character data is visible text.
TEXT_TAGS = frozenset(
    inkex.addNS(name, "svg")
    for name in (
        "text", "tspan", "textPath",
        "flowRoot", "flowPara", "flowDiv", "flowSpan",
    )
)
# Elements that hold visible text only when they are inside a text element.
INLINE_TAGS = frozenset([inkex.addNS("a", "svg")])


def letters_to_index(letters):
    """Return the position of a letter sequence: a=1, z=26, aa=27."""
    index = 0
    for letter in letters.lower():
        index = index * len(ALPHABET) + ALPHABET.index(letter) + 1
    return index


def index_to_letters(index):
    """Return the lowercase letter sequence at a position (1 or greater)."""
    letters = ""
    while index > 0:
        index, remainder = divmod(index - 1, len(ALPHABET))
        letters = ALPHABET[remainder] + letters
    return letters


def match_case(letters, reference):
    """Return the letters in uppercase if the reference letter is uppercase."""
    return letters.upper() if reference.isupper() else letters


def match_word_case(letters, reference):
    """
    Return the letters with the case of the reference word, by position.

    Letters beyond the length of the reference take the case of its last one.
    """
    last = len(reference) - 1
    return "".join(
        match_case(letter, reference[min(position, last)])
        for position, letter in enumerate(letters)
    )


def padding_width(digits):
    """Return the width to keep for a number written with leading zeros."""
    return len(digits) if len(digits) > 1 and digits.startswith("0") else 0


def format_integer(value, width=0, separator=""):
    """
    Format a non-negative integer.

    The result is padded with zeros up to ``width``. The thousands
    ``separator`` is added only to numbers without leading zeros.
    """
    digits = str(value).zfill(width)
    if separator and not digits.startswith("0"):
        return f"{value:,}".replace(",", separator)
    return digits


class Counter:
    """Sequence of numbers or letters used when counting."""

    # pylint: disable=too-few-public-methods

    def __init__(self, start, step, separator=""):
        """
        :param start: first value, a whole number or a sequence of letters.
        :param step: amount added after each value.
        :param separator: thousands separator for numbers, empty for none.
        :raises ValueError: if ``start`` is not a number nor letters.
        """
        start = start.strip()
        self.step = step
        self.separator = separator
        if re.fullmatch(r"[+-]?[0-9]+", start):
            self.is_numeric = True
            self.next_index = int(start)
            self.width = padding_width(start.lstrip("+-"))
        elif re.fullmatch(r"[A-Za-z]+", start):
            self.is_numeric = False
            self.next_index = letters_to_index(start)
            self.reference = start[0]
        else:
            raise ValueError(_(
                '"Count starting from" must be a whole number or letters '
                "from A to Z."
            ))

    def next_value(self):
        """
        Return the next value as text and advance the sequence.

        Return None when a letter sequence goes before "a".
        """
        index = self.next_index
        self.next_index += self.step
        if self.is_numeric:
            sign = "-" if index < 0 else ""
            return sign + format_integer(
                abs(index), self.width, self.separator
            )
        if index < 1:
            return None
        return match_case(index_to_letters(index), self.reference)


class TextTransformer:
    """Apply the selected process to pieces of text."""

    # pylint: disable=too-many-instance-attributes,too-few-public-methods

    def __init__(self, options):
        """
        :param options: namespace with the parameters of the extension.
        :raises ValueError: if a parameter is not valid.
        """
        self.process = options.process
        self.step = options.increment
        self.stand_alone = options.stand_alone
        self.whole_word = options.whole_word
        self.decimal = options.decimal
        self.separator = "," if self.decimal == "." else "."
        # Thousands separators are written only if the user asks for them.
        self.output_separator = (
            self.separator if options.force_period else ""
        )
        self.counter = None
        if options.counter:
            self.counter = Counter(
                options.count_from, self.step, self.output_separator
            )
        self.replace_text = options.replace_text and self.counter is not None
        # Set when a letter could not be moved before "a".
        self.out_of_range = False
        if self.process == "pattern" and not options.pattern:
            raise ValueError(_("The pattern cannot be empty."))
        self.number_regex = self._build_number_regex(options.pattern)

    def _build_number_regex(self, pattern):
        """Return the expression that finds the numbers to process."""
        separator = re.escape(self.separator)
        decimal = re.escape(self.decimal)
        if self.process == "pattern":
            # The number must come right after the pattern.
            prefix = f"(?<={re.escape(pattern)})"
            sign = r"(?P<sign>[+-])?"
        else:
            # A sign counts only at the start or after these characters,
            # so that the hyphen in "A-5" or "10-20" is not a minus sign.
            prefix = ""
            sign = r"(?P<sign>(?<![^\s(\[{=:$€£¥])[+-])?"
        # Digits grouped in thousands, or plain digits.
        integer = (
            rf"(?P<integer>[1-9][0-9]{{0,2}}(?:{separator}[0-9]{{3}})+"
            r"(?![0-9])|[0-9]+)"
        )
        fraction = rf"(?:{decimal}(?P<fraction>[0-9]+))?"
        return re.compile(prefix + sign + integer + fraction)

    def transform(self, text):
        """Return the processed version of a piece of text."""
        # Blank and multiline strings are usually XML formatting.
        if not text.strip() or "\n" in text:
            return text
        if self.process == "letters":
            return self._transform_letters(text)
        if self.process == "pattern":
            return self.number_regex.sub(self._replace_number, text)
        return self._transform_numbers(text)

    def _transform_numbers(self, text):
        """Process a piece of text in "numbers" mode."""
        if self.replace_text:
            value = self.counter.next_value()
            if value is None:
                self.out_of_range = True
                return text
            return value
        if self.stand_alone:
            match = self.number_regex.fullmatch(text.strip())
            if not match:
                return text
            return text.replace(match.group(), self._replace_number(match))
        return self.number_regex.sub(self._replace_number, text)

    def _replace_number(self, match):
        """Return the new text for a number found in the text."""
        if self.counter is None:
            return self._increment_number(match)
        value = self.counter.next_value()
        if value is None:
            self.out_of_range = True
            return match.group()
        # The decimal part of the original number is preserved.
        if match["fraction"]:
            value += self.decimal + match["fraction"]
        return value

    def _increment_number(self, match):
        """Add the step to a number, keeping its decimals and zeros."""
        sign = match["sign"] or ""
        integer = match["integer"].replace(self.separator, "")
        fraction = match["fraction"] or ""
        # Work with integers to avoid floating point rounding errors.
        scale = 10 ** len(fraction)
        value = int(integer + fraction)
        if sign == "-":
            value = -value
        value += self.step * scale

        if value < 0:
            new_sign = "-"
        else:
            new_sign = "+" if sign == "+" else ""
        whole, decimals = divmod(abs(value), scale)
        result = new_sign + format_integer(
            whole, padding_width(integer), self.output_separator
        )
        if fraction:
            result += self.decimal + str(decimals).zfill(len(fraction))
        return result

    def _transform_letters(self, text):
        """Process a piece of text in "letters" mode."""
        if self.stand_alone:
            word = text.strip()
            if not word.isalpha():
                return text
            return text.replace(word, self._replace_word(word))
        pieces = []
        for is_word, characters in groupby(text, str.isalpha):
            piece = "".join(characters)
            pieces.append(self._replace_word(piece) if is_word else piece)
        return "".join(pieces)

    def _replace_word(self, word):
        """Return the new text for a word found in the text."""
        if self.counter is None:
            if self.whole_word:
                return self._increment_word(word)
            return "".join(self._increment_letter(char) for char in word)
        value = self.counter.next_value()
        if value is None:
            self.out_of_range = True
            return word
        return value

    def _increment_word(self, word):
        """Move a whole word along the sequence by the step."""
        # A word with other letters, such as accented ones, is not a value.
        if any(char not in string.ascii_letters for char in word):
            return word
        index = letters_to_index(word) + self.step
        if index < 1:
            self.out_of_range = True
            return word
        return match_word_case(index_to_letters(index), word)

    def _increment_letter(self, char):
        """Move a letter from A to Z along the sequence by the step."""
        if char not in string.ascii_letters:
            return char
        index = letters_to_index(char) + self.step
        if index < 1:
            self.out_of_range = True
            return char
        return match_case(index_to_letters(index), char)


class IncrementText(inkex.EffectExtension):
    """Increment or count the numbers and letters of the selected text."""

    def add_arguments(self, pars):
        # Name of the active tab of the dialog, sent by Inkscape.
        """Declare the parameters defined in the .inx file."""
        pars.add_argument("--tab", type=str, default="options")
        pars.add_argument("--increment", type=int, default=1)
        pars.add_argument("--counter", type=inkex.Boolean, default=False)
        pars.add_argument("--count_from", type=str, default="1")
        pars.add_argument("--process", type=str, default="numbers")
        pars.add_argument("--pattern", type=str, default="$")
        pars.add_argument("--decimal", type=str, default=".")
        pars.add_argument("--stand_alone", type=inkex.Boolean, default=True)
        pars.add_argument("--force_period", type=inkex.Boolean, default=False)
        pars.add_argument("--replace_text", type=inkex.Boolean, default=False)
        pars.add_argument("--whole_word", type=inkex.Boolean, default=False)

    def effect(self):
        """Validate the input and process the selected text."""
        selected = list(self.svg.selection.values())
        if not selected:
            inkex.errormsg(_("Please select at least one text object."))
            return
        try:
            transformer = TextTransformer(self.options)
        except ValueError as error:
            inkex.errormsg(str(error))
            return

        # Skip elements already covered by a selected ancestor, otherwise
        # they would be processed twice.
        chosen = set(selected)
        for element in selected:
            if not chosen.intersection(element.iterancestors()):
                parent = element.getparent()
                inside_text = parent is not None and parent.tag in TEXT_TAGS
                self._process_element(element, transformer, inside_text)

        if transformer.out_of_range:
            inkex.errormsg(_(
                'Some letters were left unchanged because nothing comes '
                'before "a".'
            ))

    def _process_element(self, element, transformer, inside_text):
        """
        Transform the visible text of an element and its descendants.

        The tail of the element itself is not touched, because that text
        belongs to its parent.
        """
        is_text = element.tag in TEXT_TAGS or (
            inside_text and element.tag in INLINE_TAGS
        )
        if is_text and element.text:
            element.text = transformer.transform(element.text)
        for child in element:
            self._process_element(child, transformer, is_text)
            if is_text and child.tail:
                child.tail = transformer.transform(child.tail)


if __name__ == "__main__":
    IncrementText().run()
