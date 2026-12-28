# Module 03 — JavaScript and browser APIs

FED101 teaching edition 2.0.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

## J01 — JavaScript foundations

**Learning outcome:** Use variables, primitive types, operators and conditional logic to calculate simple results.

### Foundation notes

JavaScript is a programming language executing instructions in the browser or another runtime. Use const for bindings that are not reassigned and let for those that change. Values include numbers, strings, booleans, undefined, null and objects. A string such as "12" is not the number 12; converting intentionally avoids surprising concatenation. Number("12") produces 12, whereas Number("abc") produces NaN.

Operators perform operations: + can add numbers or concatenate strings; comparison operators compare values. Prefer strict equality (===) to avoid implicit coercion in most beginner code. An if statement selects a branch when a condition is true, with else handling another case. Write explicit validation before calculating.

A tutoring fee calculator needs a valid number of sessions and a fee. Check that the number is finite, an integer and non-negative before multiplication. An invalid input must produce a useful message rather than NaN. The example reads a number input, calculates a price and renders text with textContent. Test 0, 4, a negative number and an empty value.

### Values, conversion and variables

A const binding cannot be reassigned; properties of an object referenced by const may still change. Let is appropriate when a binding must be reassigned. Primitive values include numbers, strings and booleans. An input element's value is typically a string; Number converts numeric text, and an invalid conversion can produce NaN.

Be careful: Number('') returns 0, so detect empty input before converting. Use Number.isFinite or Number.isInteger as appropriate. Strict equality === compares without implicit type coercion; assignment uses =. The + operator may concatenate strings rather than add numbers.

### Reason about branches

An if statement chooses one branch using a condition. Write boundary checks deliberately: a number of sessions may need to be an integer from zero through twenty. Return a meaningful error for blank, invalid or out-of-range values before calculation.

Trace inputs and outputs rather than guessing from a single case. For raw '3', the converted number is 3, the integer/range checks pass and price = 3×50. For '-1', conversion succeeds but range validation fails. A user should see an error rather than an apparently valid negative price.

### Key terms

- **Binding** — Named reference to a value.
- **NaN** — Number value representing an invalid numeric result.
- **Strict equality** — Comparison without implicit type coercion.

### Worked example and reasoning

```javascript
function fee(raw) {
  if (raw.trim() === '') return 'Enter sessions';
  const n = Number(raw);
  if (!Number.isInteger(n) || n < 0 || n > 20) return 'Invalid sessions';
  return n * 50;
}
console.log(fee('3'), fee(''), fee('-1'));
```

**Expected result:** 150, Enter sessions, Invalid sessions.

1. Reject blank text before conversion.
2. Check integer and permitted range.
3. Multiply only validated input.

### Concept illustration — Trace a session-fee calculation

Change the raw input to see conversion, validation and output.

Raw '3' → number 3 → valid → R150. Blank → do not calculate; negative or non-integer values → invalid.

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Session cost</h1><label for="sessions">Sessions (0–20)</label><input id="sessions" type="number" min="0" max="20" value="2"><button id="calculate">Calculate</button><p id="result" role="status"></p></main>
```

```css
input,button{padding:.5rem;} #result{font-weight:600;}
```

```javascript
document.querySelector("#calculate").addEventListener("click",()=>{const raw=document.querySelector("#sessions").value;const n=Number(raw);const valid=raw.trim()!==""&&Number.isInteger(n)&&n>=0&&n<=20;document.querySelector("#result").textContent=valid?"Demo fee: R"+(n*50):"Enter a whole number from 0 to 20.";});
```

### Study independently

**Try it:** Modify the original calculator to experiment with a different fee, then test zero, 20, blank, 2.5 and -1.

**Common misconception:** Number('') equals 0, not NaN; do not classify blank as a legitimate zero silently.

**Debugging check:** Log the raw input, converted value and branch result with fictional inputs.

**Real-world application:** A front-end developer writes validation and calculation logic for quotes, grades and administrative tools.

**Recall question:** Why does '3' + 2 produce a different result from Number('3') + 2?

<details><summary>Show explanation</summary>

The first concatenates a string and number as text ('32'); the second performs numeric addition (5).

</details>

### Independent laboratory (assessment contract unchanged)

Create a fictional grade or fee calculator that validates numeric input and explains the result.

- [ ] Use const and let appropriately.
- [ ] Convert string inputs deliberately.
- [ ] Handle blank, negative, boundary and invalid values.
- [ ] Test at least four cases and explain strict equality.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)

## J02 — Programming logic and data

**Learning outcome:** Represent data in arrays and objects, use loops and functions, and reason about edge cases.

### Foundation notes

An array is an ordered collection indexed from zero. Objects group named properties. A course catalogue can be represented as an array of objects, each having a title and seats. Use a for...of loop to process values; map transforms each value, filter selects matching values and reduce combines them. Prefer readable operations and verify whether an operation mutates the original.

Functions group a repeatable operation. Parameters accept inputs; return values communicate results. A function that receives data and returns a computed result without changing external state is easier to test. Decompose a task: validate the data, filter available courses, calculate a total and render it. Separate calculation from display.

The example starts with three course objects. It filters courses with seats available and lists their titles and seats. Add a zero-seat course or an empty array and predict the result. Software often fails at boundaries such as empty lists, missing properties, duplicates and unexpected data types. Decide how each is represented before writing loops.

### Represent related data

An array stores an ordered sequence and uses zero-based indices. An object groups named properties. A course dataset is naturally an array of objects: each record shares a shape such as title and seats. Decide how missing or invalid values should be handled before transforming the data.

Use filter for elements matching a condition, map for transformations and reduce for accumulation. A reduce with a numeric initial value works for an empty list. A loop may be preferable when an operation has several steps or requires early exit. Avoid unintended mutation: methods differ in whether they change the original array.

### Decompose and trace a function

A function accepts parameters and returns a result. Separate calculation from DOM display so that the calculation can be tested independently. First select available records; then calculate total seats; finally render the result. Think about empty input, duplicate records and invalid seat counts.

Suppose records have seat counts 3, 0 and 2. Filtering seats >0 retains two records and reduce with initial 0 accumulates 0 → 3 → 5. If no rows pass, the total is 0; don't report an invented course or fail because the array is empty.

### Key terms

- **Array** — Ordered collection indexed by position.
- **Object** — Collection of named properties.
- **Reducer** — Function combining accumulator and next input.

### Worked example and reasoning

```javascript
const courses = [{name:'HTML',seats:3},{name:'CSS',seats:0},{name:'JS',seats:2}];
const open = courses.filter(c => c.seats > 0);
const names = open.map(c => c.name);
const total = open.reduce((sum,c) => sum+c.seats, 0);
console.log(names, total);
```

**Expected result:** ['HTML', 'JS']; 5 total seats.

1. Filter produces records that meet availability condition.
2. Map transforms records into course names.
3. Reduce combines counts starting from zero.

### Concept illustration — Trace a data transformation

Select the stage and compare the intermediate arrays.

**Input**

Three records include an unavailable course.

| Component | Value |
|---|---|
| HTML | 3 seats |
| CSS | 0 seats |
| JS | 2 seats |

**filter**

Keep only seats greater than zero.

| Component | Value |
|---|---|
| HTML | 3 — keep |
| CSS | 0 — drop |
| JS | 2 — keep |

**map**

Transform the selected records into names.

| Component | Value |
|---|---|
| Input | 2 objects |
| Result | ['HTML', 'JS'] |
| Length | 2 |

**reduce**

Combine accepted counts from initial 0.

| Component | Value |
|---|---|
| Start | 0 |
| Add HTML | +3 |
| Add JS | +2 = 5 |

**Empty input**

An initial accumulator defines the empty result.

| Component | Value |
|---|---|
| Input | [] |
| Initial | 0 |
| Total | 0 |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Available courses</h1><ul id="list"></ul><p id="total"></p>
```

```css
li{margin:.35rem 0;}
```

```javascript
const courses=[{title:"HTML",seats:3},{title:"CSS",seats:0},{title:"JavaScript",seats:2}];function available(rows){return rows.filter(c=>c.seats>0);}const open=available(courses);for(const c of open){const li=document.createElement("li");li.textContent=c.title+": "+c.seats;document.querySelector("#list").append(li);}document.querySelector("#total").textContent="Total seats: "+open.reduce((sum,c)=>sum+c.seats,0);
```

### Study independently

**Try it:** Add one new available course to the original dataset and one unavailable record. Predict and verify the total.

**Common misconception:** Array.map does not filter records; filter does not return transformed properties by itself.

**Debugging check:** Log intermediate arrays and test empty input with an initial accumulator.

**Real-world application:** UI developers and application engineers process lists of records and derive visible data independently of rendering.

**Recall question:** Why provide an initial value of 0 for a numeric reduce?

<details><summary>Show explanation</summary>

It defines the starting accumulator and permits an empty array to return the intended total of zero.

</details>

### Independent laboratory (assessment contract unchanged)

Process an array of fictional course records to find available courses, total seats and the highest attendance. Handle an empty list.

- [ ] Use arrays and objects with meaningful keys.
- [ ] Write at least two reusable functions.
- [ ] Avoid mutating source records unexpectedly.
- [ ] Show output for normal, empty and unavailable data.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)

## J03 — DOM and browser JavaScript

**Learning outcome:** Select and update DOM elements, register events, and use safe text rendering.

### Foundation notes

The DOM is a tree of browser objects representing the document. document.querySelector returns the first matching element or null; querySelectorAll gives a collection. Create nodes with document.createElement, append them to the appropriate parent and use textContent for plain untrusted text. Avoid assigning unsanitised user input to innerHTML, which interprets markup and can create cross-site scripting risks.

An event describes an interaction or browser activity. addEventListener attaches code that receives an event object. On forms, preventDefault can stop the normal navigation while local validation or display runs. Event delegation can handle events from repeated child elements by listening on a parent, but make sure the target matches the intended control.

A mini task list illustrates state and rendering. The form receives text, creates a list item and clears the field; the browser does not store it permanently. Type characters that look like markup and verify they display literally. Add a remove button and make sure the focus and status remain usable. Browser APIs also include timers, URL handling and storage; localStorage is origin-specific and must not hold secrets.

### Connect events to the DOM

The DOM is a tree containing elements and their relationships. querySelector uses CSS selector syntax and returns the first match or null. Store references only when the targeted elements exist. Add event listeners using addEventListener, and pass the function rather than calling it during registration.

A browser event may have a default action: submitting a form normally navigates or sends data. preventDefault cancels a cancelable event's default action. Event propagation can let a listener on a parent handle interactions from children. Ensure the actual target matches the intended control.

### Render state safely

DOM operations can create elements and change their text. textContent treats input as plain text. In contrast, innerHTML interprets markup and should not receive unsanitised user-controlled content. A task list needs clear state, an empty state and accessible feedback after changes.

Separate the action from display: validate a string, update an array if needed, render the new list and communicate status. Test text containing angle brackets; it should appear literally, not become an element. Keep focus useful after adding or removing items.

### Key terms

- **DOM** — Live document object tree.
- **Event listener** — Callback registered for a browser event.
- **Event delegation** — Handling matching child interactions through a parent listener.

### Worked example and reasoning

```javascript
const list = document.querySelector('#items');
function renderTask(name) {
  const li = document.createElement('li');
  li.textContent = name;
  list.append(li);
}
renderTask('<b>Read notes</b>');
```

**Expected result:** The list displays literal <b>Read notes</b> text; it does not create a bold element.

1. Select an existing ul or ol node.
2. Create a list item in memory and set plain text.
3. Append the node to the document.

### Concept illustration — Trace a task-list interaction

Step through a submitted form to see how the display changes.

**1 · User input**

The field contains text, not trusted markup.

| Component | Value |
|---|---|
| Input | <b>Read notes</b> |
| State | Unvalidated |
| DOM | Existing list |

**2 · Event**

Handle the form event without a page reload.

| Component | Value |
|---|---|
| Event | submit |
| Default | preventDefault |
| Validation | Trim and check |

**3 · Create node**

Construct a real node and insert plain text.

| Component | Value |
|---|---|
| createElement | li |
| textContent | Literal input |
| append | List |

**4 · Feedback**

The visible list and status update.

| Component | Value |
|---|---|
| DOM | Task item |
| Status | Task added |
| Focus | Input ready |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Task list</h1><form id="task"><label for="name">Task</label><input id="name" required maxlength="60"><button>Add</button></form><ul id="items"></ul><p id="status" role="status"></p>
```

```css
input,button{padding:.45rem} li{margin:.4rem 0;}
```

```javascript
document.querySelector("#task").addEventListener("submit",e=>{e.preventDefault();const input=document.querySelector("#name");const name=input.value.trim();if(!name)return;const li=document.createElement("li");li.textContent=name;document.querySelector("#items").append(li);document.querySelector("#status").textContent="Task added";input.value="";input.focus();});
```

### Study independently

**Try it:** Enter a string containing HTML-like markup in the original task-list demo. Add a clear/remove action and explain what state changes.

**Common misconception:** Do not concatenate unsanitised input into HTML strings.

**Debugging check:** If querySelector returns null, verify selector and script timing; use textContent for untrusted labels.

**Real-world application:** Front-end application engineers connect user actions to state and render updates without relying on unsafe HTML injection.

**Recall question:** Why might a listener not fire when a button appears on screen?

<details><summary>Show explanation</summary>

The code may target the wrong element, run before it exists, or attach to a different event; inspect the DOM and listener setup.

</details>

### Independent laboratory (assessment contract unchanged)

Build a task list that supports adding and removing entries, a helpful empty state and safe rendering of arbitrary text.

- [ ] Use native form controls and event listeners.
- [ ] Use createElement/textContent for user text.
- [ ] Handle blank input and remove actions.
- [ ] Test keyboard operation and literal markup input.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

## J04 — Modern JavaScript (ES6+)

**Learning outcome:** Use template literals, destructuring, spread, array methods and module boundaries.

### Foundation notes

Modern JavaScript provides concise syntax for everyday work. Destructuring extracts properties or array positions into variables. Template literals use backticks and interpolate expressions. Arrow functions are useful for small callbacks; they capture this lexically and are not identical to every traditional function. Default parameters supply a value when an argument is undefined.

Spread syntax can copy the top-level properties of objects or elements of arrays. It is shallow: nested objects remain shared unless copied deliberately. map, filter and reduce can express transformations clearly. Avoid mutating inputs in functions intended to return updated state; this helps later when using component-based frameworks.

Modules divide code into files with import and export. Browser modules normally load through an appropriate HTTP server; the preview runs one script and does not fetch other modules. In an independent project, separate data, business logic and rendering into modules. The example makes an updated object and displays both original and updated values. Change a nested property and investigate why shallow copies share nested references.

### Use concise syntax intentionally

Destructuring extracts named properties or positions into variables. Template literals use backticks and interpolate expressions with dollar-brace syntax. Arrow functions are useful for small callbacks, but this is lexically captured, so they are not interchangeable with every ordinary function.

Spread copies the top-level fields or array elements. It is shallow: nested object references can still be shared. To update nested state without affecting the original, copy the relevant nested structure too. Choose clarity rather than reducing every operation to a dense expression.

### Organise code with modules

An export makes a binding available to other modules; import consumes it. Separate data, calculation and rendering files. Browser modules use type=module and normally load from an HTTP server. The simple course preview executes a single script and intentionally restricts network loading, so multi-file modules are a local-project exercise.

Read data transformations left-to-right: extract needed properties, construct a new object and pass it to rendering. Test whether the original value actually stays unchanged. A shallow nested mutation is a common bug in component-based applications.

### Key terms

- **Destructuring** — Extracting elements or properties into named bindings.
- **Spread** — Syntax copying top-level array elements or object properties.
- **Module** — File with its own scope and explicit imports/exports.

### Worked example and reasoning

```javascript
const old = {name:'CSS', details:{room:'A'}};
const updated = {...old, details:{...old.details, room:'B'}};
const {name,details} = updated;
console.log(name + ' in room ' + details.room, old.details.room);
```

**Expected result:** CSS in room B; original room A.

1. Copy the outer object with spread.
2. Copy the nested details object before changing room.
3. Destructure the new object and compare with the old.

### Concept illustration — Inspect object copy behaviour

Choose an update strategy and compare identity.

**Original**

The object contains a nested details object.

| Component | Value |
|---|---|
| old.name | CSS |
| old.details.room | A |
| Reference | details → object A |

**Shallow outer copy**

The outer objects differ, but the nested object is shared.

| Component | Value |
|---|---|
| old | Object 1 |
| updated | Object 2 |
| details | Same reference |

**Mutate shared nested state**

Both outer objects observe a mutation through the shared nested reference.

| Component | Value |
|---|---|
| updated.details.room | B |
| old.details.room | B |
| Result | Unexpected change |

**Copy nested state**

Copy the relevant nested object for an independent update.

| Component | Value |
|---|---|
| old.details.room | A |
| updated.details.room | B |
| details | Different references |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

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

### Study independently

**Try it:** Create a nested course object and perform an independent update. Print both original and new objects and explain what must be copied.

**Common misconception:** A spread at only the outer level does not deep-copy nested records.

**Debugging check:** Compare old.details === updated.details for shared reference behaviour.

**Real-world application:** Developers preparing for modern UI frameworks use predictable state updates and explicit module boundaries.

**Recall question:** What happens if you mutate updated.details.room after const updated = {...old}?

<details><summary>Show explanation</summary>

The nested details reference is shared, so the original nested object may change too.

</details>

### Independent laboratory (assessment contract unchanged)

Refactor course catalogue logic using destructuring, template literals, array transformations and a non-mutating update. Explain how you would split it into modules.

- [ ] Use destructuring and template literals meaningfully.
- [ ] Create a new object instead of changing the original.
- [ ] Explain shallow copying with a nested object.
- [ ] Provide module boundaries in your README.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)

## J05 — Asynchronous JavaScript and APIs

**Learning outcome:** Use promises, async/await, HTTP/JSON concepts and loading/error/empty interface states.

### Foundation notes

Asynchronous operations finish later, allowing the browser to remain responsive. A Promise represents pending, fulfilled or rejected work. An async function returns a promise; await pauses that function until the promise settles, not the entire browser. Handle rejection using try/catch and reset loading states in finally where appropriate.

An application programming interface (API) defines a contract. Web APIs often use HTTP and JSON for data exchange. fetch returns a promise for a Response; an HTTP 404 or 500 does not necessarily reject the fetch promise, so check response.ok before reading and validating JSON. Validate response shape, distinguish empty results from failures and explain how retry or cancellation should work. Cross-origin requests depend on browser CORS policy and server permissions. Never embed API secrets in browser code.

The preview uses a deterministic local Promise instead of a network request, so it works without network access. Click load and choose whether the mock service should fail. Watch the loading, success and error states. In a real application the mock could be replaced by fetch to your authorised public API, with status checks and schema validation. Make retry and error text understandable.

### Reason about asynchronous work

A Promise represents a result that may not be available yet: pending, fulfilled or rejected. An async function returns a promise; await suspends that function until the awaited promise settles, not the entire browser. Use try/catch for failures and finally where cleanup is required.

fetch returns a Promise resolving to a Response when an HTTP response arrives, even for many error statuses. Check response.ok, then parse JSON and validate expected shape. A network rejection, an HTTP error, invalid JSON and an empty successful result are different situations requiring distinct feedback.

### Model user-visible states

A service-driven interface should communicate loading, success, empty and error. Prevent overlapping requests from confusing the UI; disable repeated action or track the current request. Provide useful retry behaviour. An authorised real API can use CORS and backend authentication; never embed secrets in client code.

The teaching simulation uses local fixed outcomes rather than making live requests. It demonstrates state transitions independently of network conditions and lets you observe errors repeatably. In actual code, test status checks and unexpected data using a mock response.

### Key terms

- **Promise** — Object representing pending or settled asynchronous result.
- **response.ok** — True for successful HTTP response statuses in the 200–299 range.
- **CORS** — Browser mechanism enforcing allowed cross-origin resource access.

### Worked example and reasoning

```javascript
async function readCourses(response) {
  if (!response.ok) throw new Error('HTTP ' + response.status);
  const data = await response.json();
  if (!Array.isArray(data)) throw new Error('Invalid shape');
  return data;
}
```

**Expected result:** A successful array returns data; an HTTP error or unexpected shape throws to the caller.

1. Check status before consuming JSON.
2. Await parsing and validate the shape.
3. Caller catches the error and sets a helpful interface state.

### Concept illustration — Explore request outcomes

Choose the response condition; inspect the UI state and reason.

**Loading**

The request is pending; duplicate actions should be prevented or managed.

| Component | Value |
|---|---|
| Promise | pending |
| List | Not ready |
| UI | Loading… |

**200 · records**

Valid array of courses. Render safely.

| Component | Value |
|---|---|
| HTTP | 200 OK |
| JSON | [{title: 'HTML'}] |
| UI | 1 course loaded |

**200 · empty**

An empty valid response is not a request error.

| Component | Value |
|---|---|
| HTTP | 200 OK |
| JSON | [] |
| UI | No courses |

**404**

Received HTTP response, but status is not successful.

| Component | Value |
|---|---|
| HTTP | 404 |
| response.ok | false |
| UI | Unable to load — retry |

**Rejected request**

No usable response arrived; catch the rejection.

| Component | Value |
|---|---|
| Promise | rejected |
| Response | Unavailable |
| UI | Connection error — retry |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Course service</h1><label><input id="fail" type="checkbox"> Simulate failure</label> <button id="load">Load courses</button><p id="status" role="status"></p><ul id="courses"></ul>
```

```css
button{padding:.5rem;} #status{font-weight:600;}
```

```javascript
function mock(fail){return new Promise((resolve,reject)=>setTimeout(()=>fail?reject(new Error("Service unavailable")):resolve([{title:"HTML"},{title:"CSS"}]),400));}document.querySelector("#load").addEventListener("click",async e=>{const status=document.querySelector("#status"),list=document.querySelector("#courses");e.currentTarget.disabled=true;status.textContent="Loading…";list.replaceChildren();try{const rows=await mock(document.querySelector("#fail").checked);if(!rows.length){status.textContent="No courses";return;}for(const row of rows){const li=document.createElement("li");li.textContent=row.title;list.append(li);}status.textContent="Loaded";}catch(error){status.textContent="Unable to load. Try again.";}finally{document.querySelector("#load").disabled=false;}});
```

### Study independently

**Try it:** Use the original mock service. Test success and failure, then modify the fixture to return an empty array and implement distinct feedback.

**Common misconception:** A fulfilled fetch promise does not prove the HTTP request succeeded.

**Debugging check:** Test success (200 with records), successful empty array, 404 and malformed data using authorised local fixtures.

**Real-world application:** Front-end API integration engineers make asynchronous interfaces predictable and protect credentials by keeping secrets on the server.

**Recall question:** What is the difference between a successful empty response and a network failure?

<details><summary>Show explanation</summary>

An empty successful response is valid data containing no results. A failure means the request or its data could not be used.

</details>

### Independent laboratory (assessment contract unchanged)

Create a course search or weather-style interface using a local mock service for success, empty results and failure. Describe the real fetch/JSON contract and safe handling of errors.

- [ ] Use async/await and try/catch/finally.
- [ ] Display loading, success, empty and error states.
- [ ] Use safe text rendering and prevent duplicated in-flight actions.
- [ ] Explain response.ok, CORS and why secrets stay server-side.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

## J06 — Advanced JavaScript

**Learning outcome:** Explain scope, closures, reference behaviour, execution order and event loop basics.

### Foundation notes

Lexical scope determines what variables a function can access based on where it was defined. A closure is a function together with access to the lexical environment in which it was created. A factory function can return a counter function that keeps private state even after the factory returns. Each invocation of the factory creates its own state.

Objects and arrays are reference values. Assigning an object to another variable gives access to the same object; modifying it through one binding can affect the other. Passing objects to functions copies their reference value. Use explicit copies and predictable state updates when sharing state is not intended.

The event loop coordinates work: synchronous code runs to completion before scheduled callbacks can execute. Promise reactions use the microtask queue; timer callbacks are tasks. After the current script finishes, queued microtasks generally run before the next timer task. A zero-delay timer is not immediate. The example prints synchronous messages, a promise message and a timer message. Predict the order and try adding a second promise. Avoid long blocking loops on the browser main thread.

### Scope, references and closures

Lexical scope determines which bindings are visible where code is defined. A returned function can retain access to its enclosing environment; this is a closure. Invoking a factory twice produces independent environments, so each counter can keep private state.

Object assignment copies the reference value, not the complete object. Mutating one reference can affect another variable that points to the same object. Copying nested state intentionally helps keep changes local. Use console comparisons and observable outputs to verify reference behaviour.

### Trace the event loop

Synchronous JavaScript runs to completion within its task. Promise reactions are queued as microtasks, while timer callbacks are scheduled as tasks. After the current task yields, microtasks are typically drained before the next task; new microtasks can be queued while draining. A zero-delay timer is not guaranteed an immediate run.

For synchronous A, timer D, promise C and synchronous B, predict A, B, C, D. This trace assumes normal scheduling in an otherwise idle browser. Long synchronous work can delay rendering and interaction. Avoid blocking loops, split appropriate tasks and consider workers for CPU-intensive work.

### Key terms

- **Closure** — Function retaining access to its lexical environment.
- **Microtask** — Queue category used for promise reactions.
- **Task** — Scheduled work such as an eligible timer callback.

### Worked example and reasoning

```javascript
function makeCounter(){ let n=0; return () => ++n; }
const a=makeCounter(), b=makeCounter();
console.log(a(), a(), b());
console.log('A');
setTimeout(()=>console.log('D'),0);
Promise.resolve().then(()=>console.log('C'));
console.log('B');
```

**Expected result:** 1, 2, 1; then A, B, C, D in the ordinary example.

1. Each factory call creates independent state.
2. The synchronous messages run before queued callbacks.
3. Promise microtask runs before the eligible timer task.

### Concept illustration — Step through the event loop

Inspect the call stack, microtask and timer queues at each stage.

**A · Start task**

The synchronous log runs now.

| Component | Value |
|---|---|
| Call stack | Script |
| Microtasks | Empty |
| Timer tasks | Empty |
| Output | A |

**Queue callbacks**

Timer callback and promise reaction wait.

| Component | Value |
|---|---|
| Call stack | Script |
| Microtasks | C |
| Timer tasks | D |
| Output | A |

**B · End sync**

The script logs B and yields.

| Component | Value |
|---|---|
| Call stack | Empty |
| Microtasks | C |
| Timer tasks | D |
| Output | A, B |

**C · Microtask**

The promise reaction runs first.

| Component | Value |
|---|---|
| Call stack | Promise reaction |
| Microtasks | Empty |
| Timer tasks | D |
| Output | A, B, C |

**D · Timer**

An eligible timer task runs next.

| Component | Value |
|---|---|
| Call stack | Timer callback |
| Microtasks | Empty |
| Timer tasks | Empty |
| Output | A, B, C, D |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Execution order</h1><button id="run">Trace</button><pre id="out"></pre>
```

```css
pre{padding:.6rem;background:#eef4f4;white-space:pre-wrap;}
```

```javascript
function counter(){let n=0;return()=>++n;}const next=counter();document.querySelector("#run").addEventListener("click",()=>{const out=document.querySelector("#out");out.textContent="";const log=t=>out.textContent+=t+"\n";log("A sync "+next());setTimeout(()=>log("D timer"),0);Promise.resolve().then(()=>log("C promise"));log("B sync "+next());});
```

### Study independently

**Try it:** Predict then run the original trace. Add a second Promise.resolve().then callback and explain its position relative to the timer.

**Common misconception:** setTimeout(...,0) does not interrupt running synchronous code.

**Debugging check:** Log a numbered trace and compare with your predicted order; don't infer ordering from timer delay alone.

**Real-world application:** Front-end engineers diagnose timing bugs, UI freezes and stale responses by understanding execution order.

**Recall question:** Why does calling the second counter start at one?

<details><summary>Show explanation</summary>

The second factory invocation creates a separate captured n binding.

</details>

### Independent laboratory (assessment contract unchanged)

Create two independent closure-based counters and an event-loop trace showing synchronous, promise and timer callbacks.

- [ ] Explain lexical scope and the captured state.
- [ ] Demonstrate that counters have independent state.
- [ ] Predict and verify the callback order.
- [ ] Explain why long synchronous work can freeze the interface.

[Reference reading](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)

## J07 — Professional JavaScript

**Learning outcome:** Organise maintainable JavaScript, test behaviour, debug failures and apply secure defaults.

### Foundation notes

Professional JavaScript separates calculation, state and UI rendering. Small functions with stable inputs and outputs are easier to test. Use descriptive names, consistent formatting and limited global variables. npm manages packages in a Node-based project; a lockfile enables repeatable dependency installation. Evaluate dependencies, avoid unnecessary packages and do not commit secrets.

Testing compares expected and actual results. Unit tests focus on functions; integration tests exercise cooperating components; browser tests check user-visible behaviour. Include boundary, invalid and typical inputs. Linting catches common mistakes and style inconsistencies but does not prove the program works. Debug with console messages, breakpoints and the network panel. Reproduce the error before changing code.

Treat untrusted data as data, not executable markup. Use textContent for plain text, validate input and avoid eval. Real applications require server-side authorisation. The example runs small deterministic checks of a function that computes a percentage only for valid values. Change the function or add a case; observe how failures appear. These browser checks are learning feedback, not trusted competence marks.

### Design for testable behaviour

Separate pure calculation from input reading and DOM updates. A function taking numeric inputs and returning a result is easier to test than one manipulating globals. Unit tests verify focused behaviour; integration tests exercise collaborating parts; browser tests check visible user interactions.

Choose expected, boundary, empty and invalid cases. A test should state input, expected result and actual result. A failing test can reveal an incorrect assumption in the code or the test. Linting checks some style and common errors but cannot prove functional correctness.

### Professional maintenance and secure defaults

npm and other package tools help manage dependencies; lockfiles record resolved versions for reproducible installation. Review packages for necessity, maintenance and integrity. Do not commit confidential configuration or run arbitrary code from unknown sources.

Debug systematically. Reproduce the issue, inspect console messages or breakpoints, identify a minimal failing input, fix the cause and re-run passing cases. Treat untrusted input as data rather than code. Authorisation belongs on the server, while front-end validation improves usability.

### Key terms

- **Unit test** — Focused check of an individual function or behaviour.
- **Lockfile** — Record of dependency resolutions for repeatable builds.
- **Regression test** — Check guarding previously corrected behaviour.

### Worked example and reasoning

```javascript
function rate(part,total){
 if(!Number.isFinite(part)||!Number.isFinite(total)||total<=0||part<0||part>total) return null;
 return Math.round(part/total*100);
}
const cases=[[2,4,50],[0,4,0],[1,0,null],[5,4,null]];
for(const [part,total,expected] of cases){console.log(rate(part,total) === expected);}
```

**Expected result:** true, true, true, true.

1. Define validation and expected return values.
2. Test ordinary and boundary inputs, including division by zero.
3. Compare actual and expected using strict equality.

### Concept illustration — Inspect a test matrix

Choose a test and compare input, expected, actual and result.

**Normal case**

2 out of 4 gives 50%.

| Component | Value |
|---|---|
| Input | 2, 4 |
| Expected | 50 |
| Actual | 50 |
| Result | Pass |

**Zero part**

Zero is valid when total is positive.

| Component | Value |
|---|---|
| Input | 0, 4 |
| Expected | 0 |
| Actual | 0 |
| Result | Pass |

**Zero denominator**

Guard division by zero.

| Component | Value |
|---|---|
| Input | 1, 0 |
| Expected | null |
| Actual | null |
| Result | Pass |

**Intentional bug**

A missing upper-bound check would return 125; investigate.

| Component | Value |
|---|---|
| Input | 5, 4 |
| Expected | null |
| Actual (bug) | 125 |
| Result | Fail |

**Regression after fix**

Reject the out-of-range part and re-run the suite.

| Component | Value |
|---|---|
| Input | 5, 4 |
| Expected | null |
| Actual | null |
| Result | Pass |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Test runner</h1><button id="run">Run sample tests</button><ul id="tests"></ul>
```

```css
li{padding:.35rem 0;}
```

```javascript
function percentage(part,total){if(!Number.isFinite(part)||!Number.isFinite(total)||total<=0||part<0||part>total)return null;return Math.round(part/total*100);}const cases=[[2,4,50],[0,4,0],[1,0,null],[5,4,null]];document.querySelector("#run").addEventListener("click",()=>{const list=document.querySelector("#tests");list.replaceChildren();for(const [part,total,expected] of cases){const actual=percentage(part,total),li=document.createElement("li");li.textContent=(actual===expected?"PASS":"FAIL")+": "+part+"/"+total+" → "+actual+" (expected "+expected+")";list.append(li);}});
```

### Study independently

**Try it:** Add two tests to the original runner for negative values and a fractional result. Explain what each protects and show the expected outputs.

**Common misconception:** Only testing a successful case misses important failures.

**Debugging check:** Introduce a deliberate boundary bug, observe a failing test, correct it and re-run all cases.

**Real-world application:** Software QA and front-end developers use deterministic evidence to review changes before deployment.

**Recall question:** If a test expected 50 but actual is 40, what is the first useful action?

<details><summary>Show explanation</summary>

Reproduce the failing input and inspect both the expected assumption and implementation before changing either.

</details>

### Independent laboratory (assessment contract unchanged)

Write a testable function for a learning interface, at least six tests including edge cases, and a short debugging report. Explain dependency and input-security choices.

- [ ] Separate pure logic from DOM rendering.
- [ ] Test expected, boundary and invalid cases.
- [ ] Demonstrate a failing test and a corrected result.
- [ ] Document any dependencies; never expose secrets or execute untrusted text.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing)

## J08 — Real-world JavaScript projects

**Learning outcome:** Combine JavaScript state, filtering, events and accessibility in a small application.

### Foundation notes

Real applications combine reusable patterns rather than isolated syntax exercises. Start from a specific user problem. Define what data enters the interface, what state changes and what output the user should see. For a course directory, the data includes course titles and categories; the state includes the selected filter. Rendering should reflect that state predictably.

Design a minimal working version before adding features. Use native inputs and buttons, meaningful error and empty states, and clear feedback. Keep source data separate from the rendered DOM. Re-rendering a list should remove obsolete elements and safely create new items; preserving useful focus is important. Test with unexpected input and long course labels.

The example filters a fictional list of courses whenever search text changes. It renders an empty message if no result matches. Try "css", an uppercase query and a query that matches nothing. Your project should add a second meaningful interaction, such as category filters or favourites, while keeping behaviour understandable. Document limitations and demonstrate one new requirement during technical defence.

### Build around data, state and rendering

A small application should solve a defined user problem. A course directory has data (course records), state (search query, category and selected items), actions (search or filter changes) and a render function that derives the visible results. Avoid storing duplicated derived state that can become inconsistent.

Start with one working feature before adding complexity. Filter source records without mutating them unless mutation is intended. Make empty results clear, add understandable controls and maintain helpful focus. Use safe DOM APIs to insert user text. Keep calculations independently testable.

### Review product behaviour

Define acceptance criteria: case-insensitive search, category filtering, no-results feedback, keyboard access and responsive layout. Test all relevant combinations. Handle long titles and missing records deliberately. If adding local persistence, do not store secrets; consider storage limitations and privacy.

Present a README with setup, feature behaviour, known limitations and tests. During defence, modify a filter or add a new record, then show the result. This demonstrates transfer beyond copying a tutorial.

### Key terms

- **State** — Current application information that changes over time.
- **Derived data** — Computed view of source data and state.
- **Render** — Generate UI from current data and state.

### Worked example and reasoning

```javascript
const courses=[{name:'HTML Basics',type:'Structure'},{name:'CSS Grid',type:'Style'},{name:'CSS Focus',type:'Style'}];
function matching(query,category){
 const q=query.trim().toLowerCase();
 return courses.filter(c=>c.name.toLowerCase().includes(q) && (category==='All'||c.type===category));
}
console.log(matching('CSS','Style').length);
```

**Expected result:** 2 matching records.

1. Normalise the search text.
2. Require both a name match and selected category (or All).
3. Render matches or a clear empty-result message.

### Concept illustration — Interactive course directory

Type a search query and change the category; the result count updates from the same immutable data.

Fixture: HTML Basics (Structure), CSS Grid and CSS Focus (Style), JavaScript APIs (Logic). Search CSS + Style returns two; an unknown query returns zero.

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<h1>Course directory</h1><label for="search">Search courses</label><input id="search" type="search"><p id="count" role="status"></p><ul id="results"></ul>
```

```css
input{padding:.5rem;max-width:100%;} li{padding:.35rem;}
```

```javascript
const data=["HTML Essentials","CSS Grid","JavaScript APIs","CSS Accessibility"];const input=document.querySelector("#search");function render(){const query=input.value.trim().toLowerCase();const items=data.filter(s=>s.toLowerCase().includes(query));const list=document.querySelector("#results");list.replaceChildren();for(const name of items){const li=document.createElement("li");li.textContent=name;list.append(li);}document.querySelector("#count").textContent=items.length?items.length+" courses found":"No matching courses";}input.addEventListener("input",render);render();
```

### Study independently

**Try it:** Extend the original directory example with a category filter and an empty state. Test upper-case search, blank and unmatched inputs.

**Common misconception:** Do not show 'No results' by deleting the original dataset.

**Debugging check:** Test uppercase, blank, no-match and category changes. Confirm the original records stay unchanged.

**Real-world application:** Application developers build catalogue, task and dashboard interfaces from reusable data, state and rendering logic.

**Recall question:** Search is blank and the category filter is Style. What should appear?

<details><summary>Show explanation</summary>

All Style records; blank search does not mean no match.

</details>

### Independent laboratory (assessment contract unchanged)

Build an original interactive course directory, task app or mini dashboard. Include two meaningful interactions and test both ordinary and exceptional states.

- [ ] Separate dataset, state, logic and rendering.
- [ ] Support at least two useful user actions.
- [ ] Provide empty/error feedback and keyboard access.
- [ ] Document tests, limitations and an independent modification.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting)

