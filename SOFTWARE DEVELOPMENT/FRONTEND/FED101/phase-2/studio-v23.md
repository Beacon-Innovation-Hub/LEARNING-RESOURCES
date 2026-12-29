# FED101 2.3 — Interactive lesson sequence

Understand → Visualise → Experiment → Practise → Demonstrate competence. The public models and self-checks are not graded. The existing 22 labs, 88 practice questions and passing standard remain unchanged. CSS previews render actual computed dimensions; JavaScript runs in a network-restricted local sandbox. Git and capstone models are simulations, not submissions.

## How the web works

A URL is like a library catalogue number: the browser uses it to request a particular page. The server replies with files or a status that explains the result.

**Predict:** Which part sends back the requested HTML?

- Browser keyboard
- Web server
- CSS rule

<details><summary>Explanation</summary>

The browser asks; the server sends a response. The browser displays the response.

</details>

Interactive web model runs in the BIH classroom.

**Independent laboratory:** Build a workshop information card with HTML structure, CSS presentation and a JavaScript details button. Explain what happens locally and what would require a server.

## HTML foundations

HTML is the structure of a page. A tag marks a part such as a heading, paragraph, link or image. An attribute adds a detail, such as where a link goes.

**Predict:** If you replace an h1 tag with a p tag, what changes?

- The text becomes a paragraph
- The server changes
- The CSS file is deleted

<details><summary>Explanation</summary>

The element now means a paragraph. The browser also uses its default paragraph styling.

</details>

**Independent laboratory:** Create an independent participant profile and schedule page. Use a complete document shell in your local repository, plus an accessible table and at least two descriptive links.

## Semantic HTML

Think of a page as a building: header is the entrance, nav is the signpost, main is the activity area, and footer contains closing information. Semantic tags name their purpose.

**Predict:** Which element should contain the main lesson content?

- footer
- nav
- main

<details><summary>Explanation</summary>

main marks the central content; nav contains navigation links.

</details>

**Independent laboratory:** Refactor a generic announcements page into semantic landmarks, two independent articles and a related-information area.

## Forms and data collection

A form is a set of questions. A label explains what to type, an input collects it and a browser check can catch missing or badly formatted values.

**Predict:** A required email field contains hello. What should happen?

- It always submits
- The browser flags the email format
- The browser creates an email address

<details><summary>Explanation</summary>

An email input checks basic address shape; real servers still need their own validation.

</details>

**Independent laboratory:** Build a fictional event RSVP form with a name, email, session choice, required consent checkbox and a local confirmation.

## HTML accessibility

Accessible pages work with different ways of reading and interacting. Test a real button with the keyboard; focus tells you where your next key press will act.

**Predict:** What helps someone see which control the Tab key selected?

- A visible focus outline
- A larger server
- A hidden label

<details><summary>Explanation</summary>

A visible focus outline shows where keyboard focus is.

</details>

**Independent laboratory:** Audit and improve a small course progress interface. Test keyboard focus, accessible names, text contrast and status messages.

## HTML for SEO

Imagine a search result as a book listing. A meaningful title tells people what the page is about; a description summarises it. Search engines may choose different result text.

**Predict:** Does a meaningful title guarantee first place in search results?

- Yes
- No, it is only one signal
- Only when it is long

<details><summary>Explanation</summary>

Titles help describe pages but do not guarantee ranking.

</details>

**Independent laboratory:** Prepare an SEO-ready fictional public lesson page, with a real document head and useful internal navigation. Include a proposed title and description in your evidence.

## Professional HTML

A reliable page is like a building with stairs as well as a lift. Essential content and links should still work when optional scripts or resources fail.

**Predict:** What should still work if an optional enhancement fails?

- Only the decorative animation
- Nothing
- Basic content and navigation

<details><summary>Explanation</summary>

Progressive enhancement keeps the basic experience usable.

</details>

**Independent laboratory:** Refactor your HTML profile or event page into a production-quality mini website and document validation, accessibility and resource-loading checks.

## CSS foundations

Imagine a framed picture: content is the picture, padding is the space inside the frame, border is the frame, and margin is the gap outside it.

**Predict:** A 200px content box has 16px padding and 2px border on each side. What is its outer width?

- 200px
- 236px
- 218px

<details><summary>Explanation</summary>

Both sides count: 200 + 2 × 16 + 2 × 2 = 236px.

</details>

### Measure the real box

Move width, padding and border. Switch box-sizing and compare measured widths.

Expected: For a 200px width, 16px padding and 2px border, the border box is 236px with content-box and 200px with border-box.

```html
<article id="demo-target" class="card"><h2>Course card</h2><p>Content area</p></article>
```

```css
:root{--width:200px;--pad:16px;--edge:2px;--sizing:content-box;--fill:#e6e9ff;}
body{font:16px system-ui;margin:18px} .card{background:var(--fill);border:var(--edge) solid #6255a5;padding:var(--pad);width:var(--width);box-sizing:var(--sizing);overflow-wrap:anywhere}
```

### Which selector wins?

Change the two text colours. Add or remove the highlight class in HTML.

Expected: Both selectors match the second card. The more specific two-class selector wins.

```html
<p class="card" id="demo-target">Normal card</p><p class="card highlight">Highlighted card</p>
```

```css
:root{--normal:#334155;--highlight:#166534;}
body{font:18px system-ui;padding:20px}.card{padding:12px;background:#f1f5f9;color:var(--normal)}.card.highlight{color:var(--highlight)}
```

**Independent laboratory:** Style two reusable participant cards and explain the cascade and box model with a before/after experiment.

## Layouts and responsive design

Flexbox is like arranging books on one shelf. Grid is like arranging them in a bookcase with rows and columns. Try a smaller viewport to see items move.

**Predict:** Which tool is usually best for a single horizontal toolbar?

- Flexbox
- A paragraph
- An image

<details><summary>Explanation</summary>

Flexbox arranges items along one main direction.

</details>

### Responsive course grid

Change minimum card width and gap. Switch preview width and watch the actual browser rearrange the cards.

Expected: When available space is too small, cards wrap to another row.

```html
<main><h2>Courses</h2><div id="demo-target" class="grid"><article>HTML</article><article>CSS</article><article>JavaScript</article><article>Git</article></div></main>
```

```css
:root{--min:130px;--gap:12px;}
body{font:16px system-ui;margin:14px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,var(--min)),1fr));gap:var(--gap)}article{border:1px solid #94a3b8;padding:12px;background:#e0f2fe;border-radius:5px}
```

### Arrange a toolbar

Change alignment and gap. Compare the toolbar at 320px and 768px.

Expected: Flexbox aligns items along one dimension and wraps when necessary.

```html
<nav id="demo-target"><a href="#courses">Courses</a><a href="#help">Help</a><a href="#profile">Profile</a></nav><p id="courses">Course list</p>
```

```css
:root{--align:space-between;--gap:10px;}
body{font:16px system-ui;margin:14px}nav{display:flex;flex-wrap:wrap;justify-content:var(--align);gap:var(--gap);padding:10px;background:#e2e8f0}a{padding:8px;color:#312e81;background:white;border-radius:4px}
```

**Independent laboratory:** Design a responsive learning homepage with navigation, a flexible card layout and a small-screen layout. Record results at 320px and 1024px.

## Interface engineering

A design token is a named value used in many places. Change one shared colour or gap and every component using that value can update.

**Predict:** What happens when two buttons use the same colour variable and you change it?

- Only the first changes
- Both change
- Both disappear

<details><summary>Explanation</summary>

Both buttons read the shared value.

</details>

### Shared design tokens

Change the accent colour and rounding. Both buttons use the same tokens. Tab to a button.

Expected: Tokens update shared design, and focus remains visible.

```html
<main><h2>Learning resources</h2><button id="demo-target" class="btn">Open course</button><button class="btn secondary">Save for later</button></main>
```

```css
:root{--accent:#4f46e5;--radius:8px;--pad:12px;}
body{font:16px system-ui;padding:16px}.btn{font:inherit;background:var(--accent);color:white;border:2px solid var(--accent);border-radius:var(--radius);padding:var(--pad);margin:5px}.secondary{background:white;color:var(--accent)}.btn:focus-visible{outline:3px solid #d97706;outline-offset:3px}
```

### Style component states

Use Tab to focus the enabled button. Compare it with the disabled button.

Expected: A disabled button is unavailable; focus is visible on the enabled control.

```html
<button id="demo-target" class="btn">Available</button><button class="btn" disabled>Unavailable</button>
```

```css
:root{--accent:#2563eb;--focus:#b45309;}
body{font:16px system-ui;padding:20px}.btn{margin:8px;font:inherit;border:2px solid var(--accent);background:var(--accent);color:white;padding:12px;border-radius:6px}.btn:focus-visible{outline:3px solid var(--focus);outline-offset:4px}.btn:disabled{background:#e2e8f0;color:#475569;border-color:#94a3b8}
```

**Independent laboratory:** Create a reusable course card, button pair and registration field using design tokens. Show default, hover, focus and disabled states.

## Advanced and professional CSS

Add helpful effects without making them essential. A motion-sensitive user should still be able to read and use a page with animation turned off.

**Predict:** If a CSS enhancement is unsupported, what should happen?

- The page should remain usable
- All content should disappear
- The user must switch browser

<details><summary>Explanation</summary>

Start with a working layout and add optional improvements.

</details>

### Fluid text with clamp

Change the maximum font size and preview width. Watch the heading grow only within its bounds.

Expected: clamp keeps the font between 18px and the chosen maximum.

```html
<h1 id="demo-target">Responsive text</h1><p>Resize the preview to compare the heading.</p>
```

```css
:root{--max:40px;--fluid:6vw;}
body{font:16px system-ui;padding:14px}h1{font-size:clamp(18px,var(--fluid),var(--max));line-height:1.2;overflow-wrap:anywhere}
```

### Motion with a fallback

Set motion duration to zero, then focus or hover over the button. Text remains available.

Expected: Motion gives optional feedback; reduced-motion preferences override the transition.

```html
<button class="motion" id="demo-target">Open resource</button><p>Essential instructions remain visible.</p>
```

```css
:root{--duration:300ms;--lift:4px;}
body{font:16px system-ui;padding:20px}.motion{font:inherit;padding:12px;border:2px solid #4f46e5;background:#ede9fe;border-radius:6px;transition:transform var(--duration)}.motion:hover,.motion:focus-visible{transform:translateY(calc(-1 * var(--lift)))}.motion:focus-visible{outline:3px solid #b45309}@media(prefers-reduced-motion:reduce){.motion{transition:none;transform:none}}
```

**Independent laboratory:** Conduct a CSS technical audit and implement fluid typography, an enhancement with fallback, and a reduced-motion rule.

## Junior front-end CSS readiness

Start with a real design requirement, such as a readable course directory on a phone. Test a long title, keyboard focus and both small and large screens.

**Predict:** Why test a very long course title?

- To make text larger
- To check whether the layout breaks
- To remove keyboard navigation

<details><summary>Explanation</summary>

Real content can be long. The layout should wrap rather than clip it.

</details>

### Stress-test the design

Switch to 320px. Change card minimum width, spacing and long text in the HTML.

Expected: Words wrap and cards stack; navigation remains usable.

```html
<header><strong>BIH Learning</strong><nav><a href="#courses">Courses</a> <a href="#help">Help</a></nav></header><h2 id="courses">Course catalogue</h2><section id="demo-target"><article>HTML foundations for a learner with a very long course name</article><article>JavaScript</article></section><p id="help">Help</p>
```

```css
:root{--gap:12px;--min:180px;}
*{box-sizing:border-box}body{font:16px system-ui;margin:12px}header{display:flex;flex-wrap:wrap;justify-content:space-between;gap:var(--gap)}a{color:#312e81}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,var(--min)),1fr));gap:var(--gap)}article{padding:var(--gap);border:1px solid #94a3b8;overflow-wrap:anywhere;border-radius:6px;background:#f1f5f9}
```

### Review a design requirement

Change contrast and spacing; check keyboard focus and long labels.

Expected: A reusable control should survive long labels and narrow screens.

```html
<a href="#next" id="demo-target" class="action">Continue to the next learning activity with a long name</a><p id="next">Next activity</p>
```

```css
:root{--bg:#4338ca;--fg:#ffffff;--pad:12px;}
*{box-sizing:border-box}body{font:16px system-ui;padding:16px}.action{display:inline-block;max-width:100%;padding:var(--pad);background:var(--bg);color:var(--fg);border-radius:6px;overflow-wrap:anywhere}.action:focus-visible{outline:3px solid #d97706;outline-offset:4px}
```

**Independent laboratory:** Build a small original BIH-style learning site with Home, Courses and Contact sections (fictional content). Provide a repository and testing evidence.

## JavaScript foundations

A variable is a named container for a value. An if statement is a decision: if the condition is true, take one action; otherwise take another.

**Predict:** What type is the value returned by an input field before conversion?

- A string
- Always a number
- Always a boolean

<details><summary>Explanation</summary>

Input values are strings. Convert them when you need arithmetic.

</details>

### Calculate with input

Change the session count then click Calculate. Inspect raw and converted values in the trace.

Expected: The raw value is text; valid whole numbers produce a fee. Invalid or empty input returns a message.

```html
<h2>Workshop fee</h2><label for="qty">Sessions</label> <input id="qty" type="number" value="3" min="0" max="20"><button id="go">Calculate</button><p id="out" role="status"></p>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const input = document.querySelector("#qty");
document.querySelector("#go").addEventListener("click", () => {
  const raw = input.value;
  const n = Number(raw);
  trace("raw input", raw);
  trace("number", n);
  if (!raw.trim() || !Number.isInteger(n) || n < 0 || n > 20) {
    document.querySelector("#out").textContent = "Enter 0–20 whole sessions.";
    return;
  }
  const fee = n * 50;
  trace("fee", fee);
  document.querySelector("#out").textContent = "Fee: R" + fee;
});
```

### String versus number

Change the values at the top. Run the program and compare addition before and after conversion.

Expected: "2" + "3" produces "23"; Number converts both before adding.

```html
<h2>Two results</h2><pre id="out"></pre>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const a = "2";
const b = "3";
const joined = a + b;
const sum = Number(a) + Number(b);
trace("joined", joined);
trace("sum", sum);
console.log("Text:", joined, "Number:", sum);
document.querySelector("#out").textContent = "Text: " + joined + "\nNumber: " + sum;
```

**Independent laboratory:** Create a fictional grade or fee calculator that validates numeric input and explains the result.

## Programming logic and data

An array is an ordered list, an object is a record with named fields, and a function is a reusable set of instructions.

**Predict:** What is the first index of a JavaScript array?

- 1
- -1
- 0

<details><summary>Explanation</summary>

JavaScript starts array indexes at zero.

</details>

### Filter records

Change a course seat count. Run and inspect which records remain in the resulting array.

Expected: Only courses with positive seats appear. The original array remains unchanged.

```html
<h2>Available courses</h2><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const courses = [{title:"HTML", seats:3}, {title:"CSS", seats:0}, {title:"JS", seats:2}];
const available = courses.filter(course => course.seats > 0);
trace("original", courses);
trace("available", available);
for (const course of available) {
  const li = document.createElement("li");
  li.textContent = course.title + ": " + course.seats;
  document.querySelector("#list").append(li);
}
```

### Reuse a function

Change the list of numbers. Run and inspect the returned sum, including an empty array.

Expected: A reusable function can calculate totals for different arrays without changing them.

```html
<h2>Seat totals</h2><pre id="out"></pre>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
function total(values) {
  let sum = 0;
  for (const value of values) { sum += value; }
  return sum;
}
const first = [3, 0, 2];
const second = [];
trace("first total", total(first));
trace("second total", total(second));
document.querySelector("#out").textContent = total(first) + ", " + total(second);
```

**Independent laboratory:** Process an array of fictional course records to find available courses, total seats and the highest attendance. Handle an empty list.

## DOM and browser JavaScript

The browser turns HTML into a document tree (DOM). JavaScript finds an element in that tree and changes it when an event, such as a click, occurs.

**Predict:** Which is safer for plain user text?

- textContent
- innerHTML with unknown markup
- eval

<details><summary>Explanation</summary>

textContent inserts literal text, not executable or interpreted markup.

</details>

### Click and update the DOM

Click Add with different task names, including angle brackets. Trace the new element text.

Expected: Each event creates a new list item. Plain text is displayed literally.

```html
<h2>My tasks</h2><label for="task">Task</label><input id="task"><button id="add">Add</button><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const input = document.querySelector("#task");
document.querySelector("#add").addEventListener("click", () => {
  const text = input.value.trim();
  if (!text) return;
  const li = document.createElement("li");
  li.textContent = text;
  document.querySelector("#list").append(li);
  trace("new item", text);
  input.value = "";
});
```

### Toggle an interface state

Click the button twice. Observe the hidden state and the text that changes.

Expected: The event updates one state value and the displayed section.

```html
<h2>Course details</h2><button id="toggle" aria-expanded="false" aria-controls="details">Show details</button><p id="details" hidden>Starts Monday.</p>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
let open = false;
const button = document.querySelector("#toggle");
button.addEventListener("click", () => {
  open = !open;
  trace("open", open);
  document.querySelector("#details").hidden = !open;
  button.textContent = open ? "Hide details" : "Show details";
  button.setAttribute("aria-expanded", String(open));
});
```

**Independent laboratory:** Build a task list that supports adding and removing entries, a helpful empty state and safe rendering of arbitrary text.

## Modern JavaScript (ES6+)

Destructuring takes named values out of a record. Spread copies the top level of an object, but nested objects may still be shared.

**Predict:** Does copying an object using spread also copy every nested object independently?

- Always
- No, it is a shallow copy
- Only for strings

<details><summary>Explanation</summary>

Nested references remain shared unless you copy those nested objects as well.

</details>

### Read and update an object

Change the number of seats and run. Compare the original and copied record.

Expected: Spread creates a new top-level object; the original seat value is unchanged.

```html
<h2>Course update</h2><pre id="out"></pre>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const course = {title:"HTML", seats:4};
const {title, seats} = course;
const updated = {...course, seats:seats+1};
trace("original", course);
trace("updated", updated);
document.querySelector("#out").textContent = title + ": " + seats + " → " + updated.seats;
```

### See a shared nested reference

Change the copy line to copy details as well. Run and inspect the original room.

Expected: A shallow copy still shares details. Copy the nested object to keep it independent.

```html
<h2>Nested object</h2><pre id="out"></pre>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const original = {title:"HTML", details:{room:"A"}};
const copied = {...original};
copied.details.room = "B";
trace("original room", original.details.room);
trace("copied room", copied.details.room);
document.querySelector("#out").textContent = "Original: " + original.details.room + ", copy: " + copied.details.room;
```

**Independent laboratory:** Refactor course catalogue logic using destructuring, template literals, array transformations and a non-mutating update. Explain how you would split it into modules.

## Asynchronous JavaScript and APIs

A promise is like an order receipt: the result will arrive later, or the service will fail. Show waiting, success, no results and failure clearly.

**Predict:** Can a successful request return an empty list?

- Yes
- No
- Only when the server crashes

<details><summary>Explanation</summary>

An empty result is different from a network or service error.

</details>

### Four request states

Choose success, empty or error. Click Load. Watch the waiting message, result and trace.

Expected: Loading is followed by success, empty results or an error message; the button becomes available again.

```html
<h2>Course service</h2><label for="mode">Response</label> <select id="mode"><option value="success">Success</option><option value="empty">Empty list</option><option value="error">Error</option></select> <button id="load">Load courses</button><p id="status" role="status"></p><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
function mock(mode) {
  return new Promise((resolve, reject) => setTimeout(() => {
    if (mode === "error") reject(new Error("Service unavailable"));
    else resolve(mode === "empty" ? [] : ["HTML", "CSS"]);
  }, 450));
}
const load = document.querySelector("#load");
const status = document.querySelector("#status");
const list = document.querySelector("#list");
load.addEventListener("click", async () => {
  const mode = document.querySelector("#mode").value;
  load.disabled = true;
  list.replaceChildren();
  status.textContent = "Loading…";
  trace("state", "loading");
  try {
    const rows = await mock(mode);
    trace("records", rows);
    for (const title of rows) {
      const li = document.createElement("li");
      li.textContent = title;
      list.append(li);
    }
    status.textContent = rows.length ? "Loaded" : "No courses found";
  } catch (error) {
    status.textContent = "Unable to load. Try again.";
    console.error(error.message);
  } finally {
    load.disabled = false;
    trace("state", status.textContent);
  }
});
```

### Check a response before reading data

Choose a status and click Check. This is a local response model, not an internet call.

Expected: A 200-like response has ok=true; 404 and 500 must be handled explicitly.

```html
<h2>HTTP response model</h2><label for="status-code">Status</label><select id="status-code"><option>200</option><option>404</option><option>500</option></select><button id="check">Check</button><p id="out"></p>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
document.querySelector("#check").addEventListener("click", () => {
  const status = Number(document.querySelector("#status-code").value);
  const response = {status, ok: status >= 200 && status < 300};
  trace("response", response);
  document.querySelector("#out").textContent = response.ok ? "Read data" : "Handle HTTP error";
});
```

**Independent laboratory:** Create a course search or weather-style interface using a local mock service for success, empty results and failure. Describe the real fetch/JSON contract and safe handling of errors.

## Advanced JavaScript

A closure is a function that remembers variables where it was created. The event loop lets queued work run after the current work finishes.

**Predict:** After synchronous code, which usually runs first: a queued promise reaction or a queued timer?

- Timer
- Both at once
- Promise reaction

<details><summary>Explanation</summary>

The microtask queue is drained before the next timer task.

</details>

### Trace the event loop

Click Trace and predict the order. Inspect the console and page output.

Expected: Synchronous A/B run first, then promise C, then timer D.

```html
<h2>Execution order</h2><button id="run">Trace</button><pre id="out"></pre>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const out = document.querySelector("#out");
function show(message) { console.log(message); out.textContent += message + "\n"; }
document.querySelector("#run").addEventListener("click", () => {
  out.textContent = "";
  show("A: synchronous");
  setTimeout(() => show("D: timer"), 0);
  Promise.resolve().then(() => show("C: promise"));
  show("B: synchronous");
});
```

### Independent closures

Click each counter several times. Compare count A and count B in the trace.

Expected: Each closure keeps its own count.

```html
<h2>Two counters</h2><button id="a">Counter A</button> <button id="b">Counter B</button><p id="out"></p>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
function counter() {
  let count = 0;
  return () => ++count;
}
const a = counter(), b = counter();
for (const [id, next] of [["a",a],["b",b]]) {
  document.querySelector("#"+id).addEventListener("click", () => {
    const value = next();
    trace(id, value);
    document.querySelector("#out").textContent = id + ": " + value;
  });
}
```

**Independent laboratory:** Create two independent closure-based counters and an event-loop trace showing synchronous, promise and timer callbacks.

## Professional JavaScript

A test compares what code actually returns with what you expect. Test the usual input, the edge of the allowed range and an invalid value.

**Predict:** A test fails after a change. What is the best first step?

- Delete it
- Inspect the expected and actual results
- Ignore all errors

<details><summary>Explanation</summary>

Use the failure to locate the problem.

</details>

### Run and interpret tests

Run tests. Change the percentage function so one case fails; fix it and rerun.

Expected: Each assertion reports PASS or FAIL with its expected and actual value.

```html
<h2>Test results</h2><button id="run">Run tests</button><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
function percentage(part,total) {
  return Number.isFinite(part) && Number.isFinite(total) && total > 0 && part >= 0 && part <= total ? part / total * 100 : null;
}
const cases = [[5,10,50],[0,10,0],[10,10,100],[5,0,null]];
document.querySelector("#run").addEventListener("click", () => {
  const list = document.querySelector("#list");
  list.replaceChildren();
  for (const [part,total,expected] of cases) {
    const actual = percentage(part,total);
    const result = {part,total,expected,actual};
    trace("case", result);
    const li = document.createElement("li");
    li.textContent = (actual === expected ? "PASS" : "FAIL") + ": " + part + "/" + total + " expected " + expected + ", actual " + actual;
    list.append(li);
  }
});
```

### Debug one failure

Run the example. Change the condition so the zero-stock case passes.

Expected: The trace shows expected and actual values, helping you locate the bug.

```html
<h2>Availability test</h2><p id="out"></p>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
function available(seats) { return seats >= 0; }
const expected = false;
const actual = available(0);
trace("expected", expected);
trace("actual", actual);
document.querySelector("#out").textContent = actual === expected ? "PASS" : "FAIL: zero seats should not be available";
```

**Independent laboratory:** Write a testable function for a learning interface, at least six tests including edge cases, and a short debugging report. Explain dependency and input-security choices.

## Real-world JavaScript projects

Keep original data separate from the selected filters and displayed results. Render a new result list whenever state changes.

**Predict:** When a search finds no matches, what should you do with the original data?

- Keep it unchanged
- Delete it
- Replace it with an error

<details><summary>Explanation</summary>

Filtering changes only the visible result, not the original collection.

</details>

### Search a course directory

Type a query with matches, then a query with no matches. Inspect selected state and results.

Expected: The visible results change without deleting the original data.

```html
<h2>Courses</h2><label for="search">Search</label><input id="search" type="search"><p id="count" role="status"></p><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const data = ["HTML Essentials","CSS Grid","JavaScript APIs","CSS Accessibility"];
const input = document.querySelector("#search"), list = document.querySelector("#list");
function render() {
  const query = input.value.trim().toLowerCase();
  const matches = data.filter(title => title.toLowerCase().includes(query));
  list.replaceChildren();
  for (const title of matches) {
    const li = document.createElement("li"); li.textContent = title; list.append(li);
  }
  document.querySelector("#count").textContent = matches.length ? matches.length + " course(s)" : "No matching courses";
  trace("filter", {query, count:matches.length, total:data.length});
}
input.addEventListener("input",render);
render();
```

### Filter by category

Choose a category and compare counts, including one with no available records.

Expected: The app renders a clear empty state without changing its dataset.

```html
<h2>Course catalogue</h2><label for="category">Category</label><select id="category"><option>All</option><option>Web</option><option>Data</option><option>Design</option></select><p id="out"></p><ul id="list"></ul>
```

```css
body{font:16px system-ui;padding:12px} button,input,select{font:inherit;padding:6px} pre{white-space:pre-wrap}
```

```javascript
const data=[{name:"HTML",category:"Web"},{name:"Python",category:"Data"},{name:"CSS",category:"Web"}];
const category=document.querySelector("#category"), list=document.querySelector("#list");
function render(){
  const selected=category.value;
  const results=data.filter(row=>selected==="All" || row.category===selected);
  trace("state",{selected,results});
  list.replaceChildren(...results.map(row=>{const li=document.createElement("li");li.textContent=row.name;return li;}));
  document.querySelector("#out").textContent=results.length ? results.length+" available" : "No results";
}
category.addEventListener("change",render);render();
```

**Independent laboratory:** Build an original interactive course directory, task app or mini dashboard. Include two meaningful interactions and test both ordinary and exceptional states.

## Git and professional workflow

Git records snapshots. Edit a file in the working tree, choose changes with git add, then create a commit with a message. A branch lets you work separately before review.

**Predict:** You ran git add. Has Git made a commit?

- Yes
- No; the changes are staged
- Only if the file is HTML

<details><summary>Explanation</summary>

Staging prepares a snapshot; git commit creates the snapshot.

</details>

Interactive git model runs in the BIH classroom.

**Independent laboratory:** Create a GitHub repository for a prior lab, with separate semantic, responsive and test commits. Open a reviewable feature PR and attach its link and a README.

## Integrated front-end capstone

Build a small original project that solves a real problem. Plan what success looks like, implement it, test it, then explain or change your work without relying on someone else.

**Predict:** Which evidence best shows independent competence?

- A screenshot only
- A copied project
- Working original code, tests and an independent explanation

<details><summary>Explanation</summary>

Implementation, testing and technical defence all matter.

</details>

Interactive capstone model runs in the BIH classroom.

**Independent laboratory:** Build an original multi-section application, with at least two useful interactions, responsive layout, an offline/mock data source and documented tests. Provide a source repository and live technical defence.

