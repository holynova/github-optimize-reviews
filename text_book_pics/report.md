# Textbook Illustrations to Real Photos — UI/UX Review

> Repo: https://github.com/holynova/text_book_pics
> Date: 2026-06-23

## Project

Single-page HTML app showing 99 pairs of Chinese textbook illustrations alongside AI-generated real-photo versions. Pure HTML + inline CSS, zero dependencies. Has a `design_system.md` defining color/typography/spacing specs with an ivory/clay/olive editorial palette and system font stack.

---

## Issues

- **No search or filtering.** 99 images with no categories or search; users can only scroll linearly. Add category tags (fables, poetry, history, science) and a text search box in a top toolbar.
- **No lazy loading.** All 99 high-res images load at once, making initial render very slow. Add `loading="lazy"` plus Intersection Observer for deferred loading.
- **No lightbox.** CSS has `.is-open` styles but no working JS implementation. Complete the lightbox so users can inspect details at full size.
- **Side-by-side only comparison.** No slider or overlay comparison mode. Implement a before/after slider for direct visual diffing of original vs. AI-converted images.
- **Poor mobile layout.** Parallel images are too small on narrow screens to see detail. Stack vertically on small viewports or use a swipeable comparison.
- **No responsive images.** Missing `srcset` / `<picture>` for different screen densities. Add multiple resolutions to cut mobile bandwidth by roughly half.
- **No alt text or ARIA labels.** Images lack meaningful descriptions and keyboard navigation. Add descriptive alt text and focus management.

## Proposed Layout

The recommended information architecture adds a top nav with search, a project overview section with stats, a filter/toolbar, and the image grid below:

```
Header nav + search
  |
Project overview (stats + description)
  |
Filter/category toolbar
  |
Image grid (lazy-loaded)
  |
Lightbox viewer
```

## Performance Notes

- Virtual scrolling can help if the full 99-item grid causes memory pressure on low-end devices.
- WebP/AVIF formats with JPEG fallback would reduce image payload significantly.
- Skeleton placeholders during image load would improve perceived performance.

## Priority

| Priority | Item |
|----------|------|
| P0 | Image lazy loading (`loading="lazy"` + Intersection Observer) |
| P0 | Search and category filtering |
| P0 | Mobile responsive layout |
| P1 | Before/after slider comparison mode |
| P1 | Lightbox for full-size viewing |
| P1 | Category tag system |
| P2 | Upload/conversion workflow |
| P2 | Responsive image `srcset` for multiple resolutions |
