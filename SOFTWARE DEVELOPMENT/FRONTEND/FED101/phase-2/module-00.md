# Module 00 — Web and browser fundamentals

FED101 teaching edition 2.0.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

## W00 — How the web works

**Learning outcome:** Explain the browser, server, URL, request, response, and the separate jobs of HTML, CSS and JavaScript.

### Foundation notes

A website is a collection of resources that a browser can retrieve and display. A URL identifies a resource; its scheme (such as HTTPS), host and path tell the browser how and where to request it. DNS helps translate a host name into an address. The browser sends an HTTP request, and a server returns a response containing a status and usually data. A 200 status commonly means success; 404 means the requested resource was not found. HTTPS protects data in transit, but it does not guarantee that every website or response is trustworthy.

HTML describes the content and meaning of a page, CSS controls presentation, and JavaScript provides programmable behaviour. The browser parses HTML into a document object model (DOM), applies CSS, lays out elements and paints the result. JavaScript may respond to events and change the DOM. The front end runs in the user's browser; a server-side application manages trusted operations and persistent data.

In a BIH learning portal, the browser displays a course card, CSS adapts it to a phone, and JavaScript toggles the details. A real enrolment still needs a validated server request. The local preview below deliberately has no backend; clicking its button changes only the page. Inspect the three sources and predict the result before running.

### Follow a web request

A browser is a client: it initiates communication. An origin combines scheme, host and port. In https://learn.example.test/courses/html, https is the scheme, learn.example.test is the host and /courses/html is the path. DNS resolves the host; an HTTPS connection transports an HTTP request securely. The server can respond with an HTML document, JSON data, an error or a redirect.

A GET request typically reads a resource; a POST commonly sends data for a state-changing operation. A 200 response indicates success, a 404 indicates a resource was not found, and a 500 indicates an unexpected server error. Status and response content are different: a response can arrive successfully at the network layer yet contain a 404.

### From response to visible interface

The browser parses HTML into the DOM, loads permitted resources, applies CSS and paints a layout. JavaScript can subscribe to an event and update the DOM without a new full page navigation. It can also request data later. This explains why viewing a page source and inspecting the DOM are not identical: scripts can change the live document.

An online enrolment application must validate permissions and data on its server. A client can be modified by its user. HTTPS protects the transport, not the correctness of data or permissions. In DevTools, the Network tab shows the URL, method and status; the Elements tab shows the DOM; the Console shows script messages and errors.

### Key terms

- **Client** — Program requesting a resource.
- **Server** — Program receiving requests and sending responses.
- **HTTP status** — Numeric code describing the result of an HTTP request.
- **DOM** — Tree representing document elements.

### Worked example and reasoning

```text
GET /courses/html HTTP/1.1
Host: learn.example.test

HTTP/1.1 200 OK
Content-Type: text/html

<h1>HTML course</h1>
```

**Expected result:** Browser displays the heading HTML course; the status is 200.

1. Separate the request line from the response status line.
2. Identify the path and host: the path selects the resource, while the host identifies the server.
3. Content-Type describes the returned representation. The browser interprets the HTML body.

### Concept illustration — Trace the request and response

Choose each stage to see where the information changes.

**1 · Resolve address**

The browser identifies the host and resolves an address.

| Component | Value |
|---|---|
| URL | https://learn.example.test/courses |
| DNS | Host → IP address |
| Request | Not yet sent |

**2 · Request**

The client sends a request for the path on the server.

| Component | Value |
|---|---|
| Browser | GET /courses |
| HTTPS | Protected transport |
| Server | Find resource |

**3 · Response**

A response may contain an HTTP success or error status.

| Component | Value |
|---|---|
| Server | 200 OK |
| Body | HTML document |
| Browser | Parse HTML |

**4 · Render**

HTML provides structure, CSS changes appearance, JS responds to events.

| Component | Value |
|---|---|
| DOM | Course heading |
| CSS | Card layout |
| JavaScript | Handle click |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>BIH workshop</h1><p id="status">Registration information</p><button id="toggle">Show details</button></main>
```

```css
main { max-width: 28rem; margin: 1rem auto; padding: 1rem; border: 2px solid #147a83; border-radius: 12px; } button { padding: .6rem; }
```

```javascript
document.querySelector("#toggle").addEventListener("click", () => { document.querySelector("#status").textContent = "Saturday: HTML workshop."; });
```

### Study independently

**Try it:** Open a public page in your own browser. Find one document request and one stylesheet in Network. Record their status and type without recording sensitive headers.

**Common misconception:** A browser alert saying 'Saved' does not demonstrate that server data changed.

**Debugging check:** Inspect the actual response and reload the page to investigate persistence; avoid exposing credentials in screenshots.

**Real-world application:** A front-end developer uses Network and Elements to isolate whether a dashboard failure is a request problem, an incorrect response, or a rendering problem.

**Recall question:** A request returns a 404 with an HTML error page. Did the connection necessarily fail?

<details><summary>Show explanation</summary>

No. The server responded; the requested resource was not found. Distinguish HTTP status from network failure.

</details>

### Independent laboratory (assessment contract unchanged)

Build a workshop information card with HTML structure, CSS presentation and a JavaScript details button. Explain what happens locally and what would require a server.

- [ ] Use a meaningful heading and button.
- [ ] Change the card styling independently of its content.
- [ ] Make the button update text without reloading.
- [ ] Explain request/response and why local changes do not register a learner.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/How_the_web_works)

