# Photo Gallery Plan — Porch Talk

Three candidate implementations for a photo gallery on `index.html`. All stay within the site's constraints: single file, no build system, no dependencies, vanilla CSS/JS, mobile breakpoint at 768px, brand colors from `src/Reference.css`.

## Shared prerequisites (all options)

- **Image optimization is required.** The 27 source photos in this folder are ~1.2–3.7 MB each (~65 MB total). They can't be served as-is.
  - Generate web versions: thumbnails (~600px wide) and full-size (~1800px wide), JPEG quality ~80, target <300 KB each for full and <80 KB for thumbs.
  - Suggested layout: `src/assets/media-grid/thumbs/` and `src/assets/media-grid/full/`. Originals stay untracked or move out of the repo.
  - Do this with `sips` (built into macOS) or ImageMagick; no project dependency needed.
- Use `loading="lazy"` and explicit `width`/`height` (or `aspect-ratio`) on every `<img>` to avoid layout shift.
- Add a short `alt` text per photo.
- Add a "Photos" / "Gallery" link to the header nav and a new `<section id="gallery">`. Placement TBD (suggest between Shows and Press, or right after About).
- Photos are a mix of orientations, which affects how each option handles cropping.

---

## Option A — Classic Grid + Lightbox

**Look:** A tidy responsive grid of square (or 4:3) cropped thumbnails. Hovering a tile slightly zooms it and shows a soft brand-colored overlay. Clicking opens a full-screen lightbox with prev/next arrows, close button, and a counter ("4 / 27").

**How it works**
- CSS Grid: `repeat(auto-fill, minmax(220px, 1fr))`; 2 columns under 768px, 3–4 on desktop.
- `object-fit: cover` for uniform tiles.
- Lightbox: a fixed overlay `<div>`, ~40 lines of JS. Keyboard support (Esc, left/right arrows), swipe on mobile, click-outside to close.
- Optional "Show more" button that reveals the grid in batches of ~12 to keep the page short.

**Pros:** Most familiar, easy to scan, great on mobile, simplest to build and maintain.
**Cons:** Uniform cropping cuts off parts of portrait/wide shots. Least distinctive.
**Effort:** Low–medium.

---

## Option B — Horizontal Scrolling Strip (Film Strip)

**Look:** A single row of photos at a fixed height that scrolls left-to-right. Photos keep their natural aspect ratios, so no cropping. Feels like a contact sheet or camera roll. Edge fade and arrow buttons hint that there's more; on touch devices it's a natural swipe.

**How it works**
- Flex row with `overflow-x: auto`, `scroll-snap-type: x proximity`, hidden/styled scrollbar.
- Image height ~320px desktop, ~220px mobile; width auto.
- Left/right arrow buttons call `scrollBy()`; arrows hide on touch.
- Optional slow auto-scroll marquee (paused on hover/touch, disabled for `prefers-reduced-motion`).
- Optional click-to-enlarge using the same lightbox as Option A.

**Pros:** Preserves every photo's composition, compact vertical footprint, feels dynamic, great swipe UX.
**Cons:** Harder to see all photos at once; discoverability of scroll on desktop depends on the arrows/fade; 27 photos in one row is a long scroll (could split into 2 rows).
**Effort:** Low–medium.

---

## Option C — Masonry / Collage Wall with Scrapbook Feel

**Look:** A staggered, Pinterest-style wall where photos keep their aspect ratios and pack tightly in columns. To match the band's DIY/porch aesthetic (sticker, cursive, bird assets), tiles get a polaroid-style off-white border (`#FCF7EB`), a tiny random rotation (±1–2°), and a drop shadow. Hover straightens the photo and lifts it. Click opens the lightbox.

**How it works**
- CSS multi-column (`column-count: 4` → 3 → 2 under 768px) with `break-inside: avoid`; no JS layout needed.
- Rotation via `nth-child` rules, so it stays deterministic with no JS.
- Could add a few brand stickers (`pt_sticker.png`, `pt_bird.png`) sprinkled between tiles.
- Reuses the lightbox from Option A.

**Pros:** Most on-brand and visually distinctive, no cropping, scales to any number of photos.
**Cons:** Multi-column ordering runs top-to-bottom per column (reading order differs from grid); rotation/borders need tuning to avoid looking busy; the most design effort.
**Effort:** Medium.

---

## Comparison

| | A: Grid + Lightbox | B: Horizontal Strip | C: Masonry Collage |
|---|---|---|---|
| Shows all photos at once | Yes | No | Yes |
| Preserves aspect ratios | No (cropped) | Yes | Yes |
| Vertical space used | Medium–large | Small | Large |
| Mobile experience | Excellent | Excellent (swipe) | Good |
| Brand personality | Low | Medium | High |
| Build effort | Low | Low–medium | Medium |

## Possible hybrids

- **B + A:** a strip on the page that opens a full lightbox with all photos.
- **C with "Show more":** collage showing ~12 photos with a button to reveal the rest, keeping the page short.

## Open questions

1. Should every photo be shown, or a curated subset (say 12–15)?
2. Where on the page should the section go, and should it get a nav link?
3. Do you want captions (e.g., venue/date) on photos, or just images?
4. Is a lightbox (click to enlarge) wanted in whichever option is chosen?
5. Are you OK with me generating optimized copies of the photos, and should the originals stay out of git?
