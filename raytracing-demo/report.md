# Raytracing Demo — UI/UX Review

## Project

Browser-based JavaScript raytracing demo. Users adjust scene parameters, select materials, and render raytraced images.

---

## Issues

- **No render progress feedback.** Clicking render shows nothing until completion. Add a progress bar at the bottom of the canvas area showing percentage and ETA.
- **No real-time parameter preview.** Every change requires manually clicking "Render." Debounce slider input (150ms) and auto-trigger a low-res preview (320x180, 4 samples), then render full-res on idle.
- **Parameters are a flat list.** Lights, camera, and materials are unsorted with no visual grouping. Organize into collapsible accordion sections (Scene, Lights, Materials, Camera).
- **Canvas/panel space is imbalanced.** Control panel compresses the render area. Fix panel at 280px on the left, let canvas fill remaining width.
- **Objects not clickable on canvas.** Users must select spheres from a dropdown menu. Implement ray-picking on click, highlight the selected object, and auto-expand its parameter section into view.
- **No material visual preview.** Materials are listed as text/numbers only. Show CSS gradient circles simulating metallic, rough, and glass surface appearance.
- **No quality presets.** New users don't know what settings produce good renders. Provide presets: Draft (320x180, 4 samples), Standard (640x360, 16), High (1280x720, 64), Ultra (1920x1080, 256).
- **No visual hierarchy.** All text is the same size and weight with no differentiation. Establish a heading/body/caption type scale and use accent color for active/selected states.
- **Poor mobile layout.** Panel and canvas stack without usable touch targets. On mobile, convert panel to a bottom sheet and make canvas full-screen.

## Priority

| Priority | Item |
|----------|------|
| P0 | Auto-render on parameter change (debounced low-res + full-res) |
| P0 | Render progress bar with percentage and ETA |
| P1 | Collapsible parameter panels grouped by category |
| P1 | Canvas click-to-select objects (ray-picking) |
| P1 | Dark theme with consistent color system |
| P2 | Quality presets (Draft/Standard/High/Ultra) |
| P2 | Material preview circles |
| P3 | Responsive mobile layout with bottom sheet |
