# HTML

[Simple English lesson index](clarity.md)

## HTML foundations

HTML uses tags to describe the parts of a webpage. The browser turns those elements into a document you can read and navigate.

### Inside a complete HTML document

Compare the head with the visible body.

**Document tree**

- **html** — Root element
  - **head** — Page information
    - **title** — Browser tab title
    - **meta** — Character encoding / viewport
  - **body** — Visible content
    - **main** — Main content
      - **h1** — Welcome
      - **p** — A paragraph

The browser reads head information and displays body content.

### Tags become visible content

Choose the markup pattern to see its page structure.

**Heading and paragraph**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Welcome to BIH | &lt;h1&gt; |
| wide | I am learning HTML. | &lt;p&gt; |

h1 is a heading; p is a paragraph.

**List**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Skills | &lt;h2&gt; |
| full | • HTML   • CSS   • Git | &lt;ul&gt; with three &lt;li&gt; elements |

Each li is a separate item inside ul.

**Table**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Workshop results | &lt;caption&gt; |
| half | Topic | &lt;th&gt; |
| half | Result | &lt;th&gt; |
| half | HTML | &lt;td&gt; |
| half | Pass | &lt;td&gt; |

Use a table for related rows and columns.

### Tags, elements and attributes

Most elements have an opening tag, content and a closing tag. For example, &lt;p&gt;Hello&lt;/p&gt; creates a paragraph. Nest tags in the correct order. An image is a void element: it has no closing tag.

An attribute gives extra information inside the opening tag. href gives a link its destination; src identifies an image; alt describes a meaningful image. Use a unique id to link to one place in the document; a class can be reused.

### Build a complete page

Start a file with &lt;!doctype html&gt;. Inside html, set lang. In head, include the title, UTF-8 charset and viewport metadata. Put visible content inside body.

Use h1 for the main heading, h2 for sections, p for paragraphs, ul/li for lists, and table for data. A data table needs clear headers (th) and a caption where useful. A link takes you somewhere; a button performs an action. Use headings for meaning, not size.

### Key terms

- **Element**: A piece of the document, such as a paragraph.
- **Tag**: Text such as &lt;p&gt; that marks an element.
- **Attribute**: Extra information in the opening tag.
- **Metadata**: Information about the page, usually in head.

### Workplace application

Build a BIH profile with a heading, a skills list and a link to a schedule. Code the full document in HTML Studio, then inspect the tree.

### Self-check

Where does the text in an h1 appear?

<details>
<summary>Show explanation</summary>

Inside body, where it becomes a visible heading.

</details>

---

## Semantic HTML

Semantic HTML names the purpose of a part of a page. Use the element that matches the job, not simply the one that looks right.

### A semantic page at a glance

See the relationship between navigation and content.

**Course listing**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | header | BIH Learning |
| wide | nav | Courses • Events |
| tile | main | Lessons |
| tile | article | Course notice |
| side | aside | Related resources |
| wide | footer | Contact |

The labels show the purpose of each region.

### Same appearance, different meaning

Compare a generic container structure with semantic landmarks.

**Only divs**

- **body** — Page
  - **div** — Website name
  - **div** — Navigation links
  - **div** — Course contents
    - **div** — Notice
  - **div** — Closing information

The layout may look correct, but roles are not clear.

**Semantic HTML**

- **body** — Page
  - **header** — Website name
  - **nav** — Navigation links
  - **main** — Course contents
    - **article** — Notice
  - **footer** — Closing information

Landmarks identify the main regions.

### Choose meaningful sections

header introduces a page or section. nav holds major navigation links. main contains the main content. article is a self-contained item, such as a news post. section groups related content and normally has a heading. aside is related but secondary; footer holds closing information.

A div is a general container, useful when no meaningful element fits. Do not use it for everything. A page normally has one visible main region.

### Structure helps people and tools

Headings describe the order of ideas. CSS controls how big they look. A screen reader can use landmarks and headings to navigate; developers can also understand the document more easily. Search tools can interpret the content, but semantics alone do not guarantee rankings.

Check the landmark and heading outline in browser tools. Two pages can look identical while their document structures are very different.

### Key terms

- **Semantic element**: An HTML element that describes the content's purpose.
- **Landmark**: A named region that helps users navigate.
- **Hierarchy**: The order of main ideas and subtopics.
- **Container**: An element that groups other elements.

### Workplace application

An events page uses header, nav, main and article for notices. CSS can style them exactly like divs, but their roles are clearer.

### Self-check

Should you use h3 just to make text smaller?

<details>
<summary>Show explanation</summary>

No. Choose a heading level that matches the structure, then use CSS for size.

</details>

---

## Forms and data collection

Forms collect information. A label tells the learner what to enter. Browser validation gives immediate feedback before submission.

### How form parts connect

Trace a labelled input from its label to the data key.

**Email field**

**label** (for=email) → **input** (id=email) → **name** (email) → **Value** (learner@example.test)

for and id connect the label; name identifies the submitted value.

### Validation feedback

Choose an input condition and see the expected feedback.

**Empty**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Email address | Required input |
| error | Empty field | Enter an email address |
| action | Check form | Blocked |

The required field has no value; the form cannot pass.

**Wrong format**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Email address | not-an-email |
| error | Invalid email | Use a valid format |
| action | Check form | Blocked |

The browser rejects an email without the required shape.

**Valid example**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Email address | learner@example.test |
| success | Valid format | Browser check passed |
| action | Check form | Local feedback only |

The native field satisfies the rule; Studio still does not submit.

### Build an accessible form

Use form to group controls. Connect a visible label's for attribute to the input's id. name identifies the value when submitted, while type determines the input behaviour. required means the field must not be empty.

Use fieldset and legend for related controls, such as a group of radio buttons. A placeholder is only a hint. It disappears as you type, so it is not a replacement for a label.

### Check the data

A browser can check whether a required field is empty or whether an email has the expected basic format. The server must still validate the data because browser checks can be bypassed.

GET adds encoded values to the URL and suits non-sensitive searches. POST sends values in the request body and suits changes such as registrations. Neither method alone makes data secure. Use fictional data in the local Studio; it never sends a real submission.

### Key terms

- **Label**: Text connected to a form control.
- **Input type**: An attribute that influences how a field behaves.
- **Validation**: Checking whether values satisfy rules.
- **GET / POST**: HTTP methods for requests.

### Workplace application

Make a workshop form with an email field and a consent checkbox. Try an empty address, an invalid address and a fictional valid one.

### Self-check

Why must a real server validate form data again?

<details>
<summary>Show explanation</summary>

A client can bypass browser checks, so the server must verify the request itself.

</details>

---

## HTML accessibility

Accessibility means people with different abilities can read and use your website, including people who use a keyboard or screen reader.

### Keyboard focus moves through a page

Follow the order a learner reaches controls using Tab.

**Logical focus order**

**1 · Link** (Course details) → **2 · Input** (Email address) → **3 · Checkbox** (Consent) → **4 · Button** (Continue)

Every item has a clear name and a visible focus style.

### Repair the form

Compare an inaccessible control with a labelled native control.

**Before**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Email? | Placeholder only |
| error | Missing visible label | Unclear accessible name |
| tile | div: Go | Not a native button |

A placeholder disappears; a generic clickable element may not work with a keyboard.

**After**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Email address | Visible label |
| success | learner@example.test | Named input |
| action | Continue | Native button |

A visible label and button provide a clearer, keyboard-friendly interface.

### Use native, meaningful controls

A real button already supports focus and keyboard activation. A clickable div may require extra work and be difficult to use. Keep a visible focus indicator. Use clear link text and visible form labels.

Give informative images short alt text that explains their purpose. Decorative images can use alt="". Use headings in a meaningful order. If content changes, important feedback can be announced using an appropriate status region. ARIA adds information where native HTML is not enough.

### Test with real usage

Move forward with Tab and backward with Shift+Tab. Activate a button using the keyboard. Zoom, check colour contrast and inspect accessible names. Do not depend on colour alone to signal an error; add clear words.

Automated checks can detect some issues, but passing a checklist does not prove everyone can use the page. Combine automatic observations with manual tests.

### Key terms

- **Accessible name**: A control's name, used by assistive technology.
- **Focus**: The control currently ready for keyboard input.
- **Alternative text**: Text explaining an informative image.
- **ARIA**: Attributes that help communicate accessibility information when needed.

### Workplace application

A registration form with a visible email label and a native Submit button can be completed without touching the mouse.

### Self-check

Why is a red border alone not a good error message?

<details>
<summary>Show explanation</summary>

Some users cannot distinguish its colour. Provide clear text explaining the error.

</details>

---

## HTML for SEO

SEO helps people and search engines discover useful pages. Clear titles, descriptions, headings and links help explain what your page offers.

### From HTML head to discovery

See which page information can help interpretation.

**Metadata and content**

**title** (HTML Forms \| BIH Learning) → **description** (Practise labels and validation) → **h1 + links** (Clear visible content) → **Search result** (Possible snippet)

A search engine may generate its own result using the page information.

### Compare two illustrative results

Switch between vague and descriptive page information.

**Vague**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | BIH Learning | learn.example.test |
| full | Welcome | A generic title and description |

A visitor cannot tell which lesson the result describes.

**Descriptive**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | HTML Forms \| BIH Learning | learn.example.test / html-forms |
| full | Practise labelled form fields and browser validation. | Illustrative search snippet |

The title and description explain what the learner will practise. Ranking is not guaranteed.

### Write meaningful page information

Put a short, unique title in head. A meta description summarises the content. Search engines may use it in a result snippet, but they can choose different text. Use headings and natural, useful words in body rather than repeating keywords.

Make real internal links with anchors and descriptive link labels. This helps both visitors and crawlers follow the site.

### Handle duplicates and privacy correctly

A canonical URL identifies the preferred version when similar pages exist. It does not replace a correct redirect or unique content. noindex asks supported search engines not to index a page.

Robots directives are not access control. Protect private learning materials with login and server permissions. A good title and useful content help interpretation; they cannot promise a particular ranking.

### Key terms

- **SEO**: Search engine optimisation: helping search engines discover and interpret pages.
- **Title**: The page name in metadata and the browser tab.
- **Snippet**: A short preview of a search result.
- **Canonical**: The preferred URL for a page with duplicate versions.

### Workplace application

Write a title such as HTML Forms \| BIH Learning and a description that tells learners they will practise labels, inputs and validation.

### Self-check

Does noindex stop an unauthorised person opening a private page?

<details>
<summary>Show explanation</summary>

No. Indexing instructions are not security. Enforce access on the server.

</details>

---

## Professional HTML

Professional HTML is understandable, valid and reliable. Build a good basic document first, then add improvements that help users.

### The document loading sequence

Follow basic content and deferred behaviour.

**Progressive loading**

**HTML** (Parse document) → **CSS** (Apply styles) → **DOM** (Ready for interaction) → **Deferred script** (Enhance behaviour)

HTML provides content; CSS styles it; a suitable deferred script runs after parsing.

### Design for failure

Compare a native disclosure when scripts are unavailable or available.

**Script unavailable**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course FAQ | Main content |
| action | ▸ Requirements | Native disclosure |
| full | Content available | No script-dependent action |

Native details/summary still supports opening the answer.

**Script available**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course FAQ | Main content |
| action | ▾ Requirements | Native disclosure |
| success | Bring a laptop | Answer visible |

Optional feedback enhances the same content; core behaviour is unchanged.

### Use clear and reusable markup

Use consistent structure, descriptive names and indentation. Put reusable styles and behaviour in separate CSS and JavaScript files where appropriate. defer lets a suitable script run after HTML is parsed rather than blocking parsing.

Use responsive images with srcset and sizes when several widths exist. Image dimensions help reserve space; lazy loading can help suitable below-the-fold images. Measure before changing important first-screen images. Third-party embeds can add delays or privacy risks.

### Test before publishing

Review structure, unique ids, headings, keyboard access, metadata and resource loading. Check the browser console and use a validator. Avoid unnecessary nesting.

Prefer native behaviour when it meets your need. For example, details and summary open and close even without a custom script. The core page should still work when extra JavaScript or styling fails. Document limitations and review evidence.

### Key terms

- **Progressive enhancement**: Build a working basic experience, then add supported improvements.
- **defer**: A script attribute that delays execution until parsing is complete.
- **Responsive image**: An image with choices suited to available display sizes.
- **Validator**: A tool that checks document markup against rules.

### Workplace application

A course FAQ uses details and summary so the learner can open answers even when optional JavaScript fails.

### Self-check

What should happen when an optional script fails?

<details>
<summary>Show explanation</summary>

The core content and essential native controls should remain usable where possible.

</details>

---

