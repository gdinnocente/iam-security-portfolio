# CareConnectLite — student health scheduling prototype

**Course:** IT299 IT Integrative Project, Purdue University Global (2026)  
**Academic team role:** Business Analyst

## Problem and scope

The team designed a lightweight healthcare scheduling prototype to replace manual appointment scheduling and paper intake workflows. The design separated student, clinic staff and administrator roles and used mock data only.

## My individual contributions

- Identified stakeholders and helped define functional and non-functional requirements.
- Developed the clinic staff dashboard and JavaScript appointment-detail behavior, including appointment ID, time, status, type, major and mock symptoms.
- Prepared a test plan, test cases, expected results, testing scope and acceptance criteria.
- Participated in code review and prototype testing.

The team's other members contributed scheduling, intake, login, system design and integration testing. This case study does not claim sole authorship of the full application.

## Access-control testing

The original academic test plan documented two completed baseline checks:

| Test | Expected result | Documented outcome |
|---|---|---|
| Student attempts to open clinic dashboard | Denied | Pass: student denied dashboard access |
| Clinic staff opens clinic dashboard | Permitted | Pass: staff reached dashboard |

Further planned cases covered appointment details, scheduling, required-field validation and page integration. Those planned cases are not represented here as individually completed tests.

## Portfolio demonstration

[Open the dashboard source](careconnectlite-demo.html). This standalone portfolio adaptation of my academic dashboard contribution demonstrates simulated role selection, staff-only UI behavior and viewing fictional appointment details. Download and open the HTML file locally to run it.

This is a **client-side educational demonstration**. It does not authenticate users, enforce server-side authorization, store real health information, or implement MFA or production encryption. For a production healthcare system, server-side role and object authorization, secure sessions, MFA, encryption, audit logging, testing and privacy/compliance review would be necessary.

## Related documentation

The original coursework included a staff dashboard wireframe, code review, requirements, and role-based test plan. This case study focuses on my contribution; teammates' code and original assignment materials are not included. See the [portfolio context](README.md#portfolio-context) for the origin of the standalone demonstrations.
