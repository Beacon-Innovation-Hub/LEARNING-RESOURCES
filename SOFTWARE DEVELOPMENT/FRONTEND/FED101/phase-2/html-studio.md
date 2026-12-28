# FED101 HTML Studio — practice-first teaching edition 2.1.0 RC1

Start each HTML lesson inside the live HTML Studio on BIH Learning. Type HTML and inspect the rendered page, document tree, heading and landmark map, form controls, accessibility observations, metadata and readiness information. Preview width controls simulate narrow and wider viewports; external resources, scripts and real submissions are disabled in this HTML-only mode. Use the separately isolated Run preview editor for CSS and JavaScript activities. No official marks are awarded. The original six HTML lab briefs and assessment identity are unchanged.

The built-in `src="demo-image"` alias supplies an offline workshop illustration in the studio only. Replace it with an appropriate local image file for an independent project. The visual checks are educational observations, not a full validator, accessibility audit or SEO prediction.

All starters below also work as local HTML documents, apart from the demo-image alias and deliberately fictional resource paths. Do not enter personal data.

## H01
Type actual HTML tags, see the browser render them, and trace elements in the live DOM tree.

### 1. Build your first webpage
**Goal:** Connect tags to visual output.
**Try it:** Change the heading and paragraph. Add a second heading using the tag tool. Select a node in the DOM tree to highlight the corresponding element.
**Observe:** The browser changes without a reload; the new heading appears in the tree.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My first webpage</title>
</head>
<body>
  <main>
    <h1>Hello, BIH!</h1>
    <p>I am learning HTML.</p>
  </main>
</body>
</html>
```

### 2. Links, images and lists
**Goal:** Create a meaningful participant profile.
**Try it:** Change a list item, click the internal link, then remove and restore the image alt attribute. Inspect the accessibility panel.
**Observe:** The link jumps to Skills; the list grows; the image-alternative check responds.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Participant profile</title>
</head>
<body>
  <main>
    <h1>Participant profile</h1>
    <img src="demo-image" alt="Illustration of a coding workshop" width="240" height="120">
    <p><a href="#skills">View skills</a></p>
    <h2 id="skills">Skills</h2>
    <ul>
      <li>HTML</li>
      <li>CSS</li>
    </ul>
  </main>
</body>
</html>
```

### 3. Create a data table
**Goal:** Connect headers, rows and cells.
**Try it:** Add a second table row with day and topic. Remove a header scope and inspect the tree. Restore it before moving on.
**Observe:** The new data row appears underneath Monday. The tree shows table, thead, tbody, tr and cells.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Training schedule</title>
  <style>
    table { border-collapse: collapse; } th, td { border: 1px solid #64748b; padding: .5rem; }
  </style>
</head>
<body>
  <main>
    <h1>Training schedule</h1>
    <table>
      <caption>BIH workshops</caption>
      <thead>
        <tr><th scope="col">Day</th><th scope="col">Topic</th></tr>
      </thead>
      <tbody>
        <tr><td>Monday</td><td>HTML</td></tr>
      </tbody>
    </table>
  </main>
</body>
</html>
```

## H02
Experiment with semantic elements and compare the visible document to its landmark and heading map.

### 1. From divs to landmarks
**Goal:** Observe the difference between appearance and meaning.
**Try it:** Replace the outer divs with header, main and footer. Keep the text unchanged. Compare the structure panel.
**Observe:** The visible words stay the same; the landmark cards change.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>BIH portal</title>
</head>
<body>
  <div><p>BIH Learning</p></div>
  <div><h1>Available courses</h1><p>Study HTML.</p></div>
  <div><p>Contact the team.</p></div>
</body>
</html>
```

### 2. Build a semantic announcement
**Goal:** Choose meaningful content regions.
**Try it:** Add another article with an h2. Change the aside to an article, then compare the map and restore the aside.
**Observe:** The landmark map and heading outline reflect your element choices.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Announcements</title>
</head>
<body>
  <header><p>BIH Learning</p><nav aria-label="Primary"><a href="#events">Events</a></nav></header>
  <main id="events">
    <h1>Announcements</h1>
    <article><h2>New workshop</h2><p>Saturday morning.</p></article>
    <aside><h2>Related events</h2><p>Review session.</p></aside>
  </main>
  <footer><p>Contact the learning team.</p></footer>
</body>
</html>
```

### 3. Action or navigation?
**Goal:** Compare a link and a native button.
**Try it:** Click the link, Tab to the button, and try a native details disclosure. Replace the button with a div and compare accessible control counts.
**Observe:** The link navigates within the preview; the native button can receive keyboard focus. Details opens without JavaScript.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Actions and navigation</title>
</head>
<body>
  <main>
    <h1>Learning actions</h1>
    <a href="#lesson">Read lesson</a>
    <button type="button">Demo action</button>
    <details><summary>Show requirements</summary><p>Bring your laptop.</p></details>
    <h2 id="lesson">Lesson</h2>
    <p>Use appropriate elements.</p>
  </main>
</body>
</html>
```

## H03
Build forms that you can actually type into and test. The preview uses native browser validation, and never submits data.

### 1. Email and required fields
**Goal:** Test real constraint validation.
**Try it:** Click Check form while blank, then enter an invalid and a fictional valid email. Remove required and test again.
**Observe:** The validation result and control inspector show what the browser accepts. Nothing is sent.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Workshop interest</title>
</head>
<body>
  <main>
    <h1>Workshop interest</h1>
    <form>
      <p><label for="mail">Demo email</label><br>
      <input id="mail" name="email" type="email" required></p>
      <button type="submit">Check form</button>
    </form>
  </main>
</body>
</html>
```

### 2. Group choices and consent
**Goal:** Use fieldset, legend, radio buttons and checkboxes.
**Try it:** Try submitting with no selection. Choose Morning and toggle consent. Add an Evening option if needed.
**Observe:** The group requires one radio selection and consent. The local feedback changes with validity.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Event RSVP</title>
</head>
<body>
  <main>
    <h1>Event RSVP</h1>
    <form>
      <fieldset>
        <legend>Session</legend>
        <label><input type="radio" name="session" value="morning" required> Morning</label>
        <label><input type="radio" name="session" value="evening"> Evening</label>
      </fieldset>
      <p><label><input type="checkbox" name="consent" required> Agree to demo terms</label></p>
      <button>Check form</button>
    </form>
  </main>
</body>
</html>
```

### 3. Numeric constraints and labels
**Goal:** Learn min, max, step and accessible labels.
**Try it:** Try 0, 2 and 11. Edit the max value to 20. Remove the label association, then restore it and inspect the checks.
**Observe:** The accepted range changes, and the accessibility inspector reflects the label association.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Training sessions</title>
</head>
<body>
  <main>
    <h1>Training sessions</h1>
    <form>
      <label for="sessions">Number of sessions</label>
      <input id="sessions" name="sessions" type="number" min="1" max="10" step="1" required>
      <button>Check form</button>
    </form>
  </main>
</body>
</html>
```

## H04
Improve accessibility by editing real HTML and comparing names, image alternatives, headings and native controls in the inspector.

### 1. Repair an unlabeled form
**Goal:** Associate meaningful labels with inputs.
**Try it:** Add a label with for="learner". Replace the placeholder-only approach. Inspect missing labels before and after.
**Observe:** The input becomes named; the basic missing-label observation disappears.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Join a course</title>
</head>
<body>
  <main>
    <h1>Join a course</h1>
    <form>
      <input id="learner" name="learner" placeholder="Your name" required>
      <button>Check form</button>
    </form>
  </main>
</body>
</html>
```

### 2. Image alternatives and headings
**Goal:** Observe the information that markup provides.
**Try it:** Add an appropriate alt value to the image, change h3 to h2, and inspect the accessibility and heading map.
**Observe:** The inspector reports an image alternative and changes the heading sequence.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Workshop notice</title>
</head>
<body>
  <main>
    <h1>Workshop notice</h1>
    <img src="demo-image" width="240" height="120">
    <h3>Schedule</h3>
    <p>Saturday morning.</p>
  </main>
</body>
</html>
```

### 3. Native keyboard interaction
**Goal:** Compare keyboard-operable controls.
**Try it:** Tab into the preview and use Enter or Space on the disclosure. Add a meaningful label if changing a control to an icon, and keep feedback as text.
**Observe:** The native disclosure opens and closes; keyboard focus is visible. The status region exists without requiring colour.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Progress review</title>
  <style>
    :focus-visible { outline: 3px solid #006e75; outline-offset: 3px; }
  </style>
</head>
<body>
  <main>
    <h1>Progress review</h1>
    <button type="button">Save preference</button>
    <details><summary>View progress</summary><p role="status">Status: ready.</p></details>
    <a href="#feedback">Read feedback</a>
    <p id="feedback">Review pending.</p>
  </main>
</body>
</html>
```

## H05
Edit the document head and see a live browser-tab title, illustrative search snippet, heading outline and canonical information.

### 1. Metadata to search snippet
**Goal:** Compare visible body content to head metadata.
**Try it:** Replace the title and description inside head. Change the H1 separately and compare the snippet and heading map.
**Observe:** The tab title and example search snippet update immediately without changing the heading automatically.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>HTML Forms | BIH Learning</title>
  <meta name="description" content="Practise labels, input types and browser validation.">
</head>
<body>
  <main>
    <h1>HTML forms and validation</h1>
    <p>Practise accessible labels and inputs.</p>
    <h2 id="practice">Practice exercise</h2>
    <p>Build a fictional form.</p>
  </main>
</body>
</html>
```

### 2. Internal links and canonical
**Goal:** Explore duplicate-page guidance.
**Try it:** Add a descriptive link to #practice. Edit the canonical URL. Inspect the metadata and click the link in the preview.
**Observe:** The fragment navigates locally, and the canonical value changes in the inspector. Canonical is a hint, not a guarantee.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>HTML practice | BIH Learning</title>
  <link rel="canonical" href="https://learn.example.test/html-forms/">
</head>
<body>
  <main>
    <h1>HTML practice</h1>
    <a href="#practice">Form practice exercise</a>
    <h2 id="practice">Practice</h2>
    <p>Associate inputs with labels.</p>
  </main>
</body>
</html>
```

### 3. Preview versus public indexing
**Goal:** Understand robots metadata without mistaking it for security.
**Try it:** Add or remove noindex in the head. Compare the metadata panel and keep the page content unchanged.
**Observe:** The preview metadata indicates the directive; real indexing and private access still depend on deployment and server controls.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Development preview</title>
  <meta name="robots" content="noindex, nofollow">
</head>
<body>
  <main>
    <h1>Preview lesson</h1>
    <p>Not a production learning page.</p>
  </main>
</body>
</html>
```

## H06
Review a real document with native interactions, responsive viewport controls and a live readiness checklist.

### 1. Progressive enhancement
**Goal:** Use a native disclosure without JavaScript.
**Try it:** Open and close the details element. Add another checklist item. Use a narrow preview width and Tab to Summary.
**Observe:** The native interaction remains usable without any learner JavaScript; the preview reflows.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Project review</title>
  <style>
    article { border: 1px solid #9aa; border-radius: .6rem; padding: 1rem; } summary { cursor:pointer; font-weight:600; }
  </style>
</head>
<body>
  <main>
    <article>
      <h1>Project review</h1>
      <details>
        <summary>Evidence checklist</summary>
        <ul><li>Semantic structure</li><li>Accessible controls</li></ul>
      </details>
    </article>
  </main>
</body>
</html>
```

### 2. Responsive media
**Goal:** Test image sizing at different viewport widths.
**Try it:** Switch between fit, 320px and 768px. Remove and restore width/height, and adjust the img CSS. Check the readiness observations.
**Observe:** The image reflows with max-width; dimensions and alt information appear in the inspector.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Responsive article</title>
  <style>
    img { max-width: 100%; height: auto; } main { max-width: 45rem; margin: auto; }
  </style>
</head>
<body>
  <main>
    <h1>Workshop image</h1>
    <img src="demo-image" alt="Workshop illustration" width="480" height="240">
    <p>Use responsive media and inspect layout at several widths.</p>
  </main>
</body>
</html>
```

### 3. Production document review
**Goal:** Identify local resource references and review the document shell.
**Try it:** Inspect references to styles.css and main.js. They are recorded but intentionally not loaded in this HTML-only preview. Add a unique title, alt text and proper heading hierarchy where needed.
**Observe:** The readiness observations change; resource declarations remain visible without external requests.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>BIH project</title>
  <link rel="stylesheet" href="styles.css">
  <script src="main.js" defer></script>
</head>
<body>
  <main>
    <h1>BIH project</h1>
    <img src="demo-image" width="240" height="120">
    <h3>Evidence</h3>
    <p>Review before release.</p>
  </main>
</body>
</html>
```
