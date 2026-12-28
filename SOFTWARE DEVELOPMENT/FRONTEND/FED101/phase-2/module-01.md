# Module 01 — HTML

FED101 HTML Studio teaching edition 2.1.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

**Start with [HTML Studio — 18 guided live coding experiments](html-studio.md)** before reading the supporting notes. Each lesson in the tracker opens with a local, automatically updating live HTML editor and visual inspection panels.

## H01 — HTML foundations

**Learning outcome:** Write a valid web document with meaningful text, images, links, lists and tables.

### Foundation notes

HTML elements represent pieces of content. An opening tag, content and closing tag form most elements; void elements such as img do not have closing tags. Attributes provide extra information, for example href specifies a link target and alt describes a meaningful image. Nest elements correctly rather than closing them out of order.

A complete document begins with the HTML doctype, followed by html (with lang), head (with title, encoding and viewport metadata) and body (visible content). The editor below supplies a document shell; when creating an independent file, include that shell yourself. Headings describe the content hierarchy, paragraphs contain prose, and lists express a collection. Use a table for actual tabular relationships, not to arrange page layout.

A BIH participant profile might use an h1 for the name, h2 for skills, ul for a list and a table for training results. Links serve navigation; buttons perform actions. Use a short descriptive link label instead of 'click here'. Alternative text should convey the image purpose, not its filename. Validate markup and try navigating the page with Tab.

### Read an HTML document like a tree

A document shell establishes standards mode, language, encoding, viewport and page title. The head contains metadata and linked resources; the body holds the visible document. Indentation is for humans, but correct nesting determines parent-child relationships.

A heading describes an information hierarchy, not font size. Paragraphs express text, lists express items, tables express relationships between rows and columns. Use CSS for visual changes. For links, href identifies a destination. For images, src identifies the image resource and alt describes its purpose when the image adds meaning.

### Attributes and content

Attributes appear in the start tag. An id should be unique within a document; classes can be reused. A void element such as img or input has no closing tag. A link to a heading can use a fragment such as #schedule, where the target has id='schedule'.

A data table should have a caption and header cells with scope for simple tables. Do not use a table only to position a page; CSS layouts solve that problem. A complete local page needs its own document shell even though the course preview already supplies one.

### Key terms

- **Element** — A structured HTML node such as a heading or paragraph.
- **Attribute** — Additional information in an opening tag.
- **Void element** — Element without child content or closing tag.
- **Fragment** — Part of a URL identifying a target within the page.

### Worked example and reasoning

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Workshop schedule</title>
</head>
<body>
  <main><h1>Workshop</h1><p><a href="#time">Session time</a></p>
  <h2 id="time">Session time</h2><p>09:00</p></main>
</body>
</html>
```

**Expected result:** A heading, a link to Session time, and its target heading and text; the tab title is Workshop schedule.

1. The doctype selects standards mode and lang identifies the document language.
2. The link fragment matches the second heading's unique id.
3. The heading order reflects the relationship between Workshop and Session time.

### Concept illustration — Explore the document tree

Select an element to inspect how the source maps to the visible document.

**Document shell**

Metadata describes the document; body contains displayed content.

| Component | Value |
|---|---|
| html | lang=en |
| head | title + meta |
| body | main |

**Heading and paragraph**

main contains the heading and paragraph siblings.

| Component | Value |
|---|---|
| main | parent |
| h1 | Workshop |
| p | Session information |

**Internal link**

The fragment in href matches the target id.

| Component | Value |
|---|---|
| a | href=#time |
| fragment | time |
| h2 | id=time |

**Table structure**

Headers describe data; rows and cells express actual relationships.

| Component | Value |
|---|---|
| table | caption + thead + tbody |
| tr | row |
| th / td | header / data |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Participant profile</h1><h2>Skills</h2><ul><li>HTML</li><li>CSS</li></ul><p><a href="#schedule">View schedule</a></p><table id="schedule"><caption>Training schedule</caption><thead><tr><th scope="col">Day</th><th scope="col">Topic</th></tr></thead><tbody><tr><td>Monday</td><td>HTML</td></tr></tbody></table></main>
```

```css
body { font: 1rem system-ui; } table { border-collapse: collapse; } td, th { border: 1px solid #627383; padding: .5rem; }
```

### Study independently

**Try it:** Add another section to the original editor example, give it a unique id and link to it from the first paragraph.

**Common misconception:** A visually large paragraph is not automatically a heading.

**Debugging check:** Inspect the DOM tree in DevTools and check the document with a validator. Fix duplicate ids and incorrectly nested tags.

**Real-world application:** An HTML developer builds reusable content templates that retain understandable structure when CSS is disabled.

**Recall question:** Why should two elements not share the same id?

<details><summary>Show explanation</summary>

An id identifies a unique element; duplicate ids make fragments, labels and DOM selection ambiguous.

</details>

### Independent laboratory (assessment contract unchanged)

Create an independent participant profile and schedule page. Use a complete document shell in your local repository, plus an accessible table and at least two descriptive links.

- [ ] Include doctype, lang, title, charset and viewport in the local document.
- [ ] Use headings in a meaningful hierarchy.
- [ ] Use lists and table headers for their intended purpose.
- [ ] Provide meaningful link labels and appropriate image alternatives.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)

## H02 — Semantic HTML

**Learning outcome:** Choose semantic landmarks and document structures that make content understandable.

### Foundation notes

Semantic HTML describes what content is, rather than merely how it appears. header, nav, main, article, section, aside and footer give structure to a page. A div is a generic container; it is useful when no meaningful element fits. Prefer a single visible main landmark for the main content. A nav identifies a major set of navigational links, not every link.

An article is a self-contained item that could stand alone, such as a notice; a section is a thematic grouping that normally has a heading. A heading establishes the content hierarchy independently of its visual size. Use CSS to change size instead of choosing h3 merely because it looks smaller than h2.

Consider a course listing containing a site header, major navigation, a main collection of articles and a footer. These roles benefit search interpretation, assistive technology and future maintainers. In the browser inspector, compare semantic elements with a page made entirely of divs. Check how the landmarks and heading outline communicate intent. A visual layout alone cannot prove semantic correctness.

### Landmarks describe the page

Semantic HTML gives browsers, assistive technology and maintainers meaningful structure. The main landmark identifies the primary content. A header at the top can contain branding and navigation; a footer provides related information. A nav represents a major group of links, not every incidental link.

Use article for self-contained content such as a course announcement. Use section for a group with a heading. An aside is complementary material; do not use it merely because a visual element appears beside something. A div is a neutral grouping when no more meaningful element applies.

### Buttons, links and headings

A link navigates to a destination; a button performs an action. Native semantics provide keyboard and accessible-name behaviour with less custom code. A heading communicates structure; CSS controls how the heading looks. Pick the element based on intent first.

Refactor one region at a time. Verify the hierarchy remains understandable with styles disabled and inspect how landmarks and headings appear in accessibility tools. If the page has two navigation regions, label them distinctly, e.g. Primary and Course contents.

### Key terms

- **Landmark** — Region with a semantic navigational role.
- **Article** — Independent piece of content.
- **Section** — Thematic grouping, usually with a heading.

### Worked example and reasoning

```html
<header><p>BIH Learning</p><nav aria-label="Primary"><a href="/courses">Courses</a></nav></header>
<main>
  <h1>Announcements</h1>
  <article><h2>New workshop</h2><p>Saturday morning.</p></article>
  <aside><h2>Related events</h2><p>Review session on Friday.</p></aside>
</main>
<footer><p>Contact the learning team.</p></footer>
```

**Expected result:** A logical landmark structure and a heading hierarchy remain available independently of CSS.

1. Separate site navigation from primary content.
2. Identify the workshop notice as an article because it stands alone.
3. The aside is related information, not simply a right column.

### Concept illustration — Compare semantic choices

Choose a content purpose and inspect the appropriate structure.

**Major navigation**

Use nav and a descriptive accessible label.

| Component | Value |
|---|---|
| Purpose | Find site sections |
| Element | nav |
| Contents | a links |

**Independent notice**

Use article when the announcement is meaningful on its own.

| Component | Value |
|---|---|
| Purpose | Workshop notice |
| Element | article |
| Heading | h2 |

**Related material**

Use aside for complementary information.

| Component | Value |
|---|---|
| Purpose | Related resources |
| Element | aside |
| Relationship | Supports main |

**Action vs navigation**

A button acts, a link navigates.

| Component | Value |
|---|---|
| Show details | button |
| Course URL | a href |
| Generic wrapper | div only if needed |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<header><p>BIH Learning</p><nav aria-label="Main"><a href="#courses">Courses</a></nav></header><main id="courses"><h1>Available courses</h1><article><h2>FED101</h2><p>Build usable web interfaces.</p></article><article><h2>Data Foundations</h2><p>Explore data concepts.</p></article></main><footer><p>Beacon Innovation Hub</p></footer>
```

```css
header, footer { background:#e7f3f3; padding: .7rem; } article { padding: .6rem; border-bottom:1px solid #abb; }
```

### Study independently

**Try it:** Inspect a fictional announcements page with styles disabled. Label one major navigation region, an article and a related-information region.

**Common misconception:** Replacing every div with section is not automatically semantic.

**Debugging check:** Ask what role the content plays; remove redundant regions and provide descriptive headings.

**Real-world application:** A front-end engineer improves screen-reader navigation and long-term maintainability of institutional websites.

**Recall question:** A course card has a Show details interaction that expands text without navigating. Which control fits?

<details><summary>Show explanation</summary>

A native button, because the user performs an action rather than navigating to a destination.

</details>

### Independent laboratory (assessment contract unchanged)

Refactor a generic announcements page into semantic landmarks, two independent articles and a related-information area.

- [ ] Use one main landmark and meaningful nav.
- [ ] Give each article a descriptive heading.
- [ ] Use section and aside only where meaning fits.
- [ ] Explain the reason for at least three landmark choices.

[Reference reading](https://developer.mozilla.org/en-US/docs/Glossary/Semantics)

## H03 — Forms and data collection

**Learning outcome:** Create an accessible form with labels, appropriate input types and browser validation.

### Foundation notes

A form groups controls used to collect information. Every control should have a meaningful accessible label. A label with a for attribute matching the input id associates visible text with the control. The name attribute determines its key in submitted data. The type influences the input interface and built-in validation: email checks basic email syntax; number supports numeric input; required prevents empty submission.

Group related radio buttons or checkboxes with fieldset and legend. Distinguish placeholder hints from labels: placeholders disappear as the user types. Provide helpful instructions and understandable error messages. GET places encoded form values in a URL and suits non-sensitive searches; POST sends values in the request body and suits state-changing operations. Neither method alone makes data secure.

A registration page needs both browser and server validation. Client checks improve feedback, but malicious or faulty clients can bypass them. Never treat a local form as a real registration or transmit personal information in a teaching sandbox. The example intercepts submit and displays a local confirmation. Try entering a malformed email or leaving a required input empty before submitting.

### Understand the form contract

A form control has an accessible label, a name used for submitted data and an optional constraint. A label's for matches the input id. Email inputs provide a basic syntax check, required prevents empty submission, and number min/max constrain numeric ranges. Placeholder text is not a substitute for a label.

A successful browser validation does not imply that the data is true. A server independently validates values, identity, authorisation and state. On a POST form, a server may require CSRF protection. On a search form GET is usually appropriate because the query is a retrieval request; avoid putting sensitive data in the URL.

### Feedback and grouping

Group related controls with fieldset and legend. A form needs visible instructions and clear feedback: explain which value is invalid and how to fix it. If a local demo intercepts submission, preventDefault avoids navigation and can display a status message. Never use a real email address in this public simulation.

Test a blank value, a malformed address, a valid-looking fictional address, and missing consent. With keyboard-only navigation, ensure the label and focus sequence are understandable. Server validation remains essential even if all browser constraints pass.

### Key terms

- **Constraint validation** — Browser checks based on HTML control attributes.
- **name** — Key used when a successful form control is submitted.
- **CSRF** — Unwanted state-changing request made through an authenticated browser.

### Worked example and reasoning

```html
<form id="rsvp">
 <label for="mail">Demo email</label>
 <input id="mail" name="email" type="email" required>
 <label><input name="consent" type="checkbox" required> Agree to demo terms</label>
 <button type="submit">Check form</button>
</form>
```

**Expected result:** The browser blocks normal form submission if constraints fail (with no custom bypass).

1. The email control has a label, type and key.
2. The checkbox is required and has an implicit label.
3. A real application still checks the request on its server.

### Concept illustration — Form validation experiment

Enter a fictional email and toggle consent; check the browser's validation result.

Try blank input, a malformed address, a valid-looking address with consent absent, and a valid-looking address with consent present. Browser checks do not store data.

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<form id="signup"><h1>Workshop interest</h1><p><label for="email">Demo email</label><br><input id="email" name="email" type="email" required placeholder="learner@example.test"></p><fieldset><legend>Session</legend><label><input type="radio" name="session" value="morning" required> Morning</label><label><input type="radio" name="session" value="evening"> Evening</label></fieldset><button>Check form</button></form><p role="status" id="result"></p>
```

```css
form { max-width: 25rem; } input[type=email] { width: 100%; padding: .4rem; box-sizing: border-box; } fieldset { margin: 1rem 0; }
```

```javascript
document.querySelector("#signup").addEventListener("submit", e => { e.preventDefault(); document.querySelector("#result").textContent = "Demo checks passed; no registration was stored."; });
```

### Study independently

**Try it:** Add a labelled required session choice to the original demo, then test empty, malformed and complete states.

**Common misconception:** A checked box in a browser alone does not prove valid server-side consent.

**Debugging check:** Use checkValidity() or inspect validity properties; test invalid cases and the backend validation separately.

**Real-world application:** A developer building registration workflows protects data integrity by pairing usable forms with server-side validation.

**Recall question:** Can a malicious client bypass required?

<details><summary>Show explanation</summary>

Yes. The server must validate the incoming request independently.

</details>

### Independent laboratory (assessment contract unchanged)

Build a fictional event RSVP form with a name, email, session choice, required consent checkbox and a local confirmation.

- [ ] Associate labels with each input and group related choices.
- [ ] Use suitable type, name and required attributes.
- [ ] Demonstrate invalid and valid input cases.
- [ ] Explain why server-side validation and privacy protections remain necessary.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms)

## H04 — HTML accessibility

**Learning outcome:** Evaluate semantic controls, text alternatives, keyboard operation and accessible names.

### Foundation notes

Accessibility means people with different abilities can understand and operate an interface. Native HTML controls often provide keyboard behaviour and accessible names automatically. A button receives focus and activates with keyboard keys; a clickable div requires extra work and often fails. Do not remove focus indicators without providing an equally clear replacement.

Images conveying information need meaningful alternative text. Decorative images can have empty alt text. Form labels and instructions should be visible; headings communicate hierarchy. Use a status region for important dynamically updated information, and avoid using colour as the only indicator of success or error. ARIA supplements native semantics when necessary; it is not a replacement for choosing the correct element.

An accessibility check combines automated tools with manual testing. Move through a page with Tab and Shift+Tab, activate buttons with keyboard controls, zoom the page, verify text contrast and check the accessible names in browser tools. Passing an automated audit alone does not prove accessibility. Compare the example's keyboard-focus style and status text by clicking or using the keyboard.

### Accessible names and native behaviour

A control can be visually obvious yet have no accessible name. Native buttons have built-in keyboard activation; links have navigation semantics. A visible label on an input connects the intended text to its accessible name. Images that convey meaning need concise alternatives; purely decorative images normally use empty alt.

Keyboard focus should follow a sensible document order. Avoid removing focus outlines unless a visible replacement is provided. When information changes after an interaction, a role=status region can communicate a non-urgent result. Do not rely only on colour: use text and icons with meaning.

### Audit using complementary methods

Accessibility is not a single score. Start with a keyboard-only test, follow with a heading/landmark inspection, check contrast and zoom, then test with appropriate assistive technology where available. Automated tooling can find some failures but cannot decide whether the language, context or workflow makes sense.

Avoid unnecessary ARIA when native HTML works. Incorrect roles can make valid controls harder to operate. The intended user should be able to identify a control, reach it, understand how to operate it and recover from an error.

### Key terms

- **Accessible name** — Text used by assistive technologies to identify an element.
- **Focus** — Current element receiving keyboard interaction.
- **Status region** — Semantic location for non-urgent dynamic feedback.

### Worked example and reasoning

```html
<button id="save">Save preference</button>
<p id="feedback" role="status">Not saved</p>
<!-- JS updates feedback.textContent after a local demo action. -->
```

**Expected result:** The button is keyboard operable by default; non-urgent feedback can be announced when updated.

1. The button text gives a meaningful accessible name.
2. Role=status conveys updates without requiring users to find a new element.
3. The status text itself states the outcome, independent of colour.

### Concept illustration — Inspect an interaction for accessibility

Compare failures and improved states; choose a scenario.

**Unlabelled control**

A placeholder alone may disappear and does not replace the visible label.

| Component | Value |
|---|---|
| Control | Input |
| Visible label | Missing |
| Improvement | label for=id |

**Keyboard focus**

Native buttons work with keyboard; focus must remain visible.

| Component | Value |
|---|---|
| Control | button |
| Tab | Reach |
| Enter / Space | Activate |

**Status update**

Meaning must not rely on a red or green colour alone.

| Component | Value |
|---|---|
| Before | Saving… |
| After | Saved (text) |
| Announcement | role=status |

**Audit**

Automated tests assist but do not replace real interaction.

| Component | Value |
|---|---|
| Keyboard | Tab + activate |
| Zoom | Check reflow |
| Assistive tech | Inspect names/roles |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Learning progress</h1><button id="complete">Mark demo complete</button><p id="message" role="status">Status: not complete</p><a href="#message">Read current status</a></main>
```

```css
button { padding:.7rem; } :focus-visible { outline:3px solid #006e75; outline-offset:3px; } #message { font-weight:bold; }
```

```javascript
document.querySelector("#complete").addEventListener("click",()=>{document.querySelector("#message").textContent="Status: complete (demo only)";});
```

### Study independently

**Try it:** Use Tab to navigate the original demo, then activate its button with the keyboard. Describe the focus indicator and the resulting status.

**Common misconception:** A colour contrast checker does not prove that every user can finish a task.

**Debugging check:** Test a button using Tab and Enter/Space; inspect name and role. Check focus visibility and reflow at increased zoom.

**Real-world application:** Accessibility specialists and front-end developers combine manual and automated evidence to improve real products.

**Recall question:** A red border marks an invalid field but no error text appears. What is missing?

<details><summary>Show explanation</summary>

Provide an understandable text error linked to the field and a clear path to correction; colour is not sufficient.

</details>

### Independent laboratory (assessment contract unchanged)

Audit and improve a small course progress interface. Test keyboard focus, accessible names, text contrast and status messages.

- [ ] Use native links/buttons and visible focus.
- [ ] Provide a text-based status, not colour alone.
- [ ] Test Tab order, zoom and accessible names.
- [ ] Document two problems found and the fixes.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility)

## H05 — HTML for SEO

**Learning outcome:** Create descriptive metadata, crawlable internal links and a clear page hierarchy.

### Foundation notes

Search engine optimisation (SEO) helps discovery and interpretation, but cannot guarantee rankings. A unique descriptive title in the head summarises the page. A meta description may be used for snippets, although search engines may choose other text. Use a useful heading and readable main content with relevant terms naturally. Repeating keywords does not create useful educational content.

Internal links made with real anchors and descriptive labels are easy to follow. Meaningful URLs and consistent navigation help users and crawlers. A canonical URL identifies the preferred version when pages have duplicates; it is not a substitute for correct redirects or unique content. A robots directive such as noindex should be chosen intentionally for pages not intended for search. Do not use robots.txt as a security control for private material.

For a public BIH HTML lesson, write a concise title describing the learning goal, a description summarising what learners practise and a link to the next lesson. Preview the visible content here; document head metadata belongs to the independent file outside the sandbox's provided shell. Check that headings, link labels and descriptions match the page itself.

### Search discoverability and meaning

A descriptive title identifies the page in browser tabs and can inform search results. The meta description summarises the content; search systems may select different snippets. Headings and useful, original content help readers and crawlers understand the topic. Repetition of keywords does not guarantee search ranking.

Internal links should have meaningful labels and actual href targets. Use stable URLs, avoid unnecessary duplication, and make intended public content reachable from navigation. A canonical URL can identify a preferred version of similar pages, but it is a signal rather than a guaranteed indexing outcome.

### Keep public discovery separate from private access

Robots directives concern crawling and indexing, not permission. A noindex directive may prevent indexing when a crawler can read it; robots.txt can limit crawling, but neither protects confidential material. Protected assessments need server-side authentication and authorisation.

Audit a lesson page by checking unique title, description, heading hierarchy, link destinations and canonical choice. When previews should not be indexed, mark them intentionally. Do not accidentally place member answers or personal records in public HTML or metadata.

### Key terms

- **Metadata** — Information about a document, usually in its head.
- **Canonical** — Preferred URL for duplicate or similar content.
- **Crawlable link** — A navigation link a crawler can follow.

### Worked example and reasoning

```html
<head>
 <title>HTML Forms and Validation | BIH Learning</title>
 <meta name="description" content="Practise labels, input types and browser validation.">
 <link rel="canonical" href="https://learn.example.test/html-forms/">
</head>
```

**Expected result:** A descriptive document title and consistent preferred public URL.

1. Title states the topic and brand.
2. Description summarises the actual learning content.
3. Canonical points to a stable preferred public page; use a real domain in production.

### Concept illustration — Analyse page discoverability

Choose a page type and inspect its appropriate behaviour.

**Public lesson**

Public content can have a canonical URL and useful description.

| Component | Value |
|---|---|
| Title | HTML Forms |
| Canonical | /html-forms/ |
| Access | Public |

**Duplicate URL**

Choose a preferred version when the content is substantially identical.

| Component | Value |
|---|---|
| Variant | /html-forms/?source=menu |
| Canonical | /html-forms/ |
| Content | Same lesson |

**Preview**

A development preview should not be indexed inadvertently.

| Component | Value |
|---|---|
| Robots | noindex |
| Content | Preview only |
| Visibility | Depends on deployment access |

**Assessment**

Search directives are not access controls.

| Component | Value |
|---|---|
| Route | /competency/ |
| Indexing | Noindex appropriate |
| Security | Server authorisation |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>HTML forms: accessible data collection</h1><p>Practise labels, input types and validation.</p><nav aria-label="Related lessons"><ul><li><a href="#exercise">Form practice exercise</a></li></ul></nav><h2 id="exercise">Exercise</h2><p>Associate each control with a visible label.</p></main>
```

```css
main { max-width: 35rem; } h1 { line-height: 1.2; }
```

### Study independently

**Try it:** Write a title, description and descriptive related-lesson link for an original page. Explain why the assessment route needs separate access control.

**Common misconception:** Putting private assessment URLs in robots.txt is not a security measure.

**Debugging check:** Check the response status and visible metadata; verify unauthorised access is actually denied by the server.

**Real-world application:** A web developer or SEO engineer improves discoverability without sacrificing privacy or accessibility.

**Recall question:** Can a title and description promise that a page will rank first?

<details><summary>Show explanation</summary>

No. They describe a page; search ranking depends on many signals and is not guaranteed.

</details>

### Independent laboratory (assessment contract unchanged)

Prepare an SEO-ready fictional public lesson page, with a real document head and useful internal navigation. Include a proposed title and description in your evidence.

- [ ] Use a unique, accurate title and description.
- [ ] Use informative headings and link text.
- [ ] Explain when canonical and noindex are appropriate.
- [ ] Show that public learning notes are distinct from protected assessments.

[Reference reading](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

## H06 — Professional HTML

**Learning outcome:** Refactor a production-quality document with correct structure, resource handling and review evidence.

### Foundation notes

Professional HTML prioritises clear semantics, predictable behaviour and maintainability. Repeated interface patterns should follow consistent markup; indentation and descriptive names make reviews easier. Keep presentation and behaviour separate in external stylesheets and scripts where appropriate. Defer scripts that depend on parsed markup rather than blocking initial page parsing.

Responsive images can use srcset and sizes when multiple image widths are available; dimensions help the browser reserve space. Use lazy loading for suitable below-the-fold images, not essential first content without measuring. Avoid unnecessary nested containers and duplicate ids. Be careful with third-party embeds because they affect performance, privacy and reliability.

A production readiness review checks valid HTML, landmarks, keyboard operation, metadata, resource loading and graceful degradation without JavaScript. Test actual documents in local development and inspect the console. The sandbox below demonstrates a self-contained article with details that opens without JavaScript; the browser supplies the disclosure behaviour. Prefer native functionality when it meets the design.

### Production document organisation

A readable page uses consistent semantics, names and formatting. Separate shared CSS and JS into maintainable assets where appropriate. A script with defer runs after HTML parsing in document order (for classic scripts); unnecessary blocking scripts can delay parsing.

Images are often large resources. Width and height attributes reserve aspect ratio space and reduce unexpected movement. Responsive image candidates let the browser choose a resource suited to the display; use sizes and srcset appropriately. Lazy loading can be useful for below-the-fold media, but do not blindly defer essential first content.

### Progressive enhancement and review evidence

Start with useful HTML and native features. Add CSS and JavaScript only where they improve the interface. A disclosure element can work without JS; an enhanced workflow should still present meaningful information if a script fails. Evaluate third-party embeds for privacy, accessibility and performance.

Before declaring readiness, validate local documents, check broken links, test without JavaScript where appropriate, inspect the Network panel and keyboard interactions, and document limitations. Reproducible evidence is more useful to a reviewer than a claim that the page 'looks perfect'.

### Key terms

- **defer** — Attribute that delays execution of a classic external script until after parsing.
- **Progressive enhancement** — Start with useful baseline content, then add supported improvements.
- **Layout shift** — Unexpected movement of displayed elements.

### Worked example and reasoning

```html
<head>
 <link rel="stylesheet" href="styles.css">
 <script src="main.js" defer></script>
</head>
<body>
 <article><h1>Project review</h1>
  <details><summary>Evidence checklist</summary><p>Validation, accessible controls and a README.</p></details>
 </article>
</body>
```

**Expected result:** A native disclosure remains functional even if main.js fails.

1. The stylesheet and script are separate files.
2. defer avoids executing the classic script before content has been parsed.
3. details and summary provide a meaningful baseline interaction.

### Concept illustration — Run a readiness review

Select a review condition and see what to inspect.

**Document parse**

Malformatted or duplicate identifiers can hinder predictable selection.

| Component | Value |
|---|---|
| HTML | Semantic + valid |
| IDs | Unique |
| Check | Validator + Elements |

**Resources**

CSS and JavaScript should be predictable and organised.

| Component | Value |
|---|---|
| CSS | External asset |
| Script | defer |
| Network | Status + type |

**JavaScript unavailable**

Useful baseline content should remain.

| Component | Value |
|---|---|
| Native details | Works |
| Enhancement | Unavailable |
| Outcome | Still understandable |

**Release review**

Submit reproducible evidence rather than unsupported claims.

| Component | Value |
|---|---|
| Keyboard | Operate controls |
| Responsive media | Check layout |
| README | Known limitations |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>BIH project notice</h1><article><h2>Portfolio review</h2><p>Submit a link to an original project and write a short reflection.</p><details><summary>Review requirements</summary><ul><li>Semantic structure</li><li>Accessible controls</li><li>Independent evidence</li></ul></details></article></main>
```

```css
article { border: 1px solid #9aa; border-radius: .6rem; padding: 1rem; } summary { cursor:pointer; font-weight:600; }
```

### Study independently

**Try it:** Build a small standalone document that uses a details element without JS. Validate the source, inspect resource status and document a failure scenario.

**Common misconception:** Do not claim a site is accessible merely because its HTML validates.

**Debugging check:** Disable JavaScript in a local test profile and record which core content and controls remain usable.

**Real-world application:** Production teams need maintainable HTML, verified resource loading and clear review evidence.

**Recall question:** Why might a large image cause content to jump?

<details><summary>Show explanation</summary>

If its dimensions or aspect ratio are unknown before loading, the browser may need to re-layout surrounding content.

</details>

### Independent laboratory (assessment contract unchanged)

Refactor your HTML profile or event page into a production-quality mini website and document validation, accessibility and resource-loading checks.

- [ ] Use consistent semantic markup and unique ids.
- [ ] Document a responsive media strategy and fallback.
- [ ] Verify basic navigation without JavaScript.
- [ ] Include a short README and validation evidence.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/HTML)

