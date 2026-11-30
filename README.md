<p align="center">
  <a href="README_ES.md">🇪🇸 Leer en Español</a>
</p>

<h1 align="center">Inkscape Extensions</h1>

<p align="center">
  <b>A collection of Python extensions for Inkscape.</b><br>
  Tools, effects, and workflows to extend what you can create in Inkscape.
</p>

<p align="center">
  <img src="imagenes/captura_revolve3d.png" alt="Inkscape Extensions screenshot placeholder" width="900">
</p>

<p align="center">
  <img alt="Inkscape" src="https://img.shields.io/badge/Inkscape-extensions-000000?style=flat-square&logo=inkscape&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="License: GPL-2.0-or-later" src="https://img.shields.io/badge/license-GPL--2.0--or--later-3a3a3a?style=flat-square">
</p>

---

## Support the project

If these extensions are useful to you, consider supporting development:

- **PayPal:** [Donate via PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

    If you'd like to help fund the development, please consider making a donation and then send me an email letting me know you are donating for this extensions (buenasapps@yahoo.com) (Donations are not payments for goods or services. All donations are final and non-refundable.)
    <img src="imagenes/barra_progreso_donaciones_extension3D_barra_progreso.png" alt="Donations progress bar" width="800">
    Donated this month (progress bar is manually updated).
    
    I want to create a set of three 3D extensions for Inkscape. The first one, Revolve 3D, has already been created. Now, it would be great to develop an Extrude 3D extension that also supports text objects, and a third extension that simply applies a 3D perspective. All three extensions will be non-destructive.
    <img src="imagenes/barra_progreso_donaciones_extension3D_extension_reference_extrude.png" alt="Extrude 3D extension idea" width="800">

---

## What's new

<!-- Add new items at the top. Keep entries short: date, what changed, and which extension. -->

- **2026-11-30** — Added extension: **[Increment](#increment)**.
- **2026-11-16** — Added extension: **[Revolve 3D](#revolve-3d)**.

---

## Extensions

<!-- Newest extension first. Duplicate the "Extension template" block from the project skill when adding a new one. -->

### Increment

Increment is an Inkscape extension that increments, decrements or counts numbers and letters in selected text.

<p align="center">
  <img src="imagenes/captura_increment_2.jpg" alt="Increment extension screenshot" width="800">
</p>

- **What it does:**
  - Increment or decrement by any whole step: `9` → `10`, `-1.5` → `-0.5`.
  - Count from a number or letters: `001`, `002`, `003` or `y`, `z`, `aa`.
  - Three modes: Numbers, Letters, and Pattern (numbers only after a leading text such as `$`).
  - Standalone option: limits Numbers and Letters modes to text made of a single number or word.
  - Number formats: `.` or `,` as decimal mark, optional thousands separators, preserved leading zeros.
  - Letters: `z` → `aa`; letter by letter (`az` → `baa`) or whole word (`az` → `ba`).
  - Replace any text with a sequence when counting (Numbers mode).
  - Safe selection handling: only the selected text changes, and nothing is processed twice.
  - English and Spanish interface and messages.
- **Status:** Published
- **Tutorial:** [tutorial_increment.md](tutorial_increment.md) _(tutorial to be added)_

**Quick start**
1. Open the extension folder in this repository: [`increment`](increment/).
2. Download the ZIP file inside it: [`increment.zip`](increment/increment.zip).
3. Unzip it into your Inkscape extensions folder — you can extract the loose files or, **recommended**, keep them as a subfolder inside that path.
4. Restart Inkscape.
5. Find the extension in the menu and run it on your selection.

**Support my work**

- **PayPal:** [Donate via PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

> **Have an idea for an extension?**  
> Help me create more extensions: [open an issue](../../issues/new) with your proposal and, if this project is useful to you, consider leaving a donation to support it.

---

### Revolve 3D

Create 3D-like revolved shapes from paths in Inkscape.

<p align="center">
  <img src="imagenes/captura_revolve3d.png" alt="Revolve 3D extension screenshot" width="800">
</p>

- **What it does:** Generates a revolved/lathe-style 3D appearance from selected geometry.
- **Status:** Published
- **Tutorial:** [tutorial_revolve-3d.md](tutorial_revolve-3d.md) _(tutorial to be added)_

**Quick start**
1. Open the extension folder in this repository: [`revolve3d`](revolve3d/).
2. Download the ZIP file inside it: [`revolve3d.zip`](revolve3d/revolve3d.zip).
3. Unzip it into your Inkscape extensions folder — you can extract the loose files or, **recommended**, keep them as a subfolder inside that path.
4. Restart Inkscape.
5. Find the extension in the menu and run it on your selection.

**Support my work**

- **PayPal:** [Donate via PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

---

### In development

Smaller previews will appear here when available.

---

## License

Unless otherwise noted in a specific extension, code in this repository is licensed under **GPL-2.0-or-later**.

- Read the license online: [GNU GPL v2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) · [GPL FAQ (or-later)](https://www.gnu.org/licenses/gpl-faq.html#VersionTwoOrLater)

---

<p align="center">
  <sub>Made with care for the Inkscape community. Suggestions and ideas are welcome via issues.</sub>
</p>
