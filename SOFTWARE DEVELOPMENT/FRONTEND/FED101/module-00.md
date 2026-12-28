# Module 00 — Web and browser fundamentals

FED101 · 1.0.0-rc.1

## W00 — How the web works

**Outcome:** Explain the browser, server, URL, request, response, and the separate jobs of HTML, CSS and JavaScript.

A website is a collection of resources that a browser can retrieve and display. A URL identifies a resource; its scheme (such as HTTPS), host and path tell the browser how and where to request it. DNS helps translate a host name into an address. The browser sends an HTTP request, and a server returns a response containing a status and usually data. A 200 status commonly means success; 404 means the requested resource was not found. HTTPS protects data in transit, but it does not guarantee that every website or response is trustworthy.

HTML describes the content and meaning of a page, CSS controls presentation, and JavaScript provides programmable behaviour. The browser parses HTML into a document object model (DOM), applies CSS, lays out elements and paints the result. JavaScript may respond to events and change the DOM. The front end runs in the user's browser; a server-side application manages trusted operations and persistent data.

In a BIH learning portal, the browser displays a course card, CSS adapts it to a phone, and JavaScript toggles the details. A real enrolment still needs a validated server request. The local preview below deliberately has no backend; clicking its button changes only the page. Inspect the three sources and predict the result before running.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>BIH workshop</h1><p id="status">Registration information</p><button id="toggle">Show details</button></main>
```

```css
main { max-width: 28rem; margin: 1rem auto; padding: 1rem; border: 2px solid #147a83; border-radius: 12px; } button { padding: .6rem; }
```

```javascript
document.querySelector("#toggle").addEventListener("click", () => { document.querySelector("#status").textContent = "Saturday: HTML workshop."; });
```

### Independent laboratory

Build a workshop information card with HTML structure, CSS presentation and a JavaScript details button. Explain what happens locally and what would require a server.

- [ ] Use a meaningful heading and button.
- [ ] Change the card styling independently of its content.
- [ ] Make the button update text without reloading.
- [ ] Explain request/response and why local changes do not register a learner.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/How_the_web_works)

