# Increment

Increment es una extensión de Inkscape que incrementa, disminuye o cuenta números y letras en el texto seleccionado.

## Funciones

- **Incrementa o disminuye** con cualquier paso entero: `9` → `10`, `-1.5` → `-0.5`.
- **Cuenta** a partir de un número o de letras: `001`, `002`, `003` o `y`, `z`, `aa`.
- **Tres modos:** Números, Letras y Patrón (solo números después de un texto como `$`).
- **Opción de valores sueltos:** limita Números y Letras a textos formados por un único número o palabra.
- **Formatos numéricos:** decimal con `.` o `,`, separadores de miles opcionales y ceros iniciales conservados.
- **Letras:** `z` → `aa`; letra por letra (`az` → `baa`) o palabra completa (`az` → `ba`).
- **Reemplazo de cualquier texto** por una secuencia al contar (modo Números).
- **Selección segura:** solo cambia el texto seleccionado y nada se procesa dos veces.
- **Interfaz y mensajes** en inglés y español.

## Manual de uso

**Instalar:** copia `increment.inx`, `increment.py` y la carpeta `locale` en la carpeta de extensiones del usuario. Su ruta figura en Editar → Preferencias → Sistema. Luego reinicia Inkscape.

1. Selecciona uno o más textos (o grupos que los contengan).
2. Abre **Extensiones → Texto → Incrementar**.
3. Elige el modo en **Procesar**: Números, Letras o Patrón.
4. En **Incrementar en**, indica el paso (negativo para disminuir).
5. Para numerar en secuencia, activa **Contar en lugar de incrementar** y completa **Contar a partir de**.
6. Ajusta las opciones y haz clic en **Aplicar**.

| Opción | Qué hace |
| --- | --- |
| Patrón | Texto que precede al número (hasta 5 caracteres). |
| Separador decimal | Punto o coma; el otro se toma como separador de miles. |
| Solo números/palabras sueltos | Activada por defecto. Desactívala para cambiar valores dentro de frases. |
| Agregar separadores de miles | Si está desactivada, se quitan de los números procesados. |
| Reemplazar cualquier texto al contar | Solo en modo Números. |
| Tratar cada palabra como un solo valor | Solo al incrementar en modo Letras. |

## Ejemplos

| Texto original | Configuración (incremento 1) | Resultado |
| --- | --- | --- |
| `007` | Números | `008` |
| `abc 5 def` | Números, sin valores sueltos | `abc 6 def` |
| `1,500` | Números, sin separadores de miles | `1501` |
| `$10 y $20` | Patrón `$` | `$11 y $21` |
| `az` | Letras | `baa` |
| `az` | Letras, palabra como un solo valor | `ba` |
| `1`, `1`, `1` | Números, contar desde `A` | `A`, `B`, `C` |

## Notas

- El conteo sigue el orden de selección; dentro de un grupo, el orden de los objetos en el documento.
- Las letras con tilde y la ñ no se incrementan.
- No hay letras antes de la `a`: en ese caso la letra no cambia y aparece un aviso.
- Los fragmentos de texto con saltos de línea se omiten.
