# Project Report — Scissors & Comb (RandevuBudur)

> **Living Document:** Maintained continuously across Sprint 0 and Sprints 1–3 following the course documentation template (Sections A–I).

---

## A. General Information

* **Project Title:** Scissors & Comb — Smart Appointment Management System (RandevuBudur)
* **Course:** Software Development Methodologies (2026–2027)
* **Date:** 23 October 2026 (Sprint 0 Baseline)
* **Team Members (Instructor-approved 2-member team):**
  * **Kaan Ozdemir** (73973) — GitHub: `@keanozdemir`
  * **Mehmet Celik** (55892) — GitHub: `@mehmet65celik`
* **Repository Link:** https://github.com/mehmet65celik/appointment-system *(Public)*
* **Issue Board Link:** https://github.com/users/mehmet65celik/projects/2 *(Public)*
* **Current Version / Milestone:** Sprint 0 Baseline (`Checkpoint 01`)

---

## B. Problem and Scope

### Problem Statement
In small service businesses such as *Scissors & Comb Barbershop* (Kadıköy), appointments are handled manually via phone calls and WhatsApp messages. This causes frequent interruptions during haircuts, accidental double-booking errors, and lost customers when inquiries arrive outside operating hours.

### Product Goal
Deliver a simple, reliable, responsive web-based appointment management system where a small barbershop can manage its services and daily schedule, and customers can view real-time available time slots and book conflict-free appointments in under 1 minute without calling the shop.

### Target Users & Intended Value
* **Business Owner (Barış Usta):** Configures services, durations, and working hours; monitors the daily schedule; and updates appointment statuses (*Completed*, *No-Show*, *Cancelled*).
* **Customer (Caner Sever):** Browses services and real-time open slots, books conflict-free appointments, receives a unique confirmation code, and securely looks up or cancels eligible reservations online.

### Candidate Idea Selection (Lab 01)
| Candidate Idea | User Value | Semester Scope | Demonstrability | Decision |
|---|---|---|---|---|
| **1. Scissors & Comb (Barbershop Booking)** | High — eliminates phone interruptions & double-bookings | Well-bounded (single shop, clear rules) | High — live booking, conflict rejection, admin view | **Selected** |
| **2. Campus Event Aggregator** | Medium — overlaps with social media/portals | Medium — requires external moderation | Medium — depends on external organizers | Rejected |
| **3. Personal Expense Tracker** | Medium — crowded free app market | High risk of scope creep | Medium — repetitive manual demo data | Rejected |

### Assumptions
* Users access the system via modern desktop or mobile web browsers.
* A 5-minute temporary slot hold reduces collisions during checkout, while final booking persistence enforces a strict server-side availability check.
* The system serves a single physical barbershop with one unified schedule.

### Explicit Exclusions (Out of Scope)
* Online credit card / payment gateways (all payments happen in-person).
* Paid third-party SMS / WhatsApp APIs (confirmations shown on-screen / simulated).
* Native iOS / Android mobile apps (responsive web app only).
* Multi-branch / multi-staff scheduling.

---

## C. Requirements

### Prioritized Product Backlog & Acceptance Criteria

*Oversized booking functionality was explicitly split into independently demonstrable stories (Search, Create, Confirm, Lookup, Cancel).*

| Priority | Story / Backlog Item | User Story & Acceptance Criteria (with Examples) |
|---|---|---|
| **P1** | View services & operating hours | **As a** customer, **I want** to see offered services, durations, and opening hours **so that** I can pick the right service.<br>• Displays service name, duration (e.g., *Beard Trim & Skin Care — 45 min*), and shop hours.<br>• Unavailable/disabled services are hidden from booking. |
| **P2** | Search available time slots | **As a** customer, **I want** to view only open slots matching my selected service duration **so that** I can pick a valid time.<br>• Returned slots fit completely inside working hours and never overlap confirmed bookings.<br>• Example: If 14:00–14:45 is booked, a 45-min search does not offer 14:00 or 14:15.<br>• When no slots remain for a date, a clear empty-state message is shown. |
| **P3** | Create conflict-free booking | **As a** customer, **I want** to book an available slot without calling **so that** my time is reserved immediately.<br>• Valid name, phone format, service, and open slot create a confirmed reservation.<br>• Concurrent requests for the exact same slot succeed for only one user; the second receives a clear conflict error.<br>• Missing or invalid fields are rejected with descriptive feedback. |
| **P4** | Display confirmation code | **As a** customer, **I want** a unique confirmation code immediately after booking **so that** I can verify or manage my appointment later.<br>• System generates a unique code (e.g., `SC-1001`) shown on the confirmation screen.<br>• Code is stored alongside the reservation record. |
| **P5** | Owner daily calendar & status updates | **As the** business owner, **I want** to view today's schedule chronologically and update statuses **so that** I can manage daily operations.<br>• Owner panel requires authentication.<br>• Owner can mark bookings as *Completed*, *No-Show*, or *Cancelled*.<br>• Marking a future booking *Cancelled* immediately releases its slot for new bookings. |
| **P6** | Secure appointment lookup | **As a** customer, **I want** to look up my upcoming appointment using my phone number and confirmation code **so that** others cannot view my booking.<br>• Lookup requires matching both phone number and confirmation code.<br>• Invalid combinations return a generic "Appointment not found" message. |
| **P7** | Self-cancellation (2-hour rule) | **As a** customer, **I want** to cancel an upcoming booking online if my plans change **so that** the slot is freed for others.<br>• Example: For a 14:00 booking, cancellation at 11:59 succeeds and releases the slot.<br>• Example: Cancellation at 12:01 (<2 hours before start) is rejected with instructions to call the shop. |

### Measurable Non-Functional Requirements (Quality Scenarios)
1. **Performance (Slot Search):** Under a simulated load of 10 concurrent users and 500 stored appointments, **95% of slot-availability queries complete in under 2.0 seconds**.
2. **Data Integrity (Zero Double-Booking):** Under concurrent booking attempts targeting the same slot, **0% of overlapping confirmed bookings** are persisted (100% of conflicting requests are rejected deterministically).
3. **Usability (Speed to Book):** A first-time customer completes the end-to-end flow (service selection → slot selection → confirmation code) in **under 60 seconds** without external help.
4. **Security & Privacy:** Owner schedule endpoints require valid authentication; customer lookup/cancellation requires both **phone number and confirmation code** (preventing unauthorized cancellation by phone number alone).
5. **Accessibility:** All core customer booking controls can be navigated and submitted using **keyboard only** (`Tab`, `Shift+Tab`, `Enter`, `Esc`).

### Backlog Changes & Rationale Log
* **23 Oct 2026 — Security refinement (Journey 3 / P6):** Changed customer lookup from *phone number only* (Lab 01 draft) to *phone number + confirmation code* so third parties cannot cancel someone else's appointment knowing only their phone number.
* **23 Oct 2026 — Story splitting (P6 → P6 & P7):** Split combined *"lookup and cancellation"* into separate backlog items so each can be implemented, tested, and demonstrated independently.

---

## D. Domain and Design

### Domain Glossary
| Term | Definition |
|---|---|
| **Service** | A bookable barbershop offering with a name, fixed duration in minutes, and active flag (e.g., *Haircut — 30 min*). |
| **Operating Hours** | Daily opening and closing times during which slots can be scheduled. |
| **Time Slot** | A continuous interval `[start_time, end_time)` matching a service's duration within operating hours. |
| **Conflict / Overlap** | Two non-cancelled appointments whose intervals satisfy `start_A < end_B` and `start_B < end_A`. |
| **Confirmation Code** | A unique alphanumeric token (e.g., `SC-1001`) issued upon booking confirmation to verify customer identity during lookup/cancellation. |
| **Temporary Hold** | A short 5-minute soft lock during checkout to reduce race conditions before final server-side validation. |
| **Appointment Status** | Lifecycle state of a booking: `CONFIRMED`, `COMPLETED`, `CANCELLED`, or `NO_SHOW`. |

### Core Use-Case View
* **Customer:** Browse Services → Search Open Slots → Create Booking → View Confirmation Code → Secure Lookup → Self-Cancel (≥2h prior).
* **Business Owner:** Sign In → View Daily Schedule → Update Appointment Status (`COMPLETED` / `NO_SHOW` / `CANCELLED`).

### Architecture Sketch (Sprint 0 Baseline)
The system uses a simple, layered monolithic web architecture with a clean separation between HTTP routing, domain booking rules, and persistence—avoiding unnecessary microservices or over-engineered boundaries.

```text
+-----------------------------------+
|  Browser (Desktop / Mobile Web)   |
|  Customer Booking & Owner Views   |
+-----------------+-----------------+
                  | HTTP / JSON (REST where needed)
                  v
+-----------------------------------+
|    Web / API Layer (src/app.py)   |
|  Routing, Input Validation, Auth  |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
|  Domain Layer (src/booking.py)    |
|  Slot Calculation, Overlap Guard, |
|  2-Hour Cancellation Policy       |
+-----------------+-----------------+
                  |
                  v
+-----------------------------------+
|  Storage Layer (In-Memory -> SQL) |
|  Services, WorkingHours, Bookings |
+-----------------------------------+
```

### Initial Domain Entities
* **`Service`:** `id`, `name`, `duration_minutes`, `active`
* **`Appointment`:** `id`, `service_id`, `start_time`, `end_time`, `customer_name`, `customer_phone`, `confirmation_code`, `status`
* **`WorkingHours`:** `day_of_week`, `open_time`, `close_time`

### Risk Register & Evidence Plan
| Category | Risk | Mitigation & Early Evidence Activity |
|---|---|---|
| **Product** | Booking flow feels slower or harder than WhatsApp. | Validate wireframes and Sprint 1 vertical slice with 3–5 peers; target <60 seconds completion. |
| **Technical** | Concurrent booking requests create double-bookings. | Enforce deterministic overlap check in domain layer (and DB constraint later); cover with automated unit tests from Sprint 0. |
| **Organizational** | Illness or exams in a 2-member team could halt a sprint. | 12-hour blocker escalation rule, small vertical stories, documented setup, and shared code reviews. |

### Architecture Decision Record (ADR-01)
* **Decision:** Build a single layered Python web application (starting with Python standard library in Sprint 0, ready for SQLite persistence in Sprint 1) instead of microservices.
* **Alternatives Considered:** Separate React + Node.js microservices; Spring Boot + external PostgreSQL cluster.
* **Consequences:** Minimal setup friction for a 2-member team, instant CI feedback, zero infrastructure overhead; easily refactored if additional persistence/UI tooling is needed in Sprints 1–2.

---

## E. Process

### Method Choice & Rationale: Scrum with XP Practices
We selected **Scrum with Extreme Programming (XP) practices** rather than pure predictive delivery or plain Kanban:
* **Why Scrum:** Gives a predictable cadence across three implementation sprints with clear Product Goal, Sprint Goals, transparent Product Backlog, Reviews, and Retrospectives (empiricism: inspect and adapt).
* **Why XP Practices:** With a **2-member team**, engineering discipline is critical to avoid rework. We adopt **Pair Programming** (during Saturday sessions and blockers), **Automated Unit Testing**, **Continuous Integration (GitHub Actions)**, **Small Releases (Vertical Slices)**, and **Collective Code Ownership** via mandatory Pull Request reviews.

### Team Working Agreement
* **Team Structure & Accountabilities:**
  * **Kaan Ozdemir (`@keanozdemir`):** Scrum Master (initial), Lead Backend & DevOps; Report Sections A, B, E.
  * **Mehmet Celik (`@mehmet65celik`):** Product Owner (initial), Lead Frontend, QA & UX; Report Sections C, D, F.
  * Both members jointly maintain Sections G, H, I, perform PR reviews, and demo increments.
* **Role Rotation:** Facilitation and note-taking alternate every sprint (**Sprint 0 & 2:** Kaan facilitates / Mehmet takes notes; **Sprint 1 & 3:** Mehmet facilitates / Kaan takes notes).
* **Communication & Cadence:**
  * **Discord:** Daily async updates and pair-programming calls.
  * **WhatsApp:** Urgent blockers only.
  * **Weekly Core Session (Planning / Review / Retro / Pairing):** Saturdays, **17:00–20:00 CET**.
  * **Async Check-in:** Mid-week updates on Discord (done / next / blockers).
* **Decision-Making & Tie-Breaker:** Consensus first. If deadlocked after 15 minutes, PO accountability (Mehmet) decides scope/UX; Backend/DevOps lead (Kaan) decides technical/CI choices. High-risk disagreements are resolved by a 1-hour spike/prototype.
* **Blocked Work & Absences:** Blockers >12 hours are posted on Discord for pairing. Planned absences require 24h notice and a WIP push to the active branch.
* **Branch & Review Policy:** `main` is protected by GitHub Ruleset `main-protection` (no direct pushes; minimum **1 teammate approval** required; CI checks must pass). Branch naming: `feature/<name>`, `fix/<name>`, `docs/<name>`.

### Board Workflow
Issues move across https://github.com/users/mehmet65celik/projects/2 through five columns:
1. **`Backlog`** — Prioritized future stories not yet committed to the active sprint.
2. **`Todo`** — Committed stories ready for the current sprint (meet Definition of Ready).
3. **`In Progress`** — Actively being implemented on a linked feature branch.
4. **`In Review`** — Pull Request opened, CI running/passing, awaiting teammate approval.
5. **`Done`** — PR approved, merged to `main`, CI green, and Definition of Done verified.

### Definition of Done (DoD)
A backlog item is **Done** only when all criteria are satisfied:
* [ ] All item Acceptance Criteria are implemented and verified (including edge/error cases).
* [ ] Code is developed on a linked branch and merged into `main` via a **reviewed & approved Pull Request**.
* [ ] Automated tests exist for core logic and **all tests pass locally and in GitHub Actions CI**.
* [ ] Setup instructions or Living Report sections affected by the change are updated.
* [ ] No secrets, credentials, or real personal data are present in the commit.

### Sprint 0 Summary, Review & Retrospective
* **Sprint 0 Goal:** Align on Product Goal, requirements, working agreement, method choice, and deliver a runnable skeleton with automated testing and CI merged via a reviewed PR.
* **Completed Work:** Public repo & `main-protection` ruleset; Public GitHub Projects board with 5 workflow columns; Living Report (Sections A–I baseline); prioritized & split backlog (Issues #1–#8); runnable Python skeleton (`src/app.py`, `src/booking.py`); unit tests (`tests/test_booking.py`); GitHub Actions CI workflow (`.github/workflows/ci.yml`); first reviewed PR.
* **Sprint 0 Review Findings:** Customer cancellation originally relied only on phone number; team identified this privacy risk during Sprint 0 review and updated P6 to require phone + confirmation code. Splitting booking into smaller stories clarified Sprint 1 scope.
* **Sprint 0 Retrospective & Concrete Action for Sprint 1:**
  * *What went well:* Fast agreement on domain scope, clear board columns, and clean branch protection setup.
  * *What slowed us down:* Initial repository ownership/invitation confusion and keeping Lab 01/02 notes split across separate documents before consolidating into one living report.
  * **Action to try in Sprint 1:** Keep **all** documentation updates strictly inside `docs/report.md` in the same PR as each feature, and keep every Sprint 1 PR small (<200 lines) so reviews finish within 24 hours.

### Sprint 1 Plan (Next Iteration — Vertical Slice)
* **Sprint 1 Goal:** Deliver the first end-to-end vertical slice where a customer can view barbershop services, search open time slots, and create a conflict-free appointment receiving a confirmation code.
* **Selected Backlog Items:** **P1** (View services & hours), **P2** (Search available slots), **P3** (Create conflict-free booking), **P4** (Display confirmation code).

### Sprint Tracking Table (Sprints 1–3)
| Sprint | Sprint Goal | Planned | Done | Incomplete | Review Evidence | Retro Action & Outcome |
|---|---|---|---|---|---|---|
| **Sprint 1** | End-to-end conflict-free customer booking slice (P1–P4) | Issues #2–#5 | Pending Sprint 1 | Pending Sprint 1 | Pending Sprint 1 | Trying: single living report & small PRs |
| **Sprint 2** | Planned after Sprint 1 Review | Pending | Pending | Pending | Pending | Pending |
| **Sprint 3** | Planned after Sprint 2 Review | Pending | Pending | Pending | Pending | Pending |

---

## F. Implementation and Quality (Sprint 0 Baseline)

* **Technology Stack:** Python 3 (standard library `http.server` + `unittest`) for Sprint 0 zero-dependency skeleton; planned expansion with persistent storage (SQLite) and responsive HTML/JS UI in Sprint 1.
* **Key Modules:**
  * `src/booking.py` — Domain service managing barbershop services, time-slot conflict checks, and unique confirmation code generation.
  * `src/app.py` — Minimal HTTP server exposing `/`, `/health`, and `/api/services`.
  * `tests/test_booking.py` — Automated unit tests validating successful booking creation, confirmation code generation, and rejection of overlapping/conflicting bookings.
* **CI/CD Pipeline:** `.github/workflows/ci.yml` triggers automatically on every push and Pull Request to `main`, executing `python -m unittest discover -s tests -v`.
* **Known Limitations (Sprint 0):** Storage is currently in-memory; owner authentication and full booking UI are scheduled for Sprints 1–2.

---

## G. Evaluation
Sprint 0 established a verifiable baseline: working runnable skeleton, green automated CI test suite, protected `main` branch, and traceable backlog. Product and flow evaluation will be recorded incrementally at Sprint 1–3 Reviews.

---

## H. Individual Contributions (Sprint 0 Log)
* **Mehmet Celik (`@mehmet65celik`):** Created and configured the public GitHub repository, `main-protection` ruleset, and GitHub Projects board (`Scissors & Comb Board`); refined product backlog, acceptance criteria, and user journeys; authored Sprint 0 setup PR (skeleton, report, tests, CI).
* **Kaan Ozdemir (`@keanozdemir`):** Co-defined domain problem, technical concurrency risk strategy, and backend architecture; participated in working agreement and Scrum+XP process alignment; reviewed and approved the Sprint 0 setup Pull Request.

---

## I. References and Reproduction

### Sources
* Manifesto for Agile Software Development — https://agilemanifesto.org/
* Twelve Principles of Agile Software — https://agilemanifesto.org/principles.html
* The Scrum Guide — https://scrumguides.org/
* Atlassian Agile Coach (User Stories & Product Backlogs) — https://www.atlassian.com/agile

### Reproduction & Verification Steps
```bash
git clone [https://github.com/mehmet65celik/appointment-system.git](https://github.com/mehmet65celik/appointment-system.git)
cd appointment-system
python -m unittest discover -s tests -v
python -m src.app
```
Visit `http://localhost:8000/health` to confirm `{"status": "ok"}` and `http://localhost:8000/api/services` to inspect available barbershop services.
