# Module 03 — JavaScript and browser APIs

FED101 · 1.0.0-rc.1

## J01 — JavaScript foundations

**Outcome:** Use variables, primitive types, operators and conditional logic to calculate simple results.

JavaScript is a programming language executing instructions in the browser or another runtime. Use const for bindings that are not reassigned and let for those that change. Values include numbers, strings, booleans, undefined, null and objects. A string such as "12" is not the number 12; converting intentionally avoids surprising concatenation. Number("12") produces 12, whereas Number("abc") produces NaN.

Operators perform operations: + can add numbers or concatenate strings; comparison operators compare values. Prefer strict equality (===) to avoid implicit coercion in most beginner code. An if statement selects a branch when a condition is true, with else handling another case. Write explicit validation before calculating.

A tutoring fee calculator needs a valid number of sessions and a fee. Check that the number is finite, an integer and non-negative before multiplication. An invalid input must produce a useful message rather than NaN. The example reads a number input, calculates a price and renders text with textContent. Test 0, 4, a negative number and an empty value.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Session cost</h1><label for="sessions">Sessions (0–20)</label><input id="sessions" type="number" min="0" max="20" value="2"><button id="calculate">Calculate</button><p id="result" role="status"></p></main>
```

```css
input,button{padding:.5rem;} #result{font-weight:600;}
```

```javascript
document.querySelector("#calculate").addEventListener("click",()=>{const raw=document.querySelector("#sessions").value;const n=Number(raw);const valid=raw.trim()!==""&&Number.isInteger(n)&&n>=0&&n<=20;document.querySelector("#result").textContent=valid?"Demo fee: R"+(n*50):"Enter a whole number from 0 to 20.";});
```

### Independent laboratory

Create a fictional grade or fee calculator that validates numeric input and explains the result.

- [ ] Use const and let appropriately.
- [ ] Convert string inputs deliberately.
- [ ] Handle blank, negative, boundary and invalid values.
- [ ] Test at least four cases and explain strict equality.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)

[Original BIH roadmap level](../JavaScript/Level%201%20-%20JavaScript%20Foundations.md)

## J02 — Programming logic and data

**Outcome:** Represent data in arrays and objects, use loops and functions, and reason about edge cases.

An array is an ordered collection indexed from zero. Objects group named properties. A course catalogue can be represented as an array of objects, each having a title and seats. Use a for...of loop to process values; map transforms each value, filter selects matching values and reduce combines them. Prefer readable operations and verify whether an operation mutates the original.

Functions group a repeatable operation. Parameters accept inputs; return values communicate results. A function that receives data and returns a computed result without changing external state is easier to test. Decompose a task: validate the data, filter available courses, calculate a total and render it. Separate calculation from display.

The example starts with three course objects. It filters courses with seats available and lists their titles and seats. Add a zero-seat course or an empty array and predict the result. Software often fails at boundaries such as empty lists, missing properties, duplicates and unexpected data types. Decide how each is represented before writing loops.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Available courses</h1><ul id="list"></ul><p id="total"></p>
```

```css
li{margin:.35rem 0;}
```

```javascript
const courses=[{title:"HTML",seats:3},{title:"CSS",seats:0},{title:"JavaScript",seats:2}];function available(rows){return rows.filter(c=>c.seats>0);}const open=available(courses);for(const c of open){const li=document.createElement("li");li.textContent=c.title+": "+c.seats;document.querySelector("#list").append(li);}document.querySelector("#total").textContent="Total seats: "+open.reduce((sum,c)=>sum+c.seats,0);
```

### Independent laboratory

Process an array of fictional course records to find available courses, total seats and the highest attendance. Handle an empty list.

- [ ] Use arrays and objects with meaningful keys.
- [ ] Write at least two reusable functions.
- [ ] Avoid mutating source records unexpectedly.
- [ ] Show output for normal, empty and unavailable data.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)

[Original BIH roadmap level](../JavaScript/Level%202%20%E2%80%94%20Programming%20Logic%20%26%20Data.md)

## J03 — DOM and browser JavaScript

**Outcome:** Select and update DOM elements, register events, and use safe text rendering.

The DOM is a tree of browser objects representing the document. document.querySelector returns the first matching element or null; querySelectorAll gives a collection. Create nodes with document.createElement, append them to the appropriate parent and use textContent for plain untrusted text. Avoid assigning unsanitised user input to innerHTML, which interprets markup and can create cross-site scripting risks.

An event describes an interaction or browser activity. addEventListener attaches code that receives an event object. On forms, preventDefault can stop the normal navigation while local validation or display runs. Event delegation can handle events from repeated child elements by listening on a parent, but make sure the target matches the intended control.

A mini task list illustrates state and rendering. The form receives text, creates a list item and clears the field; the browser does not store it permanently. Type characters that look like markup and verify they display literally. Add a remove button and make sure the focus and status remain usable. Browser APIs also include timers, URL handling and storage; localStorage is origin-specific and must not hold secrets.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Task list</h1><form id="task"><label for="name">Task</label><input id="name" required maxlength="60"><button>Add</button></form><ul id="items"></ul><p id="status" role="status"></p>
```

```css
input,button{padding:.45rem} li{margin:.4rem 0;}
```

```javascript
document.querySelector("#task").addEventListener("submit",e=>{e.preventDefault();const input=document.querySelector("#name");const name=input.value.trim();if(!name)return;const li=document.createElement("li");li.textContent=name;document.querySelector("#items").append(li);document.querySelector("#status").textContent="Task added";input.value="";input.focus();});
```

### Independent laboratory

Build a task list that supports adding and removing entries, a helpful empty state and safe rendering of arbitrary text.

- [ ] Use native form controls and event listeners.
- [ ] Use createElement/textContent for user text.
- [ ] Handle blank input and remove actions.
- [ ] Test keyboard operation and literal markup input.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

[Original BIH roadmap level](../JavaScript/Level%203%20%E2%80%94%20DOM%20%26%20Browser%20JavaScript.md)

## J04 — Modern JavaScript (ES6+)

**Outcome:** Use template literals, destructuring, spread, array methods and module boundaries.

Modern JavaScript provides concise syntax for everyday work. Destructuring extracts properties or array positions into variables. Template literals use backticks and interpolate expressions. Arrow functions are useful for small callbacks; they capture this lexically and are not identical to every traditional function. Default parameters supply a value when an argument is undefined.

Spread syntax can copy the top-level properties of objects or elements of arrays. It is shallow: nested objects remain shared unless copied deliberately. map, filter and reduce can express transformations clearly. Avoid mutating inputs in functions intended to return updated state; this helps later when using component-based frameworks.

Modules divide code into files with import and export. Browser modules normally load through an appropriate HTTP server; the preview runs one script and does not fetch other modules. In an independent project, separate data, business logic and rendering into modules. The example makes an updated object and displays both original and updated values. Change a nested property and investigate why shallow copies share nested references.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Course update</h1><pre id="result"></pre>
```

```css
pre{white-space:pre-wrap;background:#eef4f4;padding:.8rem;}
```

```javascript
const course={title:"HTML",seats:4,details:{room:"A"}};const {title,seats}=course;const updated={...course,seats:seats-1};document.querySelector("#result").textContent=`${title}: original ${course.seats}, updated ${updated.seats}
${JSON.stringify(updated)}`;
```

### Independent laboratory

Refactor course catalogue logic using destructuring, template literals, array transformations and a non-mutating update. Explain how you would split it into modules.

- [ ] Use destructuring and template literals meaningfully.
- [ ] Create a new object instead of changing the original.
- [ ] Explain shallow copying with a nested object.
- [ ] Provide module boundaries in your README.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)

[Original BIH roadmap level](../JavaScript/Level%204%20%E2%80%94%20Modern%20JavaScript%20%28ES6%2B%29.md)

## J05 — Asynchronous JavaScript and APIs

**Outcome:** Use promises, async/await, HTTP/JSON concepts and loading/error/empty interface states.

Asynchronous operations finish later, allowing the browser to remain responsive. A Promise represents pending, fulfilled or rejected work. An async function returns a promise; await pauses that function until the promise settles, not the entire browser. Handle rejection using try/catch and reset loading states in finally where appropriate.

An application programming interface (API) defines a contract. Web APIs often use HTTP and JSON for data exchange. fetch returns a promise for a Response; an HTTP 404 or 500 does not necessarily reject the fetch promise, so check response.ok before reading and validating JSON. Validate response shape, distinguish empty results from failures and explain how retry or cancellation should work. Cross-origin requests depend on browser CORS policy and server permissions. Never embed API secrets in browser code.

The preview uses a deterministic local Promise instead of a network request, so it works without network access. Click load and choose whether the mock service should fail. Watch the loading, success and error states. In a real application the mock could be replaced by fetch to your authorised public API, with status checks and schema validation. Make retry and error text understandable.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Course service</h1><label><input id="fail" type="checkbox"> Simulate failure</label> <button id="load">Load courses</button><p id="status" role="status"></p><ul id="courses"></ul>
```

```css
button{padding:.5rem;} #status{font-weight:600;}
```

```javascript
function mock(fail){return new Promise((resolve,reject)=>setTimeout(()=>fail?reject(new Error("Service unavailable")):resolve([{title:"HTML"},{title:"CSS"}]),400));}document.querySelector("#load").addEventListener("click",async e=>{const status=document.querySelector("#status"),list=document.querySelector("#courses");e.currentTarget.disabled=true;status.textContent="Loading…";list.replaceChildren();try{const rows=await mock(document.querySelector("#fail").checked);if(!rows.length){status.textContent="No courses";return;}for(const row of rows){const li=document.createElement("li");li.textContent=row.title;list.append(li);}status.textContent="Loaded";}catch(error){status.textContent="Unable to load. Try again.";}finally{document.querySelector("#load").disabled=false;}});
```

### Independent laboratory

Create a course search or weather-style interface using a local mock service for success, empty results and failure. Describe the real fetch/JSON contract and safe handling of errors.

- [ ] Use async/await and try/catch/finally.
- [ ] Display loading, success, empty and error states.
- [ ] Use safe text rendering and prevent duplicated in-flight actions.
- [ ] Explain response.ok, CORS and why secrets stay server-side.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

[Original BIH roadmap level](../JavaScript/Level%205%20%E2%80%94%20Asynchronous%20JavaScript%20%26%20APIs.md)

## J06 — Advanced JavaScript

**Outcome:** Explain scope, closures, reference behaviour, execution order and event loop basics.

Lexical scope determines what variables a function can access based on where it was defined. A closure is a function together with access to the lexical environment in which it was created. A factory function can return a counter function that keeps private state even after the factory returns. Each invocation of the factory creates its own state.

Objects and arrays are reference values. Assigning an object to another variable gives access to the same object; modifying it through one binding can affect the other. Passing objects to functions copies their reference value. Use explicit copies and predictable state updates when sharing state is not intended.

The event loop coordinates work: synchronous code runs to completion before scheduled callbacks can execute. Promise reactions use the microtask queue; timer callbacks are tasks. After the current script finishes, queued microtasks generally run before the next timer task. A zero-delay timer is not immediate. The example prints synchronous messages, a promise message and a timer message. Predict the order and try adding a second promise. Avoid long blocking loops on the browser main thread.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Execution order</h1><button id="run">Trace</button><pre id="out"></pre>
```

```css
pre{padding:.6rem;background:#eef4f4;white-space:pre-wrap;}
```

```javascript
function counter(){let n=0;return()=>++n;}const next=counter();document.querySelector("#run").addEventListener("click",()=>{const out=document.querySelector("#out");out.textContent="";const log=t=>out.textContent+=t+"\n";log("A sync "+next());setTimeout(()=>log("D timer"),0);Promise.resolve().then(()=>log("C promise"));log("B sync "+next());});
```

### Independent laboratory

Create two independent closure-based counters and an event-loop trace showing synchronous, promise and timer callbacks.

- [ ] Explain lexical scope and the captured state.
- [ ] Demonstrate that counters have independent state.
- [ ] Predict and verify the callback order.
- [ ] Explain why long synchronous work can freeze the interface.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)

[Original BIH roadmap level](../JavaScript/Level%206%20%E2%80%94%20Advanced%20JavaScript.md)

## J07 — Professional JavaScript

**Outcome:** Organise maintainable JavaScript, test behaviour, debug failures and apply secure defaults.

Professional JavaScript separates calculation, state and UI rendering. Small functions with stable inputs and outputs are easier to test. Use descriptive names, consistent formatting and limited global variables. npm manages packages in a Node-based project; a lockfile enables repeatable dependency installation. Evaluate dependencies, avoid unnecessary packages and do not commit secrets.

Testing compares expected and actual results. Unit tests focus on functions; integration tests exercise cooperating components; browser tests check user-visible behaviour. Include boundary, invalid and typical inputs. Linting catches common mistakes and style inconsistencies but does not prove the program works. Debug with console messages, breakpoints and the network panel. Reproduce the error before changing code.

Treat untrusted data as data, not executable markup. Use textContent for plain text, validate input and avoid eval. Real applications require server-side authorisation. The example runs small deterministic checks of a function that computes a percentage only for valid values. Change the function or add a case; observe how failures appear. These browser checks are learning feedback, not trusted competence marks.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Test runner</h1><button id="run">Run sample tests</button><ul id="tests"></ul>
```

```css
li{padding:.35rem 0;}
```

```javascript
function percentage(part,total){if(!Number.isFinite(part)||!Number.isFinite(total)||total<=0||part<0||part>total)return null;return Math.round(part/total*100);}const cases=[[2,4,50],[0,4,0],[1,0,null],[5,4,null]];document.querySelector("#run").addEventListener("click",()=>{const list=document.querySelector("#tests");list.replaceChildren();for(const [part,total,expected] of cases){const actual=percentage(part,total),li=document.createElement("li");li.textContent=(actual===expected?"PASS":"FAIL")+": "+part+"/"+total+" → "+actual+" (expected "+expected+")";list.append(li);}});
```

### Independent laboratory

Write a testable function for a learning interface, at least six tests including edge cases, and a short debugging report. Explain dependency and input-security choices.

- [ ] Separate pure logic from DOM rendering.
- [ ] Test expected, boundary and invalid cases.
- [ ] Demonstrate a failing test and a corrected result.
- [ ] Document any dependencies; never expose secrets or execute untrusted text.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing)

[Original BIH roadmap level](../JavaScript/Level%207%20%E2%80%94%20Professional%20JavaScript.md)

## J08 — Real-world JavaScript projects

**Outcome:** Combine JavaScript state, filtering, events and accessibility in a small application.

Real applications combine reusable patterns rather than isolated syntax exercises. Start from a specific user problem. Define what data enters the interface, what state changes and what output the user should see. For a course directory, the data includes course titles and categories; the state includes the selected filter. Rendering should reflect that state predictably.

Design a minimal working version before adding features. Use native inputs and buttons, meaningful error and empty states, and clear feedback. Keep source data separate from the rendered DOM. Re-rendering a list should remove obsolete elements and safely create new items; preserving useful focus is important. Test with unexpected input and long course labels.

The example filters a fictional list of courses whenever search text changes. It renders an empty message if no result matches. Try "css", an uppercase query and a query that matches nothing. Your project should add a second meaningful interaction, such as category filters or favourites, while keeping behaviour understandable. Document limitations and demonstrate one new requirement during technical defence.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<h1>Course directory</h1><label for="search">Search courses</label><input id="search" type="search"><p id="count" role="status"></p><ul id="results"></ul>
```

```css
input{padding:.5rem;max-width:100%;} li{padding:.35rem;}
```

```javascript
const data=["HTML Essentials","CSS Grid","JavaScript APIs","CSS Accessibility"];const input=document.querySelector("#search");function render(){const query=input.value.trim().toLowerCase();const items=data.filter(s=>s.toLowerCase().includes(query));const list=document.querySelector("#results");list.replaceChildren();for(const name of items){const li=document.createElement("li");li.textContent=name;list.append(li);}document.querySelector("#count").textContent=items.length?items.length+" courses found":"No matching courses";}input.addEventListener("input",render);render();
```

### Independent laboratory

Build an original interactive course directory, task app or mini dashboard. Include two meaningful interactions and test both ordinary and exceptional states.

- [ ] Separate dataset, state, logic and rendering.
- [ ] Support at least two useful user actions.
- [ ] Provide empty/error feedback and keyboard access.
- [ ] Document tests, limitations and an independent modification.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting)

[Original BIH roadmap level](../JavaScript/Level%208%20%E2%80%94%20Real-World%20JavaScript%20Projects.md)

