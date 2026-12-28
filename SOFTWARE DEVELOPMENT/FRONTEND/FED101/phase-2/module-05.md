# Module 05 — Integrated capstone

FED101 teaching edition 2.0.0-rc.1. The V1 assessment contract, lesson IDs and criteria remain unchanged.

## P01 — Integrated front-end capstone

**Learning outcome:** Deliver and defend an original responsive, accessible application using HTML, CSS, JavaScript and Git.

### Foundation notes

A capstone demonstrates transfer: apply foundation skills to a new brief without reproducing an existing commercial interface. Choose a problem with identifiable users, such as a learning resource catalogue, community event directory or inventory dashboard. Define acceptance criteria before implementation. Use fictional or consented data only.

Plan the document structure, reusable components, data model and interaction states. Implement semantic HTML, responsive CSS and JavaScript behaviour; for an API-backed experience, use a deterministic fixture and mock error and empty states. Keep non-essential framework libraries out of FED101: the focus is browser fundamentals. Ensure the application remains understandable on mobile, keyboard and larger text settings.

Prepare a source repository with setup steps, meaningful commits, test cases, accessibility checks and known limitations. Demonstrate the app and perform an independently requested live modification. Code output and self-reported tests alone are not proof of competence. An assessor evaluates working behaviour (60 marks), technical defence (30) and documentation (10). A passing mark requires at least 70 overall and 60% in every dimension; practice is formative. Complete prior labs and knowledge sets before capstone submission.

### Define an independent engineering brief

Choose an original small application for a real user problem, such as a learning directory, event finder or inventory view using fictional data. Start with problem statement, stakeholders, functional requirements and acceptance criteria. Identify data shape, interactions, loading/empty/error cases and the layout constraints.

Plan meaningful HTML, flexible CSS and JavaScript state/render boundaries. Keep framework libraries out of this foundation capstone unless specifically instructed otherwise. Use native controls, text status and safe rendering. If simulating an API use a deterministic fixture; keep real credentials and personal data out of client code and evidence.

### Evidence, defence and transfer

Test the typical flow, invalid inputs, empty and error outcomes, narrow and wide widths, zoom and keyboard interaction. A README should state setup steps, design tradeoffs, data assumptions, known limitations, test evidence and any material assistance. A clear commit history supports independent review.

During technical defence, expect to adapt the project to a new small requirement rather than simply repeat a prepared demonstration. The assessed capstone is gated by prior competencies and independent review. Public example results cannot award a grade. Professional readiness is a combination of working behaviour, explanation and reliable documentation.

### Key terms

- **Capstone** — Integrated project demonstrating transfer of prior skills.
- **Technical defence** — Independent explanation and adaptation of an implementation.
- **Rubric** — Defined assessment dimensions and standards.

### Worked example and reasoning

```text
Requirement: filter workshops by topic and name.
Acceptance: query 'css' shows matching workshops case-insensitively.
Edge case: unmatched query shows a visible 'No workshops found' status.
Evidence: test matrix, mobile screenshot, README, and commit demonstrating implementation.
```

**Expected result:** A testable requirement linked to evidence, not just a visual claim.

1. Specify behaviour before implementation.
2. Express observable success and exceptional state.
3. Record reproducible evidence and explain limitations.

### Concept illustration — Plan and review a capstone

Choose a project phase and inspect its expected evidence.

**Problem framing**

Choose one original project and define scope.

| Component | Value |
|---|---|
| User | Learner |
| Problem | Find relevant resources |
| Criteria | Search + responsive + accessible |

**Implementation**

Connect structure, style, data and interaction.

| Component | Value |
|---|---|
| HTML | Meaningful regions |
| CSS | Flexible components |
| JS | State → render |

**Verification**

Review varied data, responsive layout and keyboard interaction.

| Component | Value |
|---|---|
| Normal | Matching query |
| Edge | No matches / error |
| Evidence | Test matrix |

**Technical defence**

Show understanding by adapting the implementation independently.

| Component | Value |
|---|---|
| Practical | /60 |
| Defence | /30 |
| Documentation | /10 |

**Review outcome**

The official result depends on the independent assessor and prior competency gates.

| Component | Value |
|---|---|
| Practice | Formative only |
| Capstone | Independent submission |
| Qualification | BIH confirmation |

### Editable browser example

Use the body fragment with CSS and JavaScript in a standalone local document, or run the existing tracker preview.

```html
<main><h1>Capstone planning board</h1><label><input type="checkbox" class="check"> Document structure</label><br><label><input type="checkbox" class="check"> Responsive layout</label><br><label><input type="checkbox" class="check"> Interaction and testing</label><p id="status" role="status">0 of 3 planning checks</p></main>
```

```css
label{display:inline-block;margin:.5rem 0;} #status{font-weight:600;}
```

```javascript
document.querySelector("main").addEventListener("change",()=>{const n=document.querySelectorAll(".check:checked").length;document.querySelector("#status").textContent=n+" of 3 planning checks (not grades)";});
```

### Study independently

**Try it:** Write a one-page problem brief with three functional and three non-functional requirements. Plan acceptance tests before implementing your independent capstone.

**Common misconception:** A project that builds or looks polished is not necessarily independently understood.

**Debugging check:** Compare actual results against acceptance criteria; record failures honestly and demonstrate a new requirement.

**Real-world application:** A junior front-end candidate uses the capstone as reviewable portfolio evidence of problem-solving, accessibility and collaboration.

**Recall question:** Why should acceptance criteria be written before implementing?

<details><summary>Show explanation</summary>

They define the intended result, guide tests and make review more objective.

</details>

### Independent laboratory (assessment contract unchanged)

Build an original multi-section application, with at least two useful interactions, responsive layout, an offline/mock data source and documented tests. Provide a source repository and live technical defence.

- [ ] Meet a precisely defined problem and acceptance criteria.
- [ ] Demonstrate semantic HTML, responsive CSS and accessible JavaScript states.
- [ ] Test typical, boundary, invalid, empty and error cases; document keyboard and mobile tests.
- [ ] Provide Git history, README, limitations, disclosures and defend a new live requirement.

[Reference reading](https://developer.mozilla.org/en-US/docs/Learn_web_development)

