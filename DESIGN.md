# Portfolio design plan

Working notes for rebuilding aryan47230.github.io. Every page follows this file.
Target reader: a hiring engineer for FPGA / digital design roles (e.g. Rivian HIL FPGA intern).

## References and what we take from each

| | mirzamalikbaig.github.io | sarthakgupta.github.io |
|---|---|---|
| Take | Two-column sections: sticky numbered label on the left, content on the right | Full-bleed colored hero band with the photo on the right |
| Take | Stats strip with numbers that count up | "I'm" + big name + typed role line |
| Take | Interactive timing diagram with a value column and cursor | Header that is transparent over the band, turns solid + shadow on scroll |
| Take | Skills matrix: skill × project, filled squares | Zig-zag center-line timeline, items slide in from left / right |
| Take | Project write-ups: tag line, title, bullets, side panel with bars | Project filter tabs (All / category) with animated re-flow |
| Take | Reading-progress hairline under the header, nav highlights current section | Section header: short rule + small caps eyebrow, then big title |
| Take | Portrait with corner brackets, clip-path "unwrap" on load | Every block animates in (fadeInUp, zoomIn, slideInLeft/Right) |
| Take | Archivo (wide display) + IBM Plex Sans/Mono, warm paper + dark mode | Back-to-top button, lightbox on figures |
| Skip | — | Preloader spinner, jQuery/Bootstrap, invented skill percentages |

## Visual system

- **Fonts**: Archivo (display, `font-stretch` 112–125%), IBM Plex Sans (body), IBM Plex Mono (labels, data).
- **Accent**: Illini orange `#e84a27` (band), text accent `#c2381a` light / `#ff7a52` dark. Teal `#0f766e` / `#5eead4` for signals.
- **Paper**: light `#f4f2ec` / sheet `#fbfaf6`; dark `#0d0f11` / sheet `#14171a`. Grid-paper texture behind the top of pages.
- **Band**: orange gradient + blueprint grid + faint circuit traces, angled bottom edge. White type.
- Radius 6–14px. Hairline rules. Shadows only on hover / raised panels.

## Motion (all off under `prefers-reduced-motion`)

1. Cross-page **view transitions**: header persists, page title morphs, project card image morphs into the case-study hero image (`view-transition-name: p-<slug>`).
2. Hero: staggered rise of each line; portrait clip-path unwrap + slow zoom-out; floating tool chips.
3. Typed role line with caret.
4. Scroll reveals via IntersectionObserver: `fade-up` (default), `slide-left`, `slide-right`, `zoom`; siblings staggered 70ms.
5. Stats count up once.
6. Timing diagram traces draw on, cursor follows pointer, value column updates.
7. Skills matrix squares pop in row by row.
8. Project filter: cards fade/scale out and back in.
9. Header: transparent → solid on scroll; progress bar; back-to-top button fades in.
10. Figures open in a lightbox with a zoom transition.
11. Theme toggle uses a view transition (circular reveal from the button).

## Page inventory

| Page | Template | Notes |
|---|---|---|
| index.html | home | hero band, stats, about, timing, projects (filter), skills matrix, experience timeline, education, contact |
| projects.html | listing | all projects, filter tabs |
| hardware.html, ml.html, embedded.html, swe.html | listing | same grid, filter preset to category |
| about.html | about | band with photo, bio, focus, facts, coursework |
| experience.html | experience | band, zig-zag timeline, education |
| strike-7, fpga-video, slc3, adders, logic-processor | case | FPGA case studies |
| ml-labs, exoplanets | case | ML |
| nutriillini, inventory, evconcept, game-of-life | case | software / embedded / robotics |

**Case template**: band hero (breadcrumb, eyebrow, title, intro, tech chips, meta row: course / term / role / tools, cover image) →
two columns: sticky table of contents built from `h2`s (highlights current) + content → prev / next project cards.

## Build

- `tools/build.py` renders every page from `tools/pages/*.html` body fragments + metadata in `tools/site.py`.
- Shared layout (head, header, footer) lives in the build script only.
- CSS/JS links carry `?v=<hash>` so GitHub Pages' 10-minute cache can never pair new HTML with an old stylesheet (the bug that broke the first redesign).
- Run: `python tools/build.py` from the repo root, then commit the generated `*.html`.

## Content rules

- Only facts that are already in the repo or confirmed by Aryan. No invented percentages, dates, or tools.
- FPGA first everywhere: order, featured slot, skills matrix columns.
- Open items for Aryan: LinkedIn details (needs sign-in), résumé PDF, public email, C++ / lab-instrument experience, dates for EVConcept and NutriIllini.

## Checklist per page

- [ ] Renders at 375px, 768px, 1280px with no horizontal scroll
- [ ] Light and dark both readable
- [ ] Every image has width/height and alt
- [ ] Animations play; page is fully readable with JS off and with reduced motion
- [ ] No console errors
