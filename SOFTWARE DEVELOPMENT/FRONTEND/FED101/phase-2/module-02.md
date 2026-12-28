# Module 02 — CSS

FED101 teaching edition 2.0.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

## C01 — CSS foundations

**Learning outcome:** Use selectors, cascade, specificity, inheritance and the box model to style HTML predictably.

### Foundation notes

A CSS rule selects elements and assigns property-value pairs. A type selector matches a tag; a class selector targets reusable groups; an ID selector matches a specific id. When rules compete, the cascade evaluates origin, importance, layers, specificity and order. For ordinary rules at the same origin/layer, more specific selectors win; equal specificity is resolved by later order. Prefer reusable low-specificity styles rather than escalating with !important.

The box model describes content, padding, border and margin. With content-box, specified width excludes padding and border. With border-box, specified width includes them. The actual space used can also include margins. Some properties, such as color, inherit naturally; others, such as margin, usually do not.

In a profile card, change the padding, border and width and inspect the browser's computed styles. If unexpected styles appear, identify the rule affecting the property before overriding it. In the example, the highlighted card uses a second class. Try altering the order of the two class rules and note the result.

### Predict the cascade

A CSS selector matches elements; declaration blocks assign properties. For ordinary author rules in the same origin, importance and layer, compare specificity: ID selectors outrank class selectors, which outrank type selectors. If specificity ties, the later declaration wins. Inheritance applies some properties from a parent when no competing declaration sets them.

Do not solve each conflict by adding !important. Determine which declaration wins in computed styles. Keep component rules low in specificity, use reusable classes and order rules intentionally.

### Measure the box model

A box has content, padding, border and margin. For content-box width W, horizontal occupied area before margins is W + left/right padding + left/right border. For border-box, padding and border are included in specified W, provided they can fit. Margins sit outside either model.

For width 200px, padding 16px and border 2px on each side, content-box draws 236px before margins. Border-box draws 200px and leaves 164px for content. Actual layouts may be influenced by min/max width and box constraints; inspect computed dimensions to confirm.

### Key terms

- **Cascade** — Rules for resolving competing CSS declarations.
- **Specificity** — Selector weight in the relevant cascade context.
- **Box sizing** — Determines whether specified size includes padding and border.

### Worked example and reasoning

```css
.card { width: 200px; padding: 16px; border: 2px solid; }
.card { color: black; }
.card.highlight { color: teal; }
/* .card.highlight has greater specificity than .card. */
```

**Expected result:** The ordinary content-box is 236px wide before margins; a card with both classes has teal text.

1. Calculate 200 + 2×16 + 2×2 = 236.
2. The compound class selector is more specific than one class.
3. Use box-sizing: border-box to include padding/border within the 200px width.

### Concept illustration — Interactive CSS box model

Change width, padding and border, and compare content-box with border-box.

For 200px specified width, 16px padding and 2px border on each side, content-box total = 236px; border-box total = 200px, content = 164px.

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<article class="card"><h1>Profile</h1><p>HTML learner</p></article><article class="card highlight"><h2>Next</h2><p>CSS learner</p></article>
```

```css
* { box-sizing:border-box; } .card { width: 15rem; margin:.6rem; padding:1rem; border:2px solid #71838b; background:#f0f5f6; } .highlight { background:#d7f1e9; }
```

### Study independently

**Try it:** In the original preview, change padding and box-sizing. Predict the drawn width before running it and compare with calculated values.

**Common misconception:** Specified width is not always the drawn outer width.

**Debugging check:** Use the box-model/computed panel to inspect padding, border and applied rules instead of guessing.

**Real-world application:** UI developers use predictable sizing and component styles to prevent layout overflow and inconsistent behaviour.

**Recall question:** A box is 240px border-box with 20px padding and 4px border on each side. How wide is the content?

<details><summary>Show explanation</summary>

240 − 40 − 8 = 192px.

</details>

### Independent laboratory (assessment contract unchanged)

Style two reusable participant cards and explain the cascade and box model with a before/after experiment.

- [ ] Use class-based reusable rules and border-box.
- [ ] Show margin, border and padding separately.
- [ ] Explain a specificity conflict using DevTools.
- [ ] Ensure text remains readable at different font sizes.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics)

## C02 — Layouts and responsive design

**Learning outcome:** Choose flexbox or grid and build layouts that adapt to available space.

### Foundation notes

Flexbox is primarily one-dimensional: it arranges items along a main axis and can align them along a cross axis. CSS Grid is two-dimensional: rows and columns can be controlled together. Use flexbox for navigation, toolbars and flowing groups; use grid when cards need consistent columns and shared track sizing.

A responsive page adapts to available space rather than targeting specific phone brands. Start with the small-screen layout; add a media query when the content requires additional room. Relative units, flexible sizing and max-width prevent overflow. A useful grid pattern uses repeat(auto-fit, minmax(...)), but the minimum size must not exceed the actual viewport. Use min(100%, ...) for defensive sizing.

The example displays course cards in responsive columns. Resize the browser or preview frame; at narrow widths the cards wrap into one column. In DevTools, inspect grid tracks and overflowing content. Test at 320px, wider screens, doubled text and zoom. A layout that works only at a developer's screen width is not a responsive design.

### One axis or two axes?

Flexbox arranges items along one main axis and aligns them on the cross axis. flex-wrap allows additional lines; gap adds spacing between items. Grid controls shared row/column tracks. Use grid for card galleries with consistent columns, flexbox for navigation and compact toolbars.

Start mobile-first. A CSS breakpoint should respond to content needs rather than device brand. Flexible sizing, min/max widths and wrapping allow responsive layout. CSS Grid's repeat(auto-fit, minmax(...)) adapts columns to available width; guard a minimum track size with min(100%, value) when needed.

### Model the layout before testing

Suppose a container's content width is 600px, minimum card width 180px and gap 12px. Three cards need 3×180 + 2×12 = 564px, so they can fit; four need 756px. At 350px only one 180px track fits with these constraints. A wider card may grow to fill available space.

This simplified calculation assumes uniform cards and no extra margins. Check real layouts at narrow widths, enlarged text, long words and keyboard focus. Use DevTools layout inspectors to identify the track or item causing overflow.

### Key terms

- **Main axis** — Direction along which flex items are arranged.
- **Track** — Grid row or column sizing unit.
- **Breakpoint** — Point where available space calls for a different layout.

### Worked example and reasoning

```css
.courses { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(min(100%,180px),1fr)); }
.toolbar { display: flex; flex-wrap: wrap; gap: 12px; }
```

**Expected result:** Gallery columns adapt to available width; toolbar items wrap when needed.

1. Choose Grid for shared columns.
2. Use min(100%,180px) to avoid an oversized minimum on very narrow displays.
3. Use a separate Flexbox toolbar because items flow along a row.

### Concept illustration — Resize a responsive card gallery

Drag the container-width control and compare the computed number of grid tracks.

At 320px one minimum 180px track fits. At 390px two fit. At 600px three fit; the actual layout also depends on content and constraints.

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Courses</h1><div class="courses"><article>HTML Foundations</article><article>CSS Layouts</article><article>JavaScript Logic</article></div></main>
```

```css
.courses { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%, 10rem),1fr)); gap:.8rem; } article { padding:1rem; border:1px solid #7b9295; border-radius:.5rem; overflow-wrap:anywhere; }
```

### Study independently

**Try it:** In the original preview, change the minimum card width and observe wrapping. Test a long course name at a narrow browser width.

**Common misconception:** Do not use a fixed desktop width for every card or rely on a single device screenshot.

**Debugging check:** Test 320px, larger widths and increased text. Inspect computed grid track sizes and overflow.

**Real-world application:** A front-end engineer turns designs into layouts usable on phones, tablets and desktops.

**Recall question:** With width 390px, gap 12px and minimum track 180px, how many tracks fit?

<details><summary>Show explanation</summary>

Two: 180 + 12 + 180 = 372px. Three require 564px.

</details>

### Independent laboratory (assessment contract unchanged)

Design a responsive learning homepage with navigation, a flexible card layout and a small-screen layout. Record results at 320px and 1024px.

- [ ] Use flexbox for a toolbar and grid for cards.
- [ ] Avoid horizontal scrolling and clipped content.
- [ ] Use flexible units or content-based breakpoints.
- [ ] Test enlarged text and document layout decisions.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)

## C03 — Interface engineering

**Learning outcome:** Build reusable component styles with CSS variables, states and maintainable structure.

### Foundation notes

Larger interfaces need a visual system, not unrelated rules per page. CSS custom properties hold reusable design values such as spacing, colours and radius. Define shared tokens under :root and use var(--name). A component class such as .card groups the styles for a pattern; a modifier or data attribute represents a variation.

Pseudo-classes describe states such as :hover, :focus-visible, :checked and :disabled. Pseudo-elements such as ::before add presentation, not essential content. An absolute-positioned element uses its containing block, typically the nearest positioned ancestor. Normal layout flow is often simpler and more resilient; avoid positioning everything by fixed coordinates.

A course registration interface needs consistent fields, buttons, cards and feedback. Style a primary and secondary button from the same base class. Keep keyboard focus visible and avoid relying on hover for essential actions. Organise rules by reset, tokens, layout, components and utilities. In the preview, change the accent variable and observe both buttons; use the keyboard to inspect focus.

### Design tokens and reusable components

A design token gives a named value a shared purpose, such as --surface, --accent or --space. CSS custom properties inherit by default and can be overridden on a component. var(--accent, fallback) reads the token or a fallback if missing. Tokens improve consistency and make later changes easier.

Component styles should express patterns: .btn provides the base, .btn.secondary supplies an intentional variation. Keep state styles for :hover, :focus-visible and :disabled. Hover alone excludes some touch and keyboard users. Do not put essential text only in pseudo-elements.

### Positioning and organisation

Normal layout flow is resilient. Relative positioning preserves an element's flow position; absolute positioning removes it from normal flow and uses its containing block. Fixed positioning is viewport-related in typical cases. Avoid fixed-position design everywhere: long text, zoom and different screen widths require flexible content.

Organise styles by tokens, base, layout, components and utilities. Compare two repeated interfaces and identify common patterns before extracting classes. A style that can be extended by another developer without excessive overrides demonstrates engineering, not just visual polish.

### Key terms

- **Token** — Named design value shared by components.
- **Modifier** — Variation class or state on a base component.
- **Pseudo-class** — Selector describing a state, such as :focus-visible.

### Worked example and reasoning

```css
:root { --accent: #087985; --space: .75rem; }
.btn { padding: var(--space); border: 2px solid var(--accent); background: var(--accent); color: white; }
.btn.secondary { background: white; color: var(--accent); }
.btn:focus-visible { outline: 3px solid #c28a00; outline-offset: 3px; }
```

**Expected result:** Primary and secondary buttons share spacing, border and accent; focus has a visible indicator.

1. Define shared values once.
2. Reuse base rules, then override only variation properties.
3. Keep a separate visible keyboard-focus state.

### Concept illustration — Trace reusable button styles

Choose a button variant or interaction state.

**Base token**

Both variants share the same design value.

| Component | Value |
|---|---|
| --accent | #087985 |
| .btn | Shared border + padding |
| .btn.secondary | Inherits base |

**Primary**

The base component defines primary presentation.

| Component | Value |
|---|---|
| Background | Accent |
| Text | White |
| Border | Accent |

**Secondary**

Modifier overrides only necessary properties.

| Component | Value |
|---|---|
| Background | White |
| Text | Accent |
| Border | Accent (shared) |

**Keyboard focus**

State adds a visible indicator regardless of variant.

| Component | Value |
|---|---|
| Trigger | :focus-visible |
| Outline | 3px |
| Meaning | Active keyboard target |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Learning resources</h1><button class="btn">Open course</button> <button class="btn secondary">Save for later</button><p><label for="search">Find a course</label><br><input id="search" type="search"></p></main>
```

```css
:root{--accent:#087985;--radius:.5rem;} .btn{padding:.7rem 1rem;border:2px solid var(--accent);border-radius:var(--radius);background:var(--accent);color:white;} .btn.secondary{background:white;color:var(--accent);} .btn:focus-visible,input:focus-visible{outline:3px solid #c28a00;outline-offset:3px;} input{padding:.5rem;border-radius:var(--radius);}
```

### Study independently

**Try it:** Change --accent and --radius in the original editor. Add a disabled button and make sure its meaning is not communicated by colour alone.

**Common misconception:** A different class and repeated values for every button creates fragile duplication.

**Debugging check:** Change one token and inspect each affected component. Test focus and disabled state.

**Real-world application:** Design-system developers and UI engineers build consistent reusable patterns across applications.

**Recall question:** What changes if --space is overridden inside one card?

<details><summary>Show explanation</summary>

Descendant components resolving that custom property can use the local value while other cards keep the shared value.

</details>

### Independent laboratory (assessment contract unchanged)

Create a reusable course card, button pair and registration field using design tokens. Show default, hover, focus and disabled states.

- [ ] Use custom properties for recurring design values.
- [ ] Reuse base classes and meaningful modifiers.
- [ ] Demonstrate distinct focus and disabled states.
- [ ] Keep components flexible with long text.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties)

## C04 — Advanced and professional CSS

**Learning outcome:** Use modern CSS, restrained motion, accessibility and browser-aware fallback strategies.

### Foundation notes

Modern CSS provides many tools, including clamp for fluid sizes, logical properties for writing directions, media features and container queries. Use enhancements progressively: a basic layout should remain usable when an enhancement is unavailable. An @supports conditional can apply supported rules. Inspect compatibility for your intended browsers rather than assuming every feature works everywhere.

Transitions interpolate between states; keyframe animations define sequences over time. Animate properties such as transform or opacity when appropriate instead of repeatedly triggering expensive layout. Motion should serve a purpose and should not convey essential information on its own. Respect prefers-reduced-motion by reducing or removing non-essential motion.

For a professional design audit, inspect focus, colour contrast, responsive behaviour, forced colours when appropriate, long text and platform differences. A hover animation must not hide content on touch devices. The preview card animates a small transform on hover/focus; its reduced-motion rule disables the transition. Try changing the font size or reducing the animation distance. Document why you added an enhancement and its fallback.

### Choose enhancements that fail gracefully

Modern CSS features can make design more expressive. clamp(min, preferred, max) bounds a fluid value: clamp(1rem, 4vw, 2rem) grows with viewport width until its upper bound. @supports tests CSS declaration support before applying enhancements. Define a useful baseline first.

Motion should communicate a state change or relationship, not distract. Transitions interpolate between values and keyframes describe steps. Avoid unnecessary layout-changing animation; transform and opacity are often useful. Respect prefers-reduced-motion and maintain the same essential information without animation.

### Review compatibility and user needs

Browser support varies by feature and version. Check support for your audience and test on real devices. Include fallback design, visible focus, sufficient contrast, text enlargement, touch behaviour and reduced-motion mode. A stylish hover effect is not a usable alternative to an accessible action.

A reduced-motion preference does not mean disable every change; remove or reduce non-essential motion, and avoid depending on movement to convey information. Document the reason for each enhancement and the fallback result.

### Key terms

- **clamp** — CSS function bounding a preferred value between min and max.
- **@supports** — Feature query testing whether CSS is supported.
- **Reduced motion** — User preference for fewer non-essential animations.

### Worked example and reasoning

```css
.title { font-size: clamp(1rem, 4vw, 2rem); }
.card { transition: transform 160ms ease; }
.card:hover, .card:focus-within { transform: translateY(-2px); }
@media (prefers-reduced-motion: reduce) { .card { transition: none; transform: none; } }
```

**Expected result:** Fluid type within bounds; motion is removed when reduced motion is preferred.

1. A baseline layout already works without the animation.
2. Focus-within allows keyboard interaction to receive useful feedback.
3. The media query removes motion without removing content.

### Concept illustration — Compare enhancement and fallback

Choose the environment and inspect how the same content behaves.

**Baseline**

The content and controls are available first.

| Component | Value |
|---|---|
| Typography | Readable baseline |
| Motion | Not required |
| Meaning | Text + controls |

**Supported enhancement**

The enhanced behaviour is allowed when suitable.

| Component | Value |
|---|---|
| @supports | Feature available |
| Font | Bounded fluid size |
| Transition | Subtle |

**Reduced motion**

Non-essential motion is removed.

| Component | Value |
|---|---|
| Preference | reduce |
| Transition | none |
| Meaning | Unchanged |

**Unsupported feature**

The original baseline remains usable.

| Component | Value |
|---|---|
| @supports | false |
| Layout | Baseline style |
| Result | Content remains available |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Accessible interaction</h1><button class="motion">Open project details</button><p>All information remains visible without motion.</p></main>
```

```css
h1{font-size:clamp(1.4rem, 5vw, 2rem);} .motion{padding:.8rem; border:2px solid #0c6570; border-radius:.5rem;background:#e1f4f3; transition:transform 160ms ease;} .motion:hover,.motion:focus-visible{transform:translateY(-2px);} @media(prefers-reduced-motion:reduce){.motion{transition:none;transform:none;}}
```

### Study independently

**Try it:** Modify the original demo's clamp values; predict behaviour at a small and large width. Test reduced motion and explain what stays the same.

**Common misconception:** Animation must not be the only indication that an operation succeeded.

**Debugging check:** Enable reduced motion in DevTools or system settings and re-test. Verify the content and status remain understandable.

**Real-world application:** Professional front-end teams use progressive enhancement to keep interfaces robust across devices and preferences.

**Recall question:** At viewport 400px, 4vw is 16px. If 1rem is 16px and 2rem is 32px, what does clamp choose?

<details><summary>Show explanation</summary>

16px (the preferred value equals the minimum).

</details>

### Independent laboratory (assessment contract unchanged)

Conduct a CSS technical audit and implement fluid typography, an enhancement with fallback, and a reduced-motion rule.

- [ ] Keep the baseline layout usable without the enhancement.
- [ ] Use motion for feedback, not critical meaning.
- [ ] Verify keyboard focus and reduced-motion behaviour.
- [ ] Explain browser compatibility and fallback reasoning.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

## C05 — Junior front-end CSS readiness

**Learning outcome:** Translate a design requirement into a responsive, accessible and documented interface.

### Foundation notes

An interface engineer turns a design brief into a working layout. First identify the content hierarchy, navigation, likely states and breakpoints. Choose layout primitives deliberately. Build mobile-first, establish shared tokens and component patterns, and refine the page at larger widths. Evaluate requirements rather than recreating a screenshot pixel by pixel.

A professional workflow includes testing with unexpected content: longer course names, missing images, larger text, varied device sizes and keyboard navigation. Test the smallest width you support, commonly around 320px for web work, and document any limitation. Ensure focus and error states are visible. A maintainable result has understandable CSS and minimal duplicated selectors.

Use the example as a starting point for an original BIH interface. Its grid adapts to content while its nav wraps. Change the course titles to long strings, narrow the preview, and ensure no information disappears. Aim for a design your teammate could extend without creating conflicting rules. The assessment asks you to defend your layout and demonstrate a modification during review.

### Translate a brief into acceptance criteria

Start by understanding who uses the interface, what content matters and what the user must accomplish. Sketch the heading hierarchy, navigation, cards, form controls and states before styling. Choose a baseline small-screen layout, identify where extra width helps and define a reason for each breakpoint.

Use reusable tokens and components, then test content variation. A card title may be twice as long as the sample; a missing image must not break information; a label may wrap. Do not use a screenshot as the only acceptance criterion. Test semantics, usability and maintenance.

### Evidence and defence

A useful review matrix lists cases, expected behaviour, actual behaviour and result. Include keyboard-only operation, small width, desktop width, enlarged text and long data. If a check fails, reproduce it, isolate the cause and write the correction. Record any remaining limitation.

In a technical defence, explain a layout decision, not just a line of CSS. Show why a grid or flex layout was chosen, how it handles unexpected text, how the focus state works and how another developer could extend it without copying styles.

### Key terms

- **Acceptance criterion** — Observable condition that demonstrates a requirement is met.
- **Regression** — Previously working behaviour broken by a change.
- **Reproducibility** — Ability to follow evidence and repeat a result.

### Worked example and reasoning

```text
Case                Expected                Actual                  Result
320px wide          No horizontal overflow  Cards stack             Pass
Long course title   Text wraps              Text wraps              Pass
Keyboard focus      Focus visible           Outline missing         Fail
```

**Expected result:** Two cases pass; keyboard focus needs a fix and re-test.

1. Translate the requirement into an observable expectation.
2. Record the actual observation separately from the expectation.
3. Do not mark a failed case as passed just because the interface looks good.

### Concept illustration — Review a UI acceptance matrix

Choose a case and inspect expected behaviour, observation and result.

**320px width**

Stack layout and reflow instead of hiding useful information.

| Component | Value |
|---|---|
| Expected | No overflow |
| Actual | Cards stack |
| Result | Pass |

**Long course title**

A responsive component must handle realistic text variation.

| Component | Value |
|---|---|
| Expected | Wrap |
| Actual | Clipped title |
| Result | Fail — fix |

**Keyboard focus**

A visible focus indicator is required for keyboard operation.

| Component | Value |
|---|---|
| Expected | Visible |
| Actual | Outline removed |
| Result | Fail — fix |

**After corrections**

Re-run failed cases and a prior passing case.

| Component | Value |
|---|---|
| Long title | Wraps |
| Keyboard | Visible focus |
| Regression | 320px still passes |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<header class="bar"><strong>BIH Learning</strong><nav aria-label="Main"><a href="#courses">Courses</a> <a href="#contact">Contact</a></nav></header><main id="courses"><h1>Discover learning</h1><div class="grid"><article><h2>HTML</h2><p>Structure and semantics.</p></article><article><h2>CSS</h2><p>Responsive interface engineering.</p></article></div></main><footer id="contact">Demo contact section</footer>
```

```css
:root{--space:1rem;--line:#a1b3b8;} .bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:var(--space);padding:var(--space);background:#edf7f8;} .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,12rem),1fr));gap:var(--space);} article{border:1px solid var(--line);padding:var(--space);border-radius:.6rem;overflow-wrap:anywhere;} :focus-visible{outline:3px solid #066b79;outline-offset:2px;}
```

### Study independently

**Try it:** Write a five-row test matrix for your previous responsive card or site. Include at least one realistic failure and its correction.

**Common misconception:** A designer's desktop screenshot cannot demonstrate keyboard or small-screen usability.

**Debugging check:** Reproduce the failure at a documented width and inspect the responsible rule. Add a test after fixing.

**Real-world application:** Junior front-end developers contribute reviewable UI changes, receive feedback and defend design decisions.

**Recall question:** A long title overflows a card at 320px even though the desktop layout passes. What should happen?

<details><summary>Show explanation</summary>

Treat it as a failed responsive requirement, diagnose the constraint, fix and re-test.

</details>

### Independent laboratory (assessment contract unchanged)

Build a small original BIH-style learning site with Home, Courses and Contact sections (fictional content). Provide a repository and testing evidence.

- [ ] Implement responsive navigation and card layout.
- [ ] Use a documented design token and component system.
- [ ] Test 320px, wide layout, zoom and keyboard operation.
- [ ] Defend a layout decision and demonstrate an independent modification.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)

