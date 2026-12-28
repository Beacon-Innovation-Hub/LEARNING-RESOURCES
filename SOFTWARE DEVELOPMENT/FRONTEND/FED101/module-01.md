# Module 01 — HTML

FED101 · 1.0.0-rc.1

## H01 — HTML foundations

**Outcome:** Write a valid web document with meaningful text, images, links, lists and tables.

HTML elements represent pieces of content. An opening tag, content and closing tag form most elements; void elements such as img do not have closing tags. Attributes provide extra information, for example href specifies a link target and alt describes a meaningful image. Nest elements correctly rather than closing them out of order.

A complete document begins with the HTML doctype, followed by html (with lang), head (with title, encoding and viewport metadata) and body (visible content). The editor below supplies a document shell; when creating an independent file, include that shell yourself. Headings describe the content hierarchy, paragraphs contain prose, and lists express a collection. Use a table for actual tabular relationships, not to arrange page layout.

A BIH participant profile might use an h1 for the name, h2 for skills, ul for a list and a table for training results. Links serve navigation; buttons perform actions. Use a short descriptive link label instead of 'click here'. Alternative text should convey the image purpose, not its filename. Validate markup and try navigating the page with Tab.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Participant profile</h1><h2>Skills</h2><ul><li>HTML</li><li>CSS</li></ul><p><a href="#schedule">View schedule</a></p><table id="schedule"><caption>Training schedule</caption><thead><tr><th scope="col">Day</th><th scope="col">Topic</th></tr></thead><tbody><tr><td>Monday</td><td>HTML</td></tr></tbody></table></main>
```

```css
body { font: 1rem system-ui; } table { border-collapse: collapse; } td, th { border: 1px solid #627383; padding: .5rem; }
```

### Independent laboratory

Create an independent participant profile and schedule page. Use a complete document shell in your local repository, plus an accessible table and at least two descriptive links.

- [ ] Include doctype, lang, title, charset and viewport in the local document.
- [ ] Use headings in a meaningful hierarchy.
- [ ] Use lists and table headers for their intended purpose.
- [ ] Provide meaningful link labels and appropriate image alternatives.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)

[Original BIH roadmap level](../html/Level%201%20%E2%80%94%20HTML%20Foundations.md)

## H02 — Semantic HTML

**Outcome:** Choose semantic landmarks and document structures that make content understandable.

Semantic HTML describes what content is, rather than merely how it appears. header, nav, main, article, section, aside and footer give structure to a page. A div is a generic container; it is useful when no meaningful element fits. Prefer a single visible main landmark for the main content. A nav identifies a major set of navigational links, not every link.

An article is a self-contained item that could stand alone, such as a notice; a section is a thematic grouping that normally has a heading. A heading establishes the content hierarchy independently of its visual size. Use CSS to change size instead of choosing h3 merely because it looks smaller than h2.

Consider a course listing containing a site header, major navigation, a main collection of articles and a footer. These roles benefit search interpretation, assistive technology and future maintainers. In the browser inspector, compare semantic elements with a page made entirely of divs. Check how the landmarks and heading outline communicate intent. A visual layout alone cannot prove semantic correctness.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<header><p>BIH Learning</p><nav aria-label="Main"><a href="#courses">Courses</a></nav></header><main id="courses"><h1>Available courses</h1><article><h2>FED101</h2><p>Build usable web interfaces.</p></article><article><h2>Data Foundations</h2><p>Explore data concepts.</p></article></main><footer><p>Beacon Innovation Hub</p></footer>
```

```css
header, footer { background:#e7f3f3; padding: .7rem; } article { padding: .6rem; border-bottom:1px solid #abb; }
```

### Independent laboratory

Refactor a generic announcements page into semantic landmarks, two independent articles and a related-information area.

- [ ] Use one main landmark and meaningful nav.
- [ ] Give each article a descriptive heading.
- [ ] Use section and aside only where meaning fits.
- [ ] Explain the reason for at least three landmark choices.

[Reference reading](https://developer.mozilla.org/en-US/docs/Glossary/Semantics)

[Original BIH roadmap level](../html/Level%202%20%E2%80%94%20Semantic%20HTML.md)

## H03 — Forms and data collection

**Outcome:** Create an accessible form with labels, appropriate input types and browser validation.

A form groups controls used to collect information. Every control should have a meaningful accessible label. A label with a for attribute matching the input id associates visible text with the control. The name attribute determines its key in submitted data. The type influences the input interface and built-in validation: email checks basic email syntax; number supports numeric input; required prevents empty submission.

Group related radio buttons or checkboxes with fieldset and legend. Distinguish placeholder hints from labels: placeholders disappear as the user types. Provide helpful instructions and understandable error messages. GET places encoded form values in a URL and suits non-sensitive searches; POST sends values in the request body and suits state-changing operations. Neither method alone makes data secure.

A registration page needs both browser and server validation. Client checks improve feedback, but malicious or faulty clients can bypass them. Never treat a local form as a real registration or transmit personal information in a teaching sandbox. The example intercepts submit and displays a local confirmation. Try entering a malformed email or leaving a required input empty before submitting.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<form id="signup"><h1>Workshop interest</h1><p><label for="email">Demo email</label><br><input id="email" name="email" type="email" required placeholder="learner@example.test"></p><fieldset><legend>Session</legend><label><input type="radio" name="session" value="morning" required> Morning</label><label><input type="radio" name="session" value="evening"> Evening</label></fieldset><button>Check form</button></form><p role="status" id="result"></p>
```

```css
form { max-width: 25rem; } input[type=email] { width: 100%; padding: .4rem; box-sizing: border-box; } fieldset { margin: 1rem 0; }
```

```javascript
document.querySelector("#signup").addEventListener("submit", e => { e.preventDefault(); document.querySelector("#result").textContent = "Demo checks passed; no registration was stored."; });
```

### Independent laboratory

Build a fictional event RSVP form with a name, email, session choice, required consent checkbox and a local confirmation.

- [ ] Associate labels with each input and group related choices.
- [ ] Use suitable type, name and required attributes.
- [ ] Demonstrate invalid and valid input cases.
- [ ] Explain why server-side validation and privacy protections remain necessary.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms)

[Original BIH roadmap level](../html/Level%203%20%E2%80%94%20Forms%20%26%20Data%20Collection.md)

## H04 — HTML accessibility

**Outcome:** Evaluate semantic controls, text alternatives, keyboard operation and accessible names.

Accessibility means people with different abilities can understand and operate an interface. Native HTML controls often provide keyboard behaviour and accessible names automatically. A button receives focus and activates with keyboard keys; a clickable div requires extra work and often fails. Do not remove focus indicators without providing an equally clear replacement.

Images conveying information need meaningful alternative text. Decorative images can have empty alt text. Form labels and instructions should be visible; headings communicate hierarchy. Use a status region for important dynamically updated information, and avoid using colour as the only indicator of success or error. ARIA supplements native semantics when necessary; it is not a replacement for choosing the correct element.

An accessibility check combines automated tools with manual testing. Move through a page with Tab and Shift+Tab, activate buttons with keyboard controls, zoom the page, verify text contrast and check the accessible names in browser tools. Passing an automated audit alone does not prove accessibility. Compare the example's keyboard-focus style and status text by clicking or using the keyboard.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Learning progress</h1><button id="complete">Mark demo complete</button><p id="message" role="status">Status: not complete</p><a href="#message">Read current status</a></main>
```

```css
button { padding:.7rem; } :focus-visible { outline:3px solid #006e75; outline-offset:3px; } #message { font-weight:bold; }
```

```javascript
document.querySelector("#complete").addEventListener("click",()=>{document.querySelector("#message").textContent="Status: complete (demo only)";});
```

### Independent laboratory

Audit and improve a small course progress interface. Test keyboard focus, accessible names, text contrast and status messages.

- [ ] Use native links/buttons and visible focus.
- [ ] Provide a text-based status, not colour alone.
- [ ] Test Tab order, zoom and accessible names.
- [ ] Document two problems found and the fixes.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility)

[Original BIH roadmap level](../html/Level%204%20%E2%80%94%20HTML%20Accessibility.md)

## H05 — HTML for SEO

**Outcome:** Create descriptive metadata, crawlable internal links and a clear page hierarchy.

Search engine optimisation (SEO) helps discovery and interpretation, but cannot guarantee rankings. A unique descriptive title in the head summarises the page. A meta description may be used for snippets, although search engines may choose other text. Use a useful heading and readable main content with relevant terms naturally. Repeating keywords does not create useful educational content.

Internal links made with real anchors and descriptive labels are easy to follow. Meaningful URLs and consistent navigation help users and crawlers. A canonical URL identifies the preferred version when pages have duplicates; it is not a substitute for correct redirects or unique content. A robots directive such as noindex should be chosen intentionally for pages not intended for search. Do not use robots.txt as a security control for private material.

For a public BIH HTML lesson, write a concise title describing the learning goal, a description summarising what learners practise and a link to the next lesson. Preview the visible content here; document head metadata belongs to the independent file outside the sandbox's provided shell. Check that headings, link labels and descriptions match the page itself.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>HTML forms: accessible data collection</h1><p>Practise labels, input types and validation.</p><nav aria-label="Related lessons"><ul><li><a href="#exercise">Form practice exercise</a></li></ul></nav><h2 id="exercise">Exercise</h2><p>Associate each control with a visible label.</p></main>
```

```css
main { max-width: 35rem; } h1 { line-height: 1.2; }
```

### Independent laboratory

Prepare an SEO-ready fictional public lesson page, with a real document head and useful internal navigation. Include a proposed title and description in your evidence.

- [ ] Use a unique, accurate title and description.
- [ ] Use informative headings and link text.
- [ ] Explain when canonical and noindex are appropriate.
- [ ] Show that public learning notes are distinct from protected assessments.

[Reference reading](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

[Original BIH roadmap level](../html/Level%205%20%E2%80%94%20HTML%20for%20SEO.md)

## H06 — Professional HTML

**Outcome:** Refactor a production-quality document with correct structure, resource handling and review evidence.

Professional HTML prioritises clear semantics, predictable behaviour and maintainability. Repeated interface patterns should follow consistent markup; indentation and descriptive names make reviews easier. Keep presentation and behaviour separate in external stylesheets and scripts where appropriate. Defer scripts that depend on parsed markup rather than blocking initial page parsing.

Responsive images can use srcset and sizes when multiple image widths are available; dimensions help the browser reserve space. Use lazy loading for suitable below-the-fold images, not essential first content without measuring. Avoid unnecessary nested containers and duplicate ids. Be careful with third-party embeds because they affect performance, privacy and reliability.

A production readiness review checks valid HTML, landmarks, keyboard operation, metadata, resource loading and graceful degradation without JavaScript. Test actual documents in local development and inspect the console. The sandbox below demonstrates a self-contained article with details that opens without JavaScript; the browser supplies the disclosure behaviour. Prefer native functionality when it meets the design.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>BIH project notice</h1><article><h2>Portfolio review</h2><p>Submit a link to an original project and write a short reflection.</p><details><summary>Review requirements</summary><ul><li>Semantic structure</li><li>Accessible controls</li><li>Independent evidence</li></ul></details></article></main>
```

```css
article { border: 1px solid #9aa; border-radius: .6rem; padding: 1rem; } summary { cursor:pointer; font-weight:600; }
```

### Independent laboratory

Refactor your HTML profile or event page into a production-quality mini website and document validation, accessibility and resource-loading checks.

- [ ] Use consistent semantic markup and unique ids.
- [ ] Document a responsive media strategy and fallback.
- [ ] Verify basic navigation without JavaScript.
- [ ] Include a short README and validation evidence.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/HTML)

[Original BIH roadmap level](../html/Level%206%20%E2%80%94%20Professional%20HTML.md)

