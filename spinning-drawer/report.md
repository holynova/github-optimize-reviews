# Spinning Drawer — UI/UX Review

## Project

Canvas-based hypotrochoid/epitrochoid curve drawer. Single HTML file, Tailwind CSS + vanilla JS. Supports 10 stator shapes, incremental rendering with a 15,000-point memory cap, and instant full-curve generation. Uses a dual-canvas architecture (visible + offscreen pathCanvas) with `renderedPathIndex` for incremental draw.

---

## Canvas Issues

- **No curve preview.** Changing parameters requires a full redraw with no live preview. Add debounced preview on slider input using requestAnimationFrame.
- **No undo/redo.** History only saves snapshots, not individual steps. Implement a path-snapshot stack with Ctrl+Z / Ctrl+Y.
- **No grid or reference lines.** Dark canvas at #111318 gives no sense of scale or position. Add optional concentric or polar coordinate grid overlay.
- **Silent point clipping.** Paths exceeding 15,000 points drop early points without user notification. Show a subtle indicator when clipping occurs.

## Control Issues

- **No parameter relationship hints.** R/r ratio determines curve closure but nothing tells the user. Display a "curve will close" hint when R/r is an integer ratio.
- **No live curve update on slider drag.** Sliders update the number display but not the canvas. Wire slider input events to a throttled render.
- **Color scheme preview is poor.** 11 schemes shown as tiny dots with low distinction. Show a larger swatch or mini-preview on hover.
- **Stator shape icons too small.** SVG thumbnails at ~20px make polygons hard to distinguish. Increase size or add text labels.
- **Randomize locks nothing.** No way to randomize only color or only geometry. Add per-parameter lock toggles.

## Mobile Issues

- **No pinch-to-zoom.** Mobile users cannot scale the canvas. Listen for touchstart/touchmove dual-pointer events.
- **Parameter panel covers canvas on small screens.** Refactor as a bottom sheet that slides up/down. Current responsive breakpoints are at 900px, 760px, and 734px with single-column stacking below 734px.
- **Slider precision too low on touch.** Small range sliders (e.g. zoom 40-440) are hard to target on touch screens. Use larger touch-friendly controls or swipe gestures.

## Priority

| Priority | Item |
|----------|------|
| P0 | Live parameter preview on slider drag |
| P0 | Undo/redo stack |
| P0 | Pinch-to-zoom on mobile |
| P0 | Bottom-sheet panel for mobile |
| P1 | Canvas grid/overlay toggle |
| P1 | Parameter relationship hints |
| P1 | Better color scheme preview with live canvas update |

## Technical Debt

- Single-file architecture exceeds 2,000 lines; split into modules for math, rendering, and UI.
- Tailwind via CDN adds load time; consider a build step.
- Global state coupling between math, rendering, and UI logic makes testing difficult.
- localStorage history can overflow with high-res snapshots; add size management or compression.
