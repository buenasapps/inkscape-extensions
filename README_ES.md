<p align="center">
  <a href="README.md">🇬🇧 Read in English</a>
</p>

<h1 align="center">Inkscape Extensions</h1>

<p align="center">
  <b>Una colección de extensiones en Python para Inkscape.</b><br>
  Herramientas, efectos y flujos de trabajo para ampliar lo que puedes crear en Inkscape.
</p>

<p align="center">
  <img src="imagenes/captura_revolve3d.png" alt="Captura de ejemplo de Inkscape Extensions" width="900">
</p>

<p align="center">
  <img alt="Inkscape" src="https://img.shields.io/badge/Inkscape-extensiones-000000?style=flat-square&logo=inkscape&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="Licencia: GPL-2.0-or-later" src="https://img.shields.io/badge/licencia-GPL--2.0--or--later-3a3a3a?style=flat-square">
</p>

---

## Apoya el proyecto

Si estas extensiones te resultan útiles, considera apoyar el desarrollo:

- **PayPal:** [Donar vía PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

    Si deseas ayudar a financiar el desarrollo, considera realizar una donación y luego envíame un correo electrónico para informarme que estás donando para estas extensiones (buenasapps@yahoo.com). (Las donaciones no constituyen pagos por bienes o servicios. Todas las donaciones son definitivas y no reembolsables.)

    <img src="imagenes/barra_progreso_donaciones_extension3D_barra_progreso.png" alt="Barra de progreso de donaciones" width="800">
    Donaciones recibidas este mes (la barra de progreso se actualiza manualmente).

    Quiero crear un conjunto de tres extensiones 3D para Inkscape. La primera, **Revolve 3D**, ya ha sido desarrollada. Ahora sería genial desarrollar una extensión **Extrude 3D** que también admita objetos de texto, y una tercera extensión que simplemente aplique perspectiva 3D. Las tres extensiones serán no destructivas.
    <img src="imagenes/barra_progreso_donaciones_extension3D_extension_reference_extrude_es.png" alt="Idea para la extensión Extrude 3D" width="800">

---

## Novedades

<!-- Añade los nuevos elementos arriba. Mantén las entradas breves: fecha, qué cambió y qué extensión. -->

- **2026-11-30** — Se añadió la extensión: **[Increment](#increment)**.
- **2026-11-16** — Se añadió la extensión: **[Revolve 3D](#revolve-3d)**.

---

## Extensiones

<!-- La extensión más reciente primero. Duplica el bloque "Plantilla de extensión" de la skill del proyecto al añadir una nueva. -->

### Increment

Increment es una extensión de Inkscape que incrementa, disminuye o cuenta números y letras en el texto seleccionado.

<p align="center">
  <img src="imagenes/captura_increment_2.jpg" alt="Captura de la extensión Increment" width="800">
</p>

- **Qué hace:**
  - Incrementa o disminuye con cualquier paso entero: `9` → `10`, `-1.5` → `-0.5`.
  - Cuenta a partir de un número o de letras: `001`, `002`, `003` o `y`, `z`, `aa`.
  - Tres modos: Números, Letras y Patrón (solo números después de un texto como `$`).
  - Opción de valores sueltos: limita Números y Letras a textos formados por un único número o palabra.
  - Formatos numéricos: decimal con `.` o `,`, separadores de miles opcionales y ceros iniciales conservados.
  - Letras: `z` → `aa`; letra por letra (`az` → `baa`) o palabra completa (`az` → `ba`).
  - Reemplazo de cualquier texto por una secuencia al contar (modo Números).
  - Selección segura: solo cambia el texto seleccionado y nada se procesa dos veces.
  - Interfaz y mensajes en inglés y español.
- **Estado:** Publicada
- **Tutorial:** [tutorial_increment.md](tutorial_increment.md) _(tutorial pendiente de añadir)_

**Inicio rápido**
1. Abre la carpeta de la extensión en este repositorio: [`increment`](increment/).
2. Descarga el archivo ZIP que hay dentro: [`increment.zip`](increment/increment.zip).
3. Descomprime los archivos en la carpeta de extensiones de Inkscape: puedes extraer los archivos sueltos o, **recomendado**, dejarlos como una subcarpeta dentro de esa ruta.
4. Reinicia Inkscape.
5. Busca la extensión en el menú y ejecútala sobre tu selección.

**Apoya mi trabajo**

- **PayPal:** [Donar vía PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

> **¿Tienes una idea para una extensión?**  
> Ayúdame a crear más extensiones: [abre un issue](../../issues/new) con tu propuesta y, si este proyecto te resulta útil, considera dejar una donación para apoyarlo.

---

### Revolve 3D

Crea formas con apariencia 3D por revolución a partir de trazados en Inkscape.

<p align="center">
  <img src="imagenes/captura_revolve3d.png" alt="Captura de la extensión Revolve 3D" width="800">
</p>

- **Qué hace:** Genera una apariencia 3D tipo revolución/torneado a partir de la geometría seleccionada.
- **Estado:** Publicada
- **Tutorial:** [tutorial_revolve-3d.md](tutorial_revolve-3d.md) _(tutorial pendiente de añadir)_

**Inicio rápido**
1. Abre la carpeta de la extensión en este repositorio: [`revolve3d`](revolve3d/).
2. Descarga el archivo ZIP que hay dentro: [`revolve3d.zip`](revolve3d/revolve3d.zip).
3. Descomprime los archivos en la carpeta de extensiones de Inkscape: puedes extraer los archivos sueltos o, **recomendado**, dejarlos como una subcarpeta dentro de esa ruta.
4. Reinicia Inkscape.
5. Busca la extensión en el menú y ejecútala sobre tu selección.

**Apoya mi trabajo**

- **PayPal:** [Donar vía PayPal](https://paypal.me/myfinancialfreedom)
- **Liberapay:** <a href="https://liberapay.com/BuenasApps/donate"><img alt="Donate using Liberapay" src="https://liberapay.com/assets/widgets/donate.svg"></a>
- **BTC Lightning:** `lnurl1dp68gurn8ghj7ampd3kx2ar0veekzar0wd5xjtnrdakj7tnhv4kxctttdehhwm30d3h82unvwqhkwmr4d4cxz6tjxvcq4f3h98`
- **BTC:** `bc1q6l6p35ghnrl5lennypu87mt7fuvvpayr9h4h0y`

---

### En desarrollo

Aquí aparecerán vistas previas breves cuando estén disponibles.

---

## Licencia

Salvo que se indique lo contrario en una extensión concreta, el código de este repositorio se publica bajo **GPL-2.0-or-later**.

- Leer la licencia online: [GNU GPL v2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) · [FAQ de la GPL (or-later)](https://www.gnu.org/licenses/gpl-faq.html#VersionTwoOrLater)

---

<p align="center">
  <sub>Hecho con cariño para la comunidad de Inkscape. Las sugerencias e ideas son bienvenidas vía issues.</sub>
</p>
