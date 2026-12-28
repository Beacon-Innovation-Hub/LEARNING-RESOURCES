# Module 05 — Integrated capstone

FED101 · 1.0.0-rc.1

## P01 — Integrated front-end capstone

**Outcome:** Deliver and defend an original responsive, accessible application using HTML, CSS, JavaScript and Git.

A capstone demonstrates transfer: apply foundation skills to a new brief without reproducing an existing commercial interface. Choose a problem with identifiable users, such as a learning resource catalogue, community event directory or inventory dashboard. Define acceptance criteria before implementation. Use fictional or consented data only.

Plan the document structure, reusable components, data model and interaction states. Implement semantic HTML, responsive CSS and JavaScript behaviour; for an API-backed experience, use a deterministic fixture and mock error and empty states. Keep non-essential framework libraries out of FED101: the focus is browser fundamentals. Ensure the application remains understandable on mobile, keyboard and larger text settings.

Prepare a source repository with setup steps, meaningful commits, test cases, accessibility checks and known limitations. Demonstrate the app and perform an independently requested live modification. Code output and self-reported tests alone are not proof of competence. An assessor evaluates working behaviour (60 marks), technical defence (30) and documentation (10). A passing mark requires at least 70 overall and 60% in every dimension; practice is formative. Complete prior labs and knowledge sets before capstone submission.

### Worked example

Use the HTML body fragment with the CSS and JavaScript in a local HTML document. A full standalone document needs a doctype, head, title, viewport and body.

```html
<main><h1>Capstone planning board</h1><label><input type="checkbox" class="check"> Document structure</label><br><label><input type="checkbox" class="check"> Responsive layout</label><br><label><input type="checkbox" class="check"> Interaction and testing</label><p id="status" role="status">0 of 3 planning checks</p></main>
```

```css
label{display:inline-block;margin:.5rem 0;} #status{font-weight:600;}
```

```javascript
document.querySelector("main").addEventListener("change",()=>{const n=document.querySelectorAll(".check:checked").length;document.querySelector("#status").textContent=n+" of 3 planning checks (not grades)";});
```

### Independent laboratory

Build an original multi-section application, with at least two useful interactions, responsive layout, an offline/mock data source and documented tests. Provide a source repository and live technical defence.

- [ ] Meet a precisely defined problem and acceptance criteria.
- [ ] Demonstrate semantic HTML, responsive CSS and accessible JavaScript states.
- [ ] Test typical, boundary, invalid, empty and error cases; document keyboard and mobile tests.
- [ ] Provide Git history, README, limitations, disclosures and defend a new live requirement.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development)

