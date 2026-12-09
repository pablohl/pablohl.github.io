# Reading comfort and shared navigation

Current shared presentation reference, reconciled with the implementation after PR #69. [Toolbox navigation](toolbox-navigation.md) owns collection roles and link destinations. The [historical snapshot](history/reading-comfort-navigation-2026-10-27.md) records the measurements and verification reported for that change; they are not fresh checks or a certification of the whole site.

## Presentation defaults

Preserve the cream background, green accent, Source Serif 4 editorial headings/essay prose, and DM Sans controls, supporting text, and comparisons. Reuse the shared tokens in [editorial.css](../css/editorial.css) rather than creating independent theme copies.

| Role | Current shared treatment at the default browser text size |
| --- | --- |
| Collection outer frame | Up to 1040px, with responsive side margins shared by header and footer |
| Reading measure | `--reading-width: min(68ch, 42rem)` for designated prose blocks; comparisons and diagrams may be wider |
| Guide and decision-tool narrative | `--font-body: 1.125rem` (18px with the browser's 16px default); line height 1.65 |
| Comparison cells and supporting descriptions | `--font-support: 1rem` (16px at that default); comparison cells have additional padding |
| Metadata and compact labels | `--font-meta: .875rem` (14px at that default) |
| Essay prose | Existing 18px serif treatment and 1.65 line height |
| Shared page-top spacing | `--page-top: 3rem`, reducing to `2rem` at 820px and below |

These describe the shared defaults, not a claim that every specialized label uses the same size. Interactive experiment layouts retain their specialized diagram widths. [home.css](../css/home.css), collection sheets, and individual experiment styles may refine the shared frame for their content.

The hiring/story comparison tables use the wider engineering frame. Long cells separate an opening observation from its qualification without dropping content. At viewport widths of **900px and below**, the comparison appears as stacked labeled cards. The framework questions and paired discussion statements also stack at that breakpoint in [engineering-toolbox.css](../css/engineering-toolbox.css). Architectural dependency diagrams have their own responsive rules in [engineering-selection.css](../css/engineering-selection.css); do not infer their breakpoint from the table rule.

## Longer essays

Use this pattern when an essay has several substantial sections, comparisons, or figures that readers may want to revisit. Length alone does not require a sidebar; a short, continuous argument can keep the simpler post layout. Apply the [reader journey](reader-journey.md) alongside this presentation guidance. [Research in Practice](research-in-practice.md) owns the additional editorial requirements for research-led essays.

### Header and reading time

Show the publication date and an estimated reading time together above the title. Add a short subtitle that states the question or consequence the essay explores. Use the same reading estimate in the article header and its Writing entry.

Estimate from reader-visible prose, captions, and explanatory figure text, excluding markup, CSS, navigation, and repeated labels. As a working default, divide the word count by about 220 words per minute and round up to a whole minute. This is an editorial estimate, not a measured completion time. Allow for unusually dense material; describe optional models or exercises separately rather than implying that time spent exploring is predictable. Recalculate after substantial edits. For example, the boundary essay's roughly 1,860 words support its nine-minute estimate.

### Layout and section navigation

Keep prose and the header within the shared reading measure defined above. Let comparisons and figures use the wider article column where that makes them easier to read. Retain the shared palette, fonts, spacing tokens, global navigation, focus treatment, and return to Writing.

On wide screens, use a quiet, sticky “In this essay” section guide beside the article. On narrow screens, replace it with a native, initially collapsed `details` element in the header. Use the same section links and reading order in both versions. Give headings stable, unique IDs; verify direct fragment URLs and leave enough scroll clearance to see the destination heading. Navigation must work without JavaScript. Do not show an active-section indicator unless it actually follows the reader's location.

The current essay pattern uses a 145px guide, a 36px gap, and the shared outer frame; at 1050px and below it switches to the mobile contents treatment. These are essay-layout values, separate from the global menu breakpoint. Keep the guide short enough to fit comfortably; do not list every figure label or subordinate heading. Preserve text reflow and avoid horizontal page scrolling at narrow widths and enlarged text sizes.

### Figures and prose

Introduce each figure with the question it helps answer, and place it near the relevant passage. A diagram is useful for relationships and comparisons; a simple illustration can give a dense section breathing room without adding another explanation to decode. Choose the form for its contribution, not to fill a quota. Captions should explain the point and any necessary assumptions or limits. Use informative image descriptions or accessible SVG titles/descriptions where the image carries meaning.

Keep essential claims in the readable argument. Add interaction only when revealing, comparing, or changing something helps readers understand it. A reveal should have an accurate label, work by keyboard, and be reversible; an optional model should state its assumptions. Follow the [experiment guidance](../experiments/README.md) for interaction-specific requirements.

Write paragraphs around one step in the argument. Prefer concrete actors, actions, and consequences; cut repeated transitions and conclusions. Use bold sparingly for claims readers should retain, not whole passages. Connect examples back to the question before moving to a new section. Preserve quotations, attribution, references, and footnote return links when changing presentation.

### Writing entry and publication completeness

For a new longer essay, check the Writing card as well as the article: title, date, useful summary, topic labels, reading time, working destination, and a thumbnail. Reuse approved artwork where suitable. Inspect the thumbnail at its displayed size; small diagram labels must not be essential to understanding it. Use empty alternative text for a decorative thumbnail when the adjacent title and summary already describe the destination. Match the existing card classes, image dimensions, and loading behavior.

The Writing thumbnail is separate from the social-sharing image. Adding one does not complete the other. Follow [Post social previews](post-social-previews.md) for the manifest, generated image, metadata, and checks.

When publication is authorized, move the post out of drafts, retain its editable source and renderer where applicable, and update the Writing index, both RSS feeds, and sitemap. Check the canonical URL, publication metadata, references, and absence of draft labels or `noindex`. Preserve unpublished status when only a draft or preview has been requested. Follow the repository's branch/PR workflow and verify the deployed article and Writing entry before reporting them live.

### References and verification

[When It's Faster to Do It Myself](../posts/the-changing-economics-of-delegation/index.html) demonstrates the header, section guide, and optional-model distinction. [The Boundary of the Problem](../posts/the-boundary-of-the-problem/index.html) demonstrates the same layout with mixed figures, a reversible reveal, and footnotes. Their local stylesheets implement the pattern; they are examples, not a shared template or a requirement to copy their interactions. Scope new CSS to the essay and reuse shared tokens rather than importing another article's entire stylesheet.

For a new or changed layout, inspect the Writing-to-article path, desktop and narrow-screen openings, the widest figure, contents expansion, section destinations, keyboard access, enlarged text, and the return path. Check that source regeneration preserves the layout and stable IDs. Report the conditions actually checked; a screenshot or successful anchor check does not establish comprehension or a complete accessibility review. Documentation-only changes require link and consistency checks, not a site rebuild or a claim of fresh browser verification.

## Global navigation and keyboard behavior

The same primary header serves the site, with About, Writing, Experiments, Research, Toolbox, and Playground links. Playground opens `/playground/` and is marked current there or as the containing section on its detail pages. With JavaScript, its current link uses `aria-current="page"` for the matching destination and `aria-current="location"` for a containing section on detail pages. Toolbox collection navigation is a separate local level, with roles defined in its [owning reference](toolbox-navigation.md).

Each shared shell has a **Skip to content** link targeting its focusable main element. At 820px and below, the enhanced header offers a collapsible Menu button. Without JavaScript the navigation remains visible. Escape dismisses an open menu and returns focus to its button; it does not move focus when the menu is already closed. Link activation and a switch to desktop close the enhanced menu.

The shared shell is maintained by [apply_editorial_shell.py](../scripts/apply_editorial_shell.py); [editorial-nav.js](../js/editorial-nav.js) owns menu and current-state enhancement. Asset versions must stay consistent between generators, the shell applicator, and published pages. See the [source map and commands](README.md#source-files-and-commands).

## Quiet link feedback

Primary navigation, the homepage reader index and selected writing titles, and Writing index titles use a small green dot and a `.65rem` label nudge on hover or keyboard focus. Link boxes, dates, summaries, and thumbnails stay still. Current-section navigation retains its underline, and keyboard focus retains the shared outline. The homepage reader index keeps its resting underlines so the paths remain recognizable as links.

This CSS-only treatment is owned by [editorial.css](../css/editorial.css). It does not add motion to inline prose links, social icons, or experiment controls. With reduced motion enabled, labels stay still and the dot appears without an animated transition. Touch users can follow the existing links directly; hovering is never required to access content.

## Personal page illustrations

About’s Research heading has a small Pommerman-inspired board referring to the author’s 2018 competition experience, with an adjacent link to the existing reflection. Playground’s heading has a pear doodle on a plate. The pear is an initial site illustration, not artwork attributed to the author’s son; it can later be replaced with a drawing he creates or chooses.

Only these two pages load [page-motifs.css](../css/page-motifs.css) and [page-motifs.js](../js/page-motifs.js). The illustrations respond to hover or keyboard focus; pressing their native toggle buttons keeps or releases the alternate pose. Hover/focus feedback remains while the pointer/focus is present. These are decorative interactions, not playable games. Reduced motion keeps the artwork still and shows a dotted outline for a toggled illustration. Without JavaScript the illustrations remain static and their controls disabled. Existing text, links, and focus styles remain available.

## Evidence limits

Check actual rendered text, background, and state combinations when changing colors or type; do not assume the palette or a token alone guarantees accessibility. Preserve keyboard focus and readable reflow. Follow the relevant [experiment verification guidance](../experiments/README.md#11-review-and-verification) for interactive experiences and [multi-perspective review](multi-perspective-review.md) for explanatory judgments. Old measurements, a passing build, or a fitting viewport do not establish reader comprehension, zoom support, or an assistive-technology journey.
