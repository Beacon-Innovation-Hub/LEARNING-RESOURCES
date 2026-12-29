# JavaScript and browser APIs

[Simple English lesson index](clarity.md)

## JavaScript foundations

JavaScript stores values, calculates results and makes decisions. Start with a few values and predict what the program will do.

### Input → decision → output

Trace the fee calculation.

**Valid input**

**Input** (3 sessions) → **Convert** (Number('3') = 3) → **Validate** (Whole number, 0–20) → **Calculate** (3 × R50) → **Display** (R150)

Only valid input reaches the calculation.

### Session fee comparison

Change the number of valid sessions and compare fees. R50 per session, scale R200.

**0 sessions**

| Quantity | Value | Scale maximum |
|---|---:|---:|
| Sessions fee (R) | 0 | 200 |
| Maximum in this example (R) | 200 | 200 |

0 × 50 = R0.

**2 sessions**

| Quantity | Value | Scale maximum |
|---|---:|---:|
| Sessions fee (R) | 100 | 200 |
| Maximum in this example (R) | 200 | 200 |

2 × 50 = R100.

**4 sessions**

| Quantity | Value | Scale maximum |
|---|---:|---:|
| Sessions fee (R) | 200 | 200 |
| Maximum in this example (R) | 200 | 200 |

4 × 50 = R200.

### Store and change values

Use const when a variable will not be reassigned; use let when it may change. Numbers, strings and booleans are common types. undefined means no value has been assigned; null is an intentional empty value. Objects hold related properties.

The string '12' is text, not the number 12. Number('12') gives 12, but Number('abc') gives NaN. The + operator can join strings or add numbers. Prefer === to compare values without automatic type conversion.

### Make decisions

An if statement checks a condition. If it is true, run one block; otherwise run the else block. Validate input before calculating.

For a fee calculator, convert text to a number and check whether it is finite, a whole number and within the allowed range. If invalid, show a clear message instead of a meaningless calculation.

### Key terms

- **Variable**: A named binding used to access a value.
- **String**: A piece of text.
- **Boolean**: A value that is true or false.
- **Condition**: A check that decides which branch runs.

### Workplace application

A learner selects 3 sessions at R50 each. Convert 3 to a number, confirm it is valid, and calculate R150.

### Self-check

What does '2' + '3' produce in JavaScript?

<details>
<summary>Show explanation</summary>

The string '23'. Convert the values to numbers before adding them.

</details>

---

## Programming logic and data

Arrays store ordered values. Objects group named information. Functions and loops help us use that data to solve problems.

### Data transformation pipeline

See why filtering and calculating can be separate functions.

**Available seats**

**Array** (HTML 5; CSS 0; JS 3) → **filter** (Keep seats &gt; 0) → **map** (Read available seats) → **reduce** (5 + 3) → **Result** (8 seats)

Do not change the original list just to display a filtered view.

### Filter course records

Compare all records with the selected ones.

**Before filter**

| Course | Seats | State |
|---|---|---|
| HTML | 5 | Available |
| CSS | 0 | Full |
| JavaScript | 3 | Available |

The array contains all three records.

**After filter**

| Course | Seats | State |
|---|---|---|
| HTML | 5 | Included |
| JavaScript | 3 | Included |

The result contains only records with seats above zero; total is 8.

**No matches**

| Course | Seats | State |
|---|---|---|
| No matching courses | 0 | Empty result |

A course list with no available seats returns an empty array.

### Represent information

An array stores items in order, starting at index 0. An object stores named properties. A course list can be an array of objects, each with a title and number of seats.

A for...of loop processes values. map transforms values, filter selects matching values, and reduce combines values. Check whether the method changes the original array before relying on it.

### Split a task into functions

A function groups an operation. Parameters are its inputs; return passes back the result. A function with no unexpected changes outside itself is easier to test.

Separate validation, filtering, calculation and display. Consider empty lists, missing values, duplicate records or unexpected types before writing code.

### Key terms

- **Array**: An ordered list of values.
- **Object**: A collection of named properties.
- **Function**: A reusable block of instructions.
- **Return value**: The result passed back by a function.

### Workplace application

Given three courses with 5, 0 and 3 seats, filter out the course with no seats and add the remaining seats.

### Self-check

What does filter do when no items match?

<details>
<summary>Show explanation</summary>

It returns an empty array.

</details>

---

## DOM and browser JavaScript

The DOM lets JavaScript work with page elements. Events tell code when something happens, such as a click or a form input.

### Event to DOM update

Follow a click from the listener to the visible output.

**Add a task**

**Input** (Read HTML) → **Click** (Add task) → **Listener** (Validate text) → **createElement** (New li) → **append** (List updates)

The input becomes a text node, not executable markup.

### DOM before and after an action

Switch states to compare the actual tree structure.

**Before**

- **main** — Task list
  - **form** — Add task
    - **input** — New task
    - **button** — Add
  - **ul** — Tasks
    - **li** — Read notes

The list exists with one item.

**After**

- **main** — Task list
  - **form** — Input cleared
    - **input** — Empty
    - **button** — Add
  - **ul** — Tasks
    - **li** — Read notes
    - **li** — Read HTML

The listener creates one more li under the existing ul.

### Find and change elements

document.querySelector finds the first matching element or returns null. querySelectorAll finds a collection. Use document.createElement to create a node and append it inside its parent.

Use textContent when displaying ordinary user text. Assigning untrusted text to innerHTML may interpret it as markup and allow unsafe behaviour.

### Handle events

addEventListener runs a function when the chosen event happens. The event object describes the action. In a local form, preventDefault can stop the normal submission while you update the display.

When many child items share one action, a parent can listen and check which child was clicked. Keep useful focus and status feedback after changes. Browser APIs also include timers, URLs and storage; do not store secrets in localStorage.

### Key terms

- **DOM**: A tree of browser objects representing the page.
- **Event**: Something that happens in the browser.
- **Listener**: A function called for an event.
- **textContent**: A property for setting or reading plain text.

### Workplace application

In a task list, adding 'Read HTML' creates a new li and clears the input. Text that looks like HTML should display as text, not become code.

### Self-check

Why use textContent for plain text from a learner?

<details>
<summary>Show explanation</summary>

It treats the value as text instead of interpreting it as HTML.

</details>

---

## Modern JavaScript (ES6+)

Modern JavaScript provides shorter ways to read data, create updated values and organise code into files.

### Read object values

Destructuring and a template literal create readable display text.

**Course title**

**Object** ({ title: 'HTML', seats: 5 }) → **Destructure** (title, seats) → **Template** (HTML · 5 seats) → **DOM output** (Course card)

The string is built from selected properties.

### Shallow vs nested copy

Switch copying strategies and compare references.

**Shallow copy**

- **original** — title = HTML
  - **settings → A** — theme = light
- **copy** — title = Updated
  - **settings → A** — Shared object

Both top-level objects still reference the same settings object.

**Nested copy**

- **original** — title = HTML
  - **settings → A** — theme = light
- **copy** — title = Updated
  - **settings → B** — Independent; theme = dark

The copied settings object is independent.

### Write readable modern syntax

Destructuring takes values out of an object or array. Template literals use backticks and expressions such as ${name} to build strings. Default parameters apply when an argument is undefined.

Arrow functions can shorten callbacks, but their this behaviour differs from traditional functions. Use map, filter and reduce when those operations make the code clearer.

### Copy and organise data

Spread syntax (...) can create a new top-level array or object. It makes a shallow copy: nested objects may still be shared. Copy nested values deliberately if changes should be independent.

Modules use import and export to divide code into files. Browser modules generally need an appropriate HTTP server. The local preview uses one script and does not fetch modules. Keep data, business logic and display separate in an independent project.

### Key terms

- **Destructuring**: Extracting values from an object or array.
- **Template literal**: A string using backticks and optional expressions.
- **Shallow copy**: A new top-level object that may share nested objects.
- **Module**: A file with a defined import/export boundary.

### Workplace application

Copy a course object with spread and change its top-level title. For a nested settings object, make a separate nested copy before changing it.

### Self-check

Does spread automatically make every nested object independent?

<details>
<summary>Show explanation</summary>

No. Spread copies one level; nested references may still point to the same object.

</details>

---

## Asynchronous JavaScript and APIs

Some work finishes later, such as loading data. A Promise represents the outcome, and an interface should handle waiting, success and failures.

### A safe API request lifecycle

Trace data from a request to rendering.

**Happy path**

**User action** (Load courses) → **Promise** (Pending) → **Response** (Check status) → **JSON** (Check data) → **Render** (Show courses)

Status and data shape must be checked before display.

### Four data states

Choose the simulated outcome to see appropriate UI feedback.

**Loading**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course directory | Loading |
| muted | Please wait… | Pending request |

The initial state tells the learner that data is on the way.

**Success**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course directory | Loaded |
| tile | HTML | Course |
| tile | CSS | Course |

Valid data is shown as a list.

**Empty**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course directory | Loaded |
| full | No courses found | Empty result |

A successful response contains no items.

**Error**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Course directory | Unable to load |
| error | Request failed | Try again |
| action | Retry | Clear next action |

An error is different from an empty successful response.

### Wait without freezing the interface

A Promise can be pending, fulfilled or rejected. An async function returns a promise. await pauses that function until the promise settles, not the whole browser.

Use try/catch for failures and finally to reset loading controls when appropriate. A useful interface indicates when work is happening.

### Work with an API

An API defines how systems communicate. Web APIs often send HTTP responses containing JSON. fetch returns a Response promise: HTTP 404 or 500 may still resolve the promise, so check response.ok and validate the shape of JSON.

Distinguish empty data from an error. Allow appropriate retries or cancellation; cross-origin requests require suitable CORS permissions. Never embed secrets in browser code. The lesson uses a deterministic local mock API without network calls.

### Key terms

- **Promise**: An object representing a future result or failure.
- **async / await**: Syntax for working with promises.
- **API**: A contract defining how software communicates.
- **JSON**: A text format for structured data.

### Workplace application

Load a course directory. While waiting, display Loading. If a response succeeds but has no courses, show an empty message; if it fails, offer retry.

### Self-check

Does fetch automatically reject for every HTTP error status?

<details>
<summary>Show explanation</summary>

No. Check response.ok or status before reading the response.

</details>

---

## Advanced JavaScript

Advanced JavaScript helps you understand where variables live, how functions keep state, and the order in which asynchronous work runs.

### Closure keeps separate state

See why two counter factories can keep different counts.

**Two counters**

- **makeCounter()** — Factory
  - **counter A** — Private count = 2
    - **returned function A** — Reads count A
  - **counter B** — Private count = 1
    - **returned function B** — Reads count B

Each factory call creates its own state for the returned function.

### Event-loop execution trace

Advance through a simple script with a Promise and a timer.

**Current script**

**A** (sync 1) → **B** (sync 2) → **Queued** (Promise C) → **Queued** (Timer D)

The synchronous stack finishes first.

**Microtask checkpoint**

**A** (already logged) → **B** (already logged) → **C** (Promise reaction) → **Waiting** (Timer D)

After the current script, the Promise reaction runs.

**Next task**

**A** (sync 1) → **B** (sync 2) → **C** (Promise) → **D** (timer)

The next timer callback runs after pending microtasks.

### Scope, closures and references

Scope decides which variables code can access. Lexical scope depends on where a function was defined. A closure is a function with access to its surrounding variables, even after another function returns.

Objects and arrays are reference values. Assigning an object to another variable shares access to that object; passing it to a function copies the reference value. Make explicit copies when you need independent state.

### Execution order

Synchronous code runs first and finishes its current work. Promise reactions run as microtasks. Timer callbacks wait in the task queue. After the current script, queued microtasks normally run before the next timer task.

A zero-delay timer is not immediate. Long blocking loops freeze the main thread, so avoid them. Predict the output before running a short event-loop example.

### Key terms

- **Scope**: Where a variable can be accessed.
- **Closure**: A function plus access to its surrounding lexical variables.
- **Reference**: A value that gives access to an object.
- **Microtask**: Scheduled work, such as a Promise reaction, processed at the appropriate checkpoint before the next task.

### Workplace application

A script logs A, schedules a Promise log C, schedules a timer log D, then logs B. The expected order is A, B, C, D.

### Self-check

Which runs first after the current synchronous script, a queued Promise reaction or the next timer task?

<details>
<summary>Show explanation</summary>

Normally the queued Promise microtask runs before the next timer task.

</details>

---

## Professional JavaScript

Professional JavaScript is easy to change and test. A useful test checks whether the actual result matches an expected result.

### Testing layers

Each test level answers a different question.

**From small to wider tests**

**Unit tests** (Does a function return the right value?) → **Integration tests** (Do parts work together?) → **Browser tests** (Does the whole UI work?)

Small tests check logic; larger tests check interactions and user flows.

### Compare expected and actual

Select a test run and inspect the failures.

**Correct implementation**

| Input | Expected | Actual | Result |
|---|---|---|---|
| 5 / 10 | 50% | 50% | Pass |
| 0 / 10 | 0% | 0% | Pass |
| 1 / 0 | Invalid | Invalid | Pass |

Each actual result matches the expected result.

**Bug: no total check**

| Input | Expected | Actual | Result |
|---|---|---|---|
| 5 / 10 | 50% | 50% | Pass |
| 0 / 10 | 0% | 0% | Pass |
| 1 / 0 | Invalid | Infinity | Fail |

Division by zero must be handled rather than producing Infinity.

### Organise code and dependencies

Separate calculations, application state and display. Use descriptive names and small functions. npm manages packages in Node-based projects; a lockfile supports repeatable installations. Avoid unnecessary packages and never commit secrets.

Treat incoming data as data. Validate values, use textContent for plain text, avoid eval, and apply real authorisation on the server.

### Test and debug

Unit tests check small functions. Integration tests check parts working together. Browser tests check what a user can see and do. Cover typical, boundary and invalid inputs.

Linting catches many common mistakes but cannot prove behaviour. Reproduce an error, inspect messages, use a breakpoint or network information, then fix and test again. Preview tests are learning feedback, not official marks.

### Key terms

- **Unit test**: A check of a small function or behaviour.
- **Integration test**: A check of components working together.
- **Linting**: Checking source code for common issues.
- **Lockfile**: A record of resolved package versions.

### Workplace application

A function computes a percentage only when total is positive and values are valid. Test normal data, zero totals and invalid data.

### Self-check

Does a lint check prove an application works?

<details>
<summary>Show explanation</summary>

No. Test its actual behaviour and edge cases too.

</details>

---

## Real-world JavaScript projects

A real project combines data, events, state and rendering to solve a user's problem. Build the smallest useful version first.

### A small app data flow

The UI depends on the current state, not on deleting original data.

**Search interaction**

**Source data** (Course catalogue) → **State** (Search = css) → **Filter** (Match names) → **Render** (Matching cards) → **User** (Sees result)

Each input change can produce a fresh visible list.

### Directory search states

Switch the search query to see the resulting interface.

**Search empty**

Layout: three-column model

| Region | Content | Detail |
|---|---|---|
| wide | Search: (empty) | Course directory |
| tile | HTML | Course |
| tile | CSS | Course |
| tile | JavaScript | Course |

Without a filter, all sample items appear.

**Search: css**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Search: css | 1 match |
| tile | CSS | Matching course |

Only matching titles stay on screen.

**Search: unknown**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| wide | Search: unknown | 0 matches |
| full | No courses found | Try another search |

No match is a normal state, not an application crash.

### Plan the data and interface

For a course directory, store course titles and categories in an array. Keep the selected search query or category as state. A function filters data, and a separate function renders the matching items.

Use native inputs and buttons, show clear feedback and preserve useful focus. When re-rendering a list, remove outdated elements and safely create new ones. Keep source data separate from the page.

### Test meaningful interactions

Start with search, then add one useful feature such as categories or favourites. Try lowercase, uppercase and no matching results. Check long titles and empty data.

Document the decisions and limits. During technical defence, demonstrate a new requirement independently rather than copying a solution.

### Key terms

- **State**: The current values that influence an interface.
- **Rendering**: Turning data and state into visible page elements.
- **Filter**: Selecting records that match a condition.
- **Minimal version**: The smallest working version that solves the problem.

### Workplace application

Search 'css' in a fictional course directory and display matching titles. An unknown search term should show a helpful empty message.

### Self-check

Should filtering destroy the original course catalogue?

<details>
<summary>Show explanation</summary>

No. Keep the source array and derive a filtered list for rendering.

</details>

---

