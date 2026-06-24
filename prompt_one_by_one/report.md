# Prompt One-by-One (Gemini Batch Image Plugin) — UI/UX Review

## Project

Chrome Extension (Manifest V3) that injects a sidebar into Gemini/ChatGPT/Grok pages for batch prompt queuing, image generation monitoring, and result download. Vanilla JS + CSS, no framework. Sidebar is 260-600px wide, draggable.

---

## Issues

- **Prompt queue is a raw textarea.** No visual distinction between pending/running/done items, no drag-to-reorder. Replace with a card list where each prompt shows status icon, elapsed time, and truncated text.
- **No queue preview before launch.** Users cannot verify the final concatenated prompt (prefix + body + suffix) before starting. Add a preview step that shows the assembled output.
- **No generated image preview in text-to-image mode.** The image-conversion tab has thumbnails but the main text-to-image mode shows nothing. Show a thumbnail grid of recent generations below the queue.
- **Log panel is an undifferentiated text stream.** Mixed log types are hard to scan. Color-code by type (info/success/error) and add a filter toggle.
- **Style selector is cramped.** 63 presets crammed into a multi-select dropdown with limited space. Use a searchable card grid or modal picker.
- **Dashboard layout is tight on narrow screens.** Four numeric indicators packed without breathing room. Restack vertically below 400px viewport width.
- **Global state scattered across `window._gemini*` variables.** Centralize into a single state object with a pub/sub pattern for UI updates.
- **SIDEBAR_HTML is one massive template string.** Split into component functions (`renderQueueList`, `renderDashboard`, `renderLogPanel`) with isolated event binding.
- **MutationObserver scans all img elements on every mutation.** On long pages this causes jank. Scope with IntersectionObserver or limit to the visible area.
- **Log DOM grows unbounded.** Cap at 500 entries and prune oldest on overflow.

## Priority

| Priority | Item |
|----------|------|
| P0 | Card-based queue with per-item status visualization |
| P0 | Queue preview step before launch |
| P1 | Drag-to-reorder prompts |
| P1 | Generated image thumbnail grid |
| P1 | Log panel filtering and color coding |
| P2 | Style selector as searchable card grid or modal |
| P2 | Responsive sidebar / bottom sheet on mobile |
| P3 | Component refactor of sidebar.js |
| P3 | Keyboard shortcuts (Ctrl+Enter start, Escape pause, Ctrl+Z undo delete) |

## Technical Notes

- CSS should use custom properties for colors/spacing/radius and `@layer` to avoid conflicts with host page styles.
- localStorage persistence logic is scattered across event listeners; consolidate into a single storage manager.
