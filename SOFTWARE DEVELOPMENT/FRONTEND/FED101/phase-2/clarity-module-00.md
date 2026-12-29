# Web and browser fundamentals

[Simple English lesson index](clarity.md)

## How the web works

A browser asks for a page. A server sends a response. HTML, CSS and JavaScript work together to display the page.

### The journey of a web request

Follow the request from address to visible page.

**Request and response**

**URL** (/learn/fed101/) → **DNS** (Find server address) → **Server** (Return status and HTML) → **Browser** (Build and display page)

DNS finds the address; HTTP carries the request and response.

### What each web language adds

Switch layers and compare the same course card.

**HTML only**

Layout: one-column model

| Region | Content | Detail |
|---|---|---|
| full | Course title | HTML foundations |
| full | Description | Study HTML |
| full | Button | Show details |

The title, text and button exist even without styling.

**HTML + CSS**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | HTML foundations | Course card |
| tile | Description | Study HTML |
| action | Show details | Styled button |

CSS arranges and styles the content.

**All three**

Layout: two-column model

| Region | Content | Detail |
|---|---|---|
| wide | HTML foundations | Course card |
| tile | Lesson details | Saturday, 09:00 |
| action | Hide details | State changed |

JavaScript changes the interface after a click.

### From a URL to a webpage

Imagine opening a BIH course. The URL is the address of the resource you want. HTTPS is the scheme, the host is the website name, and the path identifies a page.

DNS helps the browser find the server's address. The browser sends an HTTP request. The server returns a response with a status code and usually content. 200 means the request succeeded; 404 means the requested resource was not found. HTTPS protects the connection, but it does not prove that a website is trustworthy.

### Three parts of a front end

HTML gives the page its content and structure. CSS changes its appearance and layout. JavaScript makes the page respond to actions, such as opening a menu.

The browser builds a DOM (a tree of page elements), works out styles and positions, then draws the page. A back end handles trusted operations such as checking a login or saving an enrolment. A local teaching preview cannot enrol a learner.

### Key terms

- **Browser**: A program that requests and displays web resources.
- **Server**: A system that responds to requests.
- **HTTP**: Rules for exchanging requests and responses.
- **DOM**: A tree of objects representing a webpage.

### Workplace application

A learner clicks a course link. The server sends the lesson content; the browser shows the title and opens a menu with JavaScript.

### Self-check

If the server replies 404, what does that mean?

<details>
<summary>Show explanation</summary>

The requested resource was not found. It does not necessarily mean the whole server is down.

</details>

---

