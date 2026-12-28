# BDE101 — Module 00: Introduction to Backend Development

**Teaching release V1.1** · Beginner · 12 learning hours

The first teaching release: public study notes, deterministic scenario walkthroughs, guided self-study and ungraded knowledge checks. Formal member laboratories and assessments are planned for later releases.

| Lesson | Topic | Planned minutes |
|---|---|---:|
| 00.01 | [Introduction to software and web development](00.01-software-and-web-development.md) | 90 |
| 00.02 | [Frontend, backend and full-stack development](00.02-frontend-backend-fullstack.md) | 100 |
| 00.03 | [Client-server architecture](00.03-client-server-architecture.md) | 130 |
| 00.04 | [Internet fundamentals: IP, DNS, ports and HTTP/HTTPS](00.04-internet-http-https.md) | 140 |
| 00.05 | [APIs, web servers and application servers](00.05-apis-web-application-servers.md) | 130 |
| 00.06 | [Development environment, Linux terminal, Git and GitHub](00.06-development-environment-git-github.md) | 130 |
| | Total | 720 |

Each lesson includes objectives, original study notes, industry applications, a worked example, a scenario walkthrough (interactive on BIH Learning), a guided exercise, an independent challenge, four self-check questions with explanations, and a competency checklist.

## Module readiness project

**Investigate the request-response lifecycle of a simple web application**

Use your own isolated loopback server with public dummy files. Connect the six lessons by modelling a small learning service, tracing requests and recording your findings in a local Git repository. This is an optional readiness exercise, not a graded laboratory.

### Deliverables

- A short problem statement, functional requirement, non-functional requirement and two acceptance criteria.
- A component and request-response diagram identifying client, server, application and data store; distinguish the observed static server from the proposed dynamic system.
- A table recording the successful and missing-file local requests (URL components, method, status, and content type), with an explanation of a stopped-server connection failure.
- A proposed GET endpoint and response JSON for a fictional course service; document success and error behavior.
- A README, .gitignore and at least two meaningful local commits, with no credentials or personal data.

### Self-review

- [ ] Explain the role of each component and which parts were simulated rather than implemented.
- [ ] Explain why validation takes place on the server and why HTTPS alone does not authorize a user.
- [ ] Verify the local server was stopped and private files were never served.
- [ ] Check evidence is reproducible and no secret or virtual environment was tracked.

[Return to BDE101 curriculum](../README.md) · [Machine-readable content](module-00.json)
