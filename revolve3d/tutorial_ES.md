# 3D Revolve — Tutorial rápido

3D Revolve gira una forma plana (el **perfil**) alrededor de un eje vertical, como un torno de alfarero, y dibuja el objeto 3D resultante con formas vectoriales normales y sombreado. Un semicírculo se vuelve una esfera, una línea inclinada un cono, el contorno de un jarrón un jarrón.

Lo encuentras en **Extensiones → 3D effects → 3D Revolve**. El diálogo tiene cinco pestañas: Geometría, Vista, Sombreado, Calidad y Autor.

## Tu primer objeto

1. Dibuja un trazado que sea **un lado** del objeto que quieres, visto de frente. Para un jarrón, dibuja solo su contorno derecho, de arriba abajo. Una forma cerrada (como un semidisco) da un objeto sólido; una línea abierta da una superficie hueca.
2. Mantenla a un lado del eje: el eje es el borde vertical del perfil (izquierdo o derecho, ver más abajo). Los perfiles que cruzan el eje no están soportados.
3. Selecciona el trazado y abre **Extensiones → 3D effects → 3D Revolve**.
4. Deja **Acción** en **Aplicar/actualizar** y pulsa **Aplicar**.

Obtienes un grupo con el objeto 3D. Tu trazado original queda dentro, oculto.

Consejo: activa **Vista previa en vivo** para ver los cambios mientras editas los valores (viene desactivada).

## Cambiar el resultado

Selecciona el grupo (o cualquier cosa dentro), abre el diálogo otra vez, cambia valores y pulsa **Aplicar** con **Aplicar/actualizar**. El dibujo anterior se reemplaza por el nuevo. No desagrupes el resultado si quieres seguir editándolo: al desagrupar se corta el vínculo con el perfil original.

El diálogo arranca con los valores por defecto; no puede mostrar los valores que ya usa el objeto. Usa **Mostrar valores** (abajo) para leerlos.

## Acciones

| Acción | Qué hace |
|---|---|
| **Aplicar/actualizar** | Crea el efecto, o lo actualiza con los valores del diálogo. |
| **Quitar efecto** | Te devuelve tu trazado original y recuerda los ajustes en él. |
| **Restaurar efecto** | Vuelve a aplicar más tarde los ajustes recordados a ese trazado, ignorando los valores del diálogo. |
| **Mostrar valores** | Muestra los ajustes guardados de los objetos seleccionados. No cambia nada. |
| **Transferir desde el primero / último seleccionado** | Copia los ajustes del primer (o último) objeto seleccionado a los demás seleccionados. Es silenciosa: no hace nada si hay un solo objeto seleccionado o si el origen no tiene efecto. |

Para dar el mismo aspecto a varias formas: crea una, selecciona las otras junto con esa y usa Transferir.

## Pestaña Geometría

- **Eje de giro en el borde** — En qué borde de tu trazado está el eje: izquierdo o derecho.
- **Separación del eje (px)** — Aleja el eje del perfil. Por encima de 0 el objeto queda hueco por dentro, como un anillo o un tubo. Por defecto 0.
- **Ángulo de revolución (°)** — Cuánto gira la forma. 360 es el objeto completo; menos da una cuña, como una porción de torta. Por defecto 360.
- **Ángulo inicial (°)** — Dónde empieza el giro. Se nota sobre todo en cuñas. Por defecto 0.
- **Tapas en los extremos abiertos** — Cierra los extremos abiertos del perfil con tapas planas. Por defecto activado.
- **Superficie** — *Sólido* oculta la parte trasera, así el objeto se ve macizo y el archivo pesa menos. *Ambos lados* dibuja también el interior, útil en superficies abiertas como un cuenco que quieres ver por dentro.

## Pestaña Vista

- **Rotación X** — Inclina el objeto hacia ti o alejándolo, para ver más su parte superior o inferior. Por defecto 20°.
- **Rotación Y** — Lo gira sobre su eje vertical. Casi no se nota en una revolución completa, pero sirve en cuñas. Por defecto 0°.
- **Rotación Z** — Lo inclina hacia los lados, como una rueda. Por defecto 0°.
- **Perspectiva (%)** — 0 es una vista técnica plana. Valores más altos acercan la cámara, y las partes cercanas se ven más grandes. Por defecto 0.

## Pestaña Sombreado

- **Sombreado** — *Suave* usa degradados para un aspecto redondeado. *Sin sombreado* pinta cada cara de un solo color plano.
- **Luz: azimut** — De qué lado viene la luz: negativo es izquierda, positivo es derecha. Por defecto -40°.
- **Luz: elevación** — Qué tan alta está la luz: 90° desde arriba, 0° de costado. Por defecto 40°.
- **Luz ambiente** — Luz general que también llega a las zonas en sombra. Más alta, sombras más suaves. Por defecto 35 %.
- **Brillo especular** — Intensidad del punto brillante. Por defecto 25 %.
- **Color / Forzar** — El color del objeto. Se usa cuando tu trazado no tiene relleno, o siempre si marcas **Forzar**. Si no, se usa el color de relleno del propio trazado.

## Pestaña Calidad

Los valores por defecto funcionan bien. Cámbialos solo si ves problemas o quieres un archivo más liviano.

- **Máx. bandas por curva** — Límite de rebanadas usadas en cada curva del perfil. Por defecto 24.
- **Ángulo entre bandas (°)** — Menos grados dan un sombreado más suave pero más objetos. Por defecto 5°.
- **Segmentos por vuelta** — Más segmentos dan contornos más redondos. Por defecto 28.
- **Paradas de degradado** — *Pocas*, *Normal* o *Muchas*. Más es más fiel pero el archivo pesa más. Por defecto Normal.
- **Disimular costuras (trazo)** y la casilla de al lado — Añade un trazo muy fino para ocultar líneas finas entre rebanadas. La casilla indica su grosor en px; 0 desactiva el trazo. Por defecto activado, 0,2 px.

## Consejos

- Las curvas complejas o los valores de calidad altos crean muchos objetos. Si Inkscape se pone lento, baja los ajustes de calidad.
- Si el objeto se ve mal desde algunos ángulos (partes que se superponen raro), prueba otra rotación o cambia **Superficie**. El orden de dibujo es una aproximación, así que superficies que se cruzan pueden verse mal a veces.
- Se usa el color del trazado original para el sombreado, así que cambia el relleno del perfil o usa **Color + Forzar**.
- La interfaz sigue el idioma de Inkscape (inglés o español).
