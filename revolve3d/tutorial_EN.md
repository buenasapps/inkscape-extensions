# 3D Revolve — Quick tutorial

3D Revolve spins a flat shape (the **profile**) around a vertical axis, like a potter's wheel, and draws the resulting 3D object as ordinary vector shapes with shading. A half-circle becomes a sphere, a slanted line becomes a cone, a vase outline becomes a vase.

Find it in **Extensions → 3D effects → 3D Revolve**. The dialog has five tabs: Geometry, View, Shading, Quality and Author.

## Your first object

1. Draw a path that is **one side** of the object you want, as seen from the front. For a vase, draw only its right-hand outline, from top to bottom. A closed shape (like a half-disc) gives a solid object; an open line gives a hollow surface.
2. Keep it on one side of the axis: the axis is the vertical edge of the profile (left or right, see below). Profiles that cross the axis are not supported.
3. Select the path and open **Extensions → 3D effects → 3D Revolve**.
4. Leave **Action** on **Apply/update** and press **Apply**.

You get a group with the 3D object. Your original path is inside it, hidden.

Tip: turn on **Live preview** to see changes as you edit the values (it is off by default).

## Changing the result

Select the group (or anything inside it), open the dialog again, change values and press **Apply** with **Apply/update**. The old drawing is replaced by the new one. Do not ungroup the result if you want to keep editing it: ungrouping cuts the link with the original profile.

The dialog starts with default values; it cannot show the values already used by the object. Use **Show values** (below) to read them.

## Actions

| Action | What it does |
|---|---|
| **Apply/update** | Creates the effect, or updates it with the values in the dialog. |
| **Remove effect** | Gives you back your original path and remembers the settings on it. |
| **Restore effect** | Re-applies the remembered settings to that path later, ignoring the dialog values. |
| **Show values** | Prints the saved settings of the selected objects. Changes nothing. |
| **Transfer from first / last selected** | Copies the settings of the first (or last) selected object onto the other selected objects. Silent: it does nothing if only one object is selected or the source has no effect. |

To give several shapes the same look: build one, select the others plus that one, and use Transfer.

## Geometry tab

- **Axis at profile edge** — Which edge of your path the axis sits on: left or right.
- **Axis offset (px)** — Moves the axis away from the profile. Above 0 the object becomes hollow in the middle, like a ring or a tube. Default 0.
- **Revolve angle (°)** — How far the shape turns. 360 is the full object; less gives a wedge, like a slice of cake. Default 360.
- **Start angle (°)** — Where the turn starts. Mostly noticeable on wedges. Default 0.
- **Caps on open ends** — Closes the open ends of the profile with flat lids. Default on.
- **Surface** — *Solid* hides the back side, so the object looks solid and the file is lighter. *Both sides* also draws the inside, useful for open surfaces such as a bowl you want to see into.

## View tab

- **Rotation X** — Tilts the object toward or away from you, to see more of its top or bottom. Default 20°.
- **Rotation Y** — Turns it around its vertical axis. Barely visible on a full revolution, but useful on wedges. Default 0°.
- **Rotation Z** — Tilts it sideways, like a wheel. Default 0°.
- **Perspective (%)** — 0 is a flat technical view. Higher values bring the camera closer, so near parts look bigger. Default 0.

## Shading tab

- **Shading** — *Smooth* uses gradients for a rounded look. *No shading* paints each face one flat color.
- **Light: azimuth** — Which side the light comes from: negative is left, positive is right. Default -40°.
- **Light: elevation** — How high the light is: 90° from straight above, 0° from the side. Default 40°.
- **Ambient light** — General light that also reaches shaded areas. Higher means softer shadows. Default 35 %.
- **Specular highlight** — Strength of the shiny spot. Default 25 %.
- **Color / Force** — The color of the object. It is used when your path has no fill, or always if **Force** is checked. Otherwise the path's own fill color is used.

## Quality tab

The defaults work well. Change these only if you see problems, or want a lighter file.

- **Max bands per curve** — Upper limit of slices used on each curve of the profile. Default 24.
- **Angle between bands (°)** — Fewer degrees give smoother shading but more objects. Default 5°.
- **Segments per turn** — More segments give rounder outlines. Default 28.
- **Gradient stops** — *Few*, *Normal* or *Many*. More is more faithful but makes a heavier file. Default Normal.
- **Hide seams (stroke)** and the box next to it — Adds a very thin stroke to hide hairlines between slices. The box sets its width in px; 0 turns the stroke off. Default on, 0.2 px.

## Tips

- Complex curves or high quality values create many objects. If Inkscape feels slow, lower the quality settings.
- If the object looks wrong from some angles (parts overlapping oddly), try another rotation or switch **Surface**. The drawing order is an approximation, so crossing surfaces can occasionally look off.
- The color of the original path is used for shading, so change the fill of the profile or use **Color + Force**.
- The interface follows Inkscape's language (English or Spanish).
