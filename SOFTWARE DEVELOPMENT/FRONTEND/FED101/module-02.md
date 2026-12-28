# Module 02 — CSS

FED101 · 1.0.0-rc.1

## C01 — CSS foundations

**Outcome:** Use selectors, cascade, specificity, inheritance and the box model to style HTML predictably.

A CSS rule selects elements and assigns property-value pairs. A type selector matches a tag; a class selector targets reusable groups; an ID selector matches a specific id. When rules compete, the cascade evaluates origin, importance, layers, specificity and order. For ordinary rules at the same origin/layer, more specific selectors win; equal specificity is resolved by later order. Prefer reusable low-specificity styles rather than escalating with !important.

The box model describes content, padding, border and margin. With content-box, specified width excludes padding and border. With border-box, specified width includes them. The actual space used can also include margins. Some properties, such as color, inherit naturally; others, such as margin, usually do not.

In a profile card, change the padding, border and width and inspect the browser's computed styles. If unexpected styles appear, identify the rule affecting the property before overriding it. In the example, the highlighted card uses a second class. Try altering the order of the two class rules and note the result.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<article class="card"><h1>Profile</h1><p>HTML learner</p></article><article class="card highlight"><h2>Next</h2><p>CSS learner</p></article>
```

```css
* { box-sizing:border-box; } .card { width: 15rem; margin:.6rem; padding:1rem; border:2px solid #71838b; background:#f0f5f6; } .highlight { background:#d7f1e9; }
```

### Independent laboratory

Style two reusable participant cards and explain the cascade and box model with a before/after experiment.

- [ ] Use class-based reusable rules and border-box.
- [ ] Show margin, border and padding separately.
- [ ] Explain a specificity conflict using DevTools.
- [ ] Ensure text remains readable at different font sizes.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics)

[Original BIH roadmap level](../css/Level%201%20-%20CSS%20Foundations.md)

## C02 — Layouts and responsive design

**Outcome:** Choose flexbox or grid and build layouts that adapt to available space.

Flexbox is primarily one-dimensional: it arranges items along a main axis and can align them along a cross axis. CSS Grid is two-dimensional: rows and columns can be controlled together. Use flexbox for navigation, toolbars and flowing groups; use grid when cards need consistent columns and shared track sizing.

A responsive page adapts to available space rather than targeting specific phone brands. Start with the small-screen layout; add a media query when the content requires additional room. Relative units, flexible sizing and max-width prevent overflow. A useful grid pattern uses repeat(auto-fit, minmax(...)), but the minimum size must not exceed the actual viewport. Use min(100%, ...) for defensive sizing.

The example displays course cards in responsive columns. Resize the browser or preview frame; at narrow widths the cards wrap into one column. In DevTools, inspect grid tracks and overflowing content. Test at 320px, wider screens, doubled text and zoom. A layout that works only at a developer's screen width is not a responsive design.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Courses</h1><div class="courses"><article>HTML Foundations</article><article>CSS Layouts</article><article>JavaScript Logic</article></div></main>
```

```css
.courses { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%, 10rem),1fr)); gap:.8rem; } article { padding:1rem; border:1px solid #7b9295; border-radius:.5rem; overflow-wrap:anywhere; }
```

### Independent laboratory

Design a responsive learning homepage with navigation, a flexible card layout and a small-screen layout. Record results at 320px and 1024px.

- [ ] Use flexbox for a toolbar and grid for cards.
- [ ] Avoid horizontal scrolling and clipped content.
- [ ] Use flexible units or content-based breakpoints.
- [ ] Test enlarged text and document layout decisions.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)

[Original BIH roadmap level](../css/Level%202%20-%20Layouts%20%26%20Responsive%20Design.md)

## C03 — Interface engineering

**Outcome:** Build reusable component styles with CSS variables, states and maintainable structure.

Larger interfaces need a visual system, not unrelated rules per page. CSS custom properties hold reusable design values such as spacing, colours and radius. Define shared tokens under :root and use var(--name). A component class such as .card groups the styles for a pattern; a modifier or data attribute represents a variation.

Pseudo-classes describe states such as :hover, :focus-visible, :checked and :disabled. Pseudo-elements such as ::before add presentation, not essential content. An absolute-positioned element uses its containing block, typically the nearest positioned ancestor. Normal layout flow is often simpler and more resilient; avoid positioning everything by fixed coordinates.

A course registration interface needs consistent fields, buttons, cards and feedback. Style a primary and secondary button from the same base class. Keep keyboard focus visible and avoid relying on hover for essential actions. Organise rules by reset, tokens, layout, components and utilities. In the preview, change the accent variable and observe both buttons; use the keyboard to inspect focus.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Learning resources</h1><button class="btn">Open course</button> <button class="btn secondary">Save for later</button><p><label for="search">Find a course</label><br><input id="search" type="search"></p></main>
```

```css
:root{--accent:#087985;--radius:.5rem;} .btn{padding:.7rem 1rem;border:2px solid var(--accent);border-radius:var(--radius);background:var(--accent);color:white;} .btn.secondary{background:white;color:var(--accent);} .btn:focus-visible,input:focus-visible{outline:3px solid #c28a00;outline-offset:3px;} input{padding:.5rem;border-radius:var(--radius);}
```

### Independent laboratory

Create a reusable course card, button pair and registration field using design tokens. Show default, hover, focus and disabled states.

- [ ] Use custom properties for recurring design values.
- [ ] Reuse base classes and meaningful modifiers.
- [ ] Demonstrate distinct focus and disabled states.
- [ ] Keep components flexible with long text.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties)

[Original BIH roadmap level](../css/Level%203%20-%20Interface%20Engineering.md)

## C04 — Advanced and professional CSS

**Outcome:** Use modern CSS, restrained motion, accessibility and browser-aware fallback strategies.

Modern CSS provides many tools, including clamp for fluid sizes, logical properties for writing directions, media features and container queries. Use enhancements progressively: a basic layout should remain usable when an enhancement is unavailable. An @supports conditional can apply supported rules. Inspect compatibility for your intended browsers rather than assuming every feature works everywhere.

Transitions interpolate between states; keyframe animations define sequences over time. Animate properties such as transform or opacity when appropriate instead of repeatedly triggering expensive layout. Motion should serve a purpose and should not convey essential information on its own. Respect prefers-reduced-motion by reducing or removing non-essential motion.

For a professional design audit, inspect focus, colour contrast, responsive behaviour, forced colours when appropriate, long text and platform differences. A hover animation must not hide content on touch devices. The preview card animates a small transform on hover/focus; its reduced-motion rule disables the transition. Try changing the font size or reducing the animation distance. Document why you added an enhancement and its fallback.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Accessible interaction</h1><button class="motion">Open project details</button><p>All information remains visible without motion.</p></main>
```

```css
h1{font-size:clamp(1.4rem, 5vw, 2rem);} .motion{padding:.8rem; border:2px solid #0c6570; border-radius:.5rem;background:#e1f4f3; transition:transform 160ms ease;} .motion:hover,.motion:focus-visible{transform:translateY(-2px);} @media(prefers-reduced-motion:reduce){.motion{transition:none;transform:none;}}
```

### Independent laboratory

Conduct a CSS technical audit and implement fluid typography, an enhancement with fallback, and a reduced-motion rule.

- [ ] Keep the baseline layout usable without the enhancement.
- [ ] Use motion for feedback, not critical meaning.
- [ ] Verify keyboard focus and reduced-motion behaviour.
- [ ] Explain browser compatibility and fallback reasoning.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

[Original BIH roadmap level](../css/Level%204%20-%20Advanced%20%26%20Professional%20CSS.md)

## C05 — Junior front-end CSS readiness

**Outcome:** Translate a design requirement into a responsive, accessible and documented interface.

An interface engineer turns a design brief into a working layout. First identify the content hierarchy, navigation, likely states and breakpoints. Choose layout primitives deliberately. Build mobile-first, establish shared tokens and component patterns, and refine the page at larger widths. Evaluate requirements rather than recreating a screenshot pixel by pixel.

A professional workflow includes testing with unexpected content: longer course names, missing images, larger text, varied device sizes and keyboard navigation. Test the smallest width you support, commonly around 320px for web work, and document any limitation. Ensure focus and error states are visible. A maintainable result has understandable CSS and minimal duplicated selectors.

Use the example as a starting point for an original BIH interface. Its grid adapts to content while its nav wraps. Change the course titles to long strings, narrow the preview, and ensure no information disappears. Aim for a design your teammate could extend without creating conflicting rules. The assessment asks you to defend your layout and demonstrate a modification during review.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<header class="bar"><strong>BIH Learning</strong><nav aria-label="Main"><a href="#courses">Courses</a> <a href="#contact">Contact</a></nav></header><main id="courses"><h1>Discover learning</h1><div class="grid"><article><h2>HTML</h2><p>Structure and semantics.</p></article><article><h2>CSS</h2><p>Responsive interface engineering.</p></article></div></main><footer id="contact">Demo contact section</footer>
```

```css
:root{--space:1rem;--line:#a1b3b8;} .bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:var(--space);padding:var(--space);background:#edf7f8;} .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,12rem),1fr));gap:var(--space);} article{border:1px solid var(--line);padding:var(--space);border-radius:.6rem;overflow-wrap:anywhere;} :focus-visible{outline:3px solid #066b79;outline-offset:2px;}
```

### Independent laboratory

Build a small original BIH-style learning site with Home, Courses and Contact sections (fictional content). Provide a repository and testing evidence.

- [ ] Implement responsive navigation and card layout.
- [ ] Use a documented design token and component system.
- [ ] Test 320px, wide layout, zoom and keyboard operation.
- [ ] Defend a layout decision and demonstrate an independent modification.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)

[Original BIH roadmap level](../css/Level%205%20-%20Junior%20Frontend%20CSS%20Readiness.md)

