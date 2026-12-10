# Web, apps and UI

_Last reviewed: 2026-12. Facts about specific programs change; verify them for the user's version._

## Key concepts
- **Components and design systems**: reusable components with variants and tokens (color, type, spacing) keep design consistent and handoff clear.
- **Auto layout and constraints**: designs that adapt to content and screen size, the way real layouts behave.
- **Responsive design**: layouts for multiple breakpoints; design with real content.
- **Units and density**: screens have different pixel densities; design tools use points or CSS pixels; export raster assets at 1x, 2x (and 3x for some mobile) when needed.
- **Asset formats**: SVG for icons and logos, modern compressed formats for photos, Lottie or similar for lightweight vector animations.
- **Accessibility**: color contrast (WCAG), text sizes, focus states, touch target sizes, screen-reader-friendly structure.
- **Handoff**: developers need specs (spacing, sizes, states), assets, and behavior (interactions, transitions, edge cases).

## Standard workflow
1. Flows and wireframes.
2. Visual design with components and styles.
3. Prototype interactions.
4. Usability testing.
5. Handoff: clean file structure, named layers and components, documented states and edge cases, exported assets.
6. Design QA on the built product.

## Common problems and fixes
- **Design breaks with real content**: lorem ipsum hid the problem; test with long, short and translated text.
- **Blurry icons or images on high-density screens**: exported at 1x only; use SVG or export at 2x/3x.
- **Colors look different in the browser**: color profiles in exported images or design tool settings; export in sRGB.
- **Developers can't find specs or assets**: unnamed layers, detached components; organize and name, mark assets for export.
- **Fails contrast checks**: test with a contrast checker; adjust colors at the token level so the fix applies everywhere.
- **Heavy, slow pages**: oversized images or animations; compress, resize, lazy-load (with developers).

## Delivery
- Organized design files, exported assets with clear names, documentation of components and states. See [../delivery-specs.md](../delivery-specs.md).

## Program gotchas (verify for the user's version)
- **Figma buttons breaking with long text (for example German)**: put the button in auto layout, set the text to **Hug contents** with a **Max width** so it grows and then wraps (or truncates, if that's the design decision), and give the button a min/max width. Test with your longest real strings.

## Always verify
- Design tool features and plugin names (they change frequently).
- Current platform guidelines (Apple Human Interface Guidelines, Material Design) and WCAG version for accessibility requirements.
