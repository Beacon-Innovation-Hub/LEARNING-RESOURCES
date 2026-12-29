# CSS

[Simple English lesson index](clarity.md)

## CSS foundations

CSS selects HTML elements and applies styling rules. The box model explains how much space each element uses.

### Anatomy of a CSS rule

Read the selector, property and value.

**Rule**

**.card** (Selector) → **color** (Property) → **blue** (Value) → **Course card** (Blue text)

The selector chooses the elements; the declaration describes their style.

### Content-box vs border-box

Switch sizing models; compare all widths in pixels.

**content-box**

| Quantity | Value | Scale maximum |
|---|---:|---:|
| Content | 200 | 240 |
| Padding on both sides | 32 | 240 |
| Borders on both sides | 4 | 240 |
| Total box width | 236 | 240 |

200 + 16 + 16 + 2 + 2 = 236 px.

**border-box**

| Quantity | Value | Scale maximum |
|---|---:|---:|
| Content | 164 | 240 |
| Padding on both sides | 32 | 240 |
| Borders on both sides | 4 | 240 |
| Total box width | 200 | 240 |

200 − 32 − 4 = 164 px content width.

### Rules and the cascade

A CSS rule has a selector, property and value. For example, .card { color: blue; } selects elements with class card and sets their text colour.

A tag selector matches elements such as p; a class matches reusable groups; an ID targets a unique id. If ordinary rules have the same origin and layer, a more specific selector wins. If specificity is equal, the later rule wins. Importance, layers and origin also affect the cascade. Use simple reusable selectors.

### Understand element size

Content is the inside of a box. Padding adds space inside the border. Margin adds space outside it. With content-box, the width excludes padding and border; with border-box, the width includes them.

Some properties such as color pass down to children through inheritance. Margin usually does not. Inspect computed styles to find which rule actually controls a value.

### Key terms

- **Selector**: A pattern that matches elements.
- **Cascade**: Rules deciding which CSS declaration wins.
- **Specificity**: The relative priority of a selector in a comparable cascade context.
- **Box model**: Content, padding, border and margin.

### Workplace application

A 200 px content box with 16 px padding and 2 px border on each side is 236 px wide before margin.

### Self-check

With border-box and a width of 200 px, are padding and border added outside the width?

<details>
<summary>Show explanation</summary>

No. They are included inside the specified 200 px.

</details>

---

## Layouts and responsive design

Responsive layouts adapt to the room available. Flexbox arranges items mainly in one direction; Grid controls rows and columns.

### Flexbox and Grid

A grid aligns columns and rows.

**Grid layout**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course directory | Heading |
| tile | HTML | Card |
| tile | CSS | Card |
| tile | JavaScript | Card |
| tile | Git | Card |

The two columns share track widths across both rows.

### One design, different widths

Switch the viewport model to see how cards reflow.

**Narrow · 320 px**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Courses | Heading |
| tile | HTML | Card |
| tile | CSS | Card |
| tile | JavaScript | Card |

A single column prevents horizontal overflow.

**Medium · 480 px**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Courses | Heading |
| tile | HTML | Card |
| tile | CSS | Card |
| tile | JavaScript | Card |

Two cards can share an available row.

**Wide · 800 px**

Layout: three-column model

| Region | Content | Detail |
|---|---|---|
| wide | Courses | Heading |
| tile | HTML | Card |
| tile | CSS | Card |
| tile | JavaScript | Card |

Three columns fit when there is enough room.

### Choose the right layout

Flexbox works well for menus, toolbars and groups of items that flow along one main axis. Grid works well for card layouts that need aligned rows and columns.

Use flexible sizes instead of fixed screen positions. A max-width can prevent very wide content. Start with the narrowest layout, then add space-dependent changes.

### Design for available space

A media query applies rules when conditions such as screen width match. A grid can use repeat(auto-fit, minmax(...)) to add columns as space permits. Ensure the minimum size fits even a small screen.

Test at 320 px, on larger screens, and with zoom and larger text. Check for visible content that overflows. A responsive design works beyond the developer's own device.

### Key terms

- **Flexbox**: CSS layout along a main axis and cross axis.
- **Grid**: CSS layout using rows and columns.
- **Breakpoint**: A condition where the layout needs to change.
- **Viewport**: The area of the browser displaying a page.

### Workplace application

A course directory shows one card on a narrow phone and more cards across a wider desktop.

### Self-check

Should responsive breakpoints be based only on specific phone brands?

<details>
<summary>Show explanation</summary>

No. Add a breakpoint when the content needs more or less space.

</details>

---

## Interface engineering

A design system uses shared colours, spacing and component styles so a website looks and behaves consistently.

### A shared design system

Trace values from shared tokens to reusable components.

**Shared CSS**

- **:root** — Design tokens
  - **--accent** — Brand colour
  - **--space** — Spacing
  - **--radius** — Corner size
- **Components** — Reusable styles
  - **.button** — Uses tokens
  - **.card** — Uses tokens
  - **.field** — Uses tokens

Each component can reuse the same base values.

### Button states

Switch the state and inspect the visible feedback.

**Default**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course enrolment | Form |
| action | Continue | Default button |

The button is available and clearly labelled.

**Keyboard focus**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course enrolment | Form |
| focus | Continue | Focused button |

A distinct visible focus boundary shows which control is active.

**Disabled**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course enrolment | Form |
| muted | Continue | Complete required fields |

Visible text explains why the unavailable action cannot be used.

### Reuse design decisions

CSS custom properties (variables) let you store values once. Define a token such as --accent in :root and use var(--accent) in different components. Change one token to update every component that uses it.

A component class groups styles for a repeated pattern. A modifier class or data attribute changes a variation without copying the base styles. Keep global tokens, layout and component rules organised.

### Style meaningful states

Pseudo-classes such as :hover, :focus-visible and :disabled describe states. Keep focus visible and provide actions that work without hover. Pseudo-elements such as ::before add visual presentation, not essential content.

Normal layout flow is usually more flexible than fixed positions. Absolute positioning uses a containing block, normally the nearest positioned ancestor. Use it only where it fits the design.

### Key terms

- **Token**: A reusable design value such as a colour or spacing size.
- **Custom property**: A CSS value named with -- and read with var().
- **Component**: A reusable interface pattern.
- **Pseudo-class**: A selector that matches an element state.

### Workplace application

Primary and secondary course buttons share the same base style, while their colours and borders communicate different actions.

### Self-check

What is the benefit of using the same --accent variable in several components?

<details>
<summary>Show explanation</summary>

One update keeps all those components consistent.

</details>

---

## Advanced and professional CSS

Advanced CSS can improve an interface, but the basic layout must remain useful if a browser or a user needs a simpler experience.

### Progressive CSS enhancement

Start with the basic layout before applying supported features.

**Enhancement path**

**Base CSS** (Readable layout) → **@supports** (Check feature) → **Result** (Supported: enhance; otherwise keep the base)

If an enhancement is unsupported, the basic design remains usable.

### Motion preference

Compare equivalent feedback with and without movement.

**Standard motion**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course list | Keyboard navigation |
| focus | HTML course | Focus outline + movement effect |
| tile | CSS course | Unfocused |

A small lift may supplement the focus outline.

**Reduced motion**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course list | Keyboard navigation |
| focus | HTML course | Focus outline only |
| tile | CSS course | Unfocused |

The focus outline communicates the same state without motion.

### Enhance a working layout

clamp can limit a size between a minimum and maximum. Logical properties such as margin-inline adapt to writing direction. Container queries respond to the size of a container. @supports checks whether a browser understands a feature.

Start with a usable fallback. Test support and choose enhancements based on the intended browsers. Keep the basic content and controls available.

### Use motion carefully

A transition animates a change between states; keyframes describe a sequence. Transform and opacity can often move or fade a visual without repeatedly recalculating layout. Animation should not carry essential information on its own.

Respect prefers-reduced-motion. Test focus, contrast, forced colours, long text and touch interaction. Hover effects must not hide essential content on touch devices.

### Key terms

- **Transition**: A gradual change between CSS values.
- **Keyframes**: Steps in a CSS animation.
- **Feature query**: An @supports condition that checks CSS support.
- **Reduced motion**: A user preference to reduce non-essential movement.

### Workplace application

A card may lift slightly when focused on a desktop. With reduced motion, it may show the same clear outline without movement.

### Self-check

What should reduced-motion mode do to important information?

<details>
<summary>Show explanation</summary>

Keep it available; remove or reduce only unnecessary movement.

</details>

---

## Junior front-end CSS readiness

A junior front-end developer builds a usable design, tests it with realistic content and explains why the layout works.

### From design brief to evidence

Follow the work from requirement to review.

**Review workflow**

**Brief** (What users need) → **Sketch** (Mobile first) → **Build** (Reusable CSS) → **Test** (Widths and keyboard) → **Review** (Explain limitations)

A usable result and test evidence matter more than a pixel-perfect screenshot.

### Stress-test a course card

Compare a short title with an unexpected longer one.

**Typical content**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | HTML foundations | Course card |
| full | Learn document structure. | Description |
| action | Open course | Readable control |

The heading and button fit comfortably.

**Long content**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Introduction to accessible and responsive front-end interface engineering | Long course name |
| full | A detailed description wraps instead of clipping. | Flexible height |
| action | Open course | Still available |

A flexible layout wraps the heading and keeps the action accessible.

### Turn a brief into a design

Find the main task, important content, controls and states first. Sketch the smallest screen before choosing Flexbox, Grid, spacing and reusable components.

Do not simply copy a screenshot. Build to the requirements: content must remain readable, controls must be usable and data must fit under normal and unusual conditions.

### Test and explain your work

Use long names, missing images, larger text and keyboard navigation. Check a small screen such as 320 px and a wider one. Keep focus and error feedback clear.

Document your CSS decisions, tests and known limits. A teammate should be able to change a component without creating conflicting rules. The lab requires an original implementation and an independent explanation.

### Key terms

- **Acceptance criterion**: A clear condition that the finished interface must meet.
- **Edge case**: An unusual input or condition that should be tested.
- **Mobile-first**: Designing the narrow layout first, then expanding.
- **Maintainability**: How easily future developers can understand and change code.

### Workplace application

A directory card with a long course name must wrap its text instead of covering its action button.

### Self-check

Why test with longer course names?

<details>
<summary>Show explanation</summary>

Real content may be longer than sample text. It must remain readable and not overflow.

</details>

---

