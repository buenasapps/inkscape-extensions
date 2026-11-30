# Increment

Increment is an Inkscape extension that increments, decrements or counts numbers and letters in selected text.

## Features

- **Increment or decrement** by any whole step: `9` → `10`, `-1.5` → `-0.5`.
- **Count** from a number or letters: `001`, `002`, `003` or `y`, `z`, `aa`.
- **Three modes:** Numbers, Letters, and Pattern (only numbers right after a text such as `$`).
- **Standalone option:** limits Numbers and Letters modes to texts made of a single number or word.
- **Number formats:** `.` or `,` as decimal mark, optional thousands separators, leading zeros preserved.
- **Letters:** `z` → `aa`; letter by letter (`az` → `baa`) or whole word (`az` → `ba`).
- **Replace any text** with a sequence when counting (Numbers mode).
- **Safe selection handling:** only the selected text changes, and nothing is processed twice.
- **English and Spanish** interface and messages.

## User manual

**Install:** copy `increment.inx`, `increment.py` and the `locale` folder into your user extensions folder. Its path is shown in Edit → Preferences → System. Then restart Inkscape.

1. Select one or more texts (or groups that contain them).
2. Open **Extensions → Text → Increment**.
3. Choose the mode under **Process**: Numbers, Letters or Pattern.
4. In **Increment by**, enter the step (negative to decrement).
5. To number in sequence, check **Count instead of incrementing** and fill in **Count starting from**.
6. Adjust the options and click **Apply**.

| Option | What it does |
| --- | --- |
| Pattern | Text that comes before the number (up to 5 characters). |
| Decimal character | Period or comma; the other one is read as the thousands separator. |
| Standalone numbers/words only | On by default. Turn it off to change values inside sentences. |
| Add thousands separators | If off, they are removed from the processed numbers. |
| Replace any text when counting | Numbers mode only. |
| Treat each word as one value | Only when incrementing in Letters mode. |

## Examples

| Original text | Settings (increment 1) | Result |
| --- | --- | --- |
| `007` | Numbers | `008` |
| `abc 5 def` | Numbers, standalone off | `abc 6 def` |
| `1,500` | Numbers, thousands separators off | `1501` |
| `$10 and $20` | Pattern `$` | `$11 and $21` |
| `az` | Letters | `baa` |
| `az` | Letters, word as one value | `ba` |
| `1`, `1`, `1` | Numbers, count from `A` | `A`, `B`, `C` |

## Notes

- Counting follows the selection order; inside a group, the order of the objects in the document.
- Accented letters and ñ are not incremented.
- There are no letters before `a`: in that case the letter stays unchanged and a warning is shown.
- Text fragments with line breaks are skipped.
