# 28-Week Full-Stack Python Engineering Learning Journey

**Canonical curriculum file for the learner and any AI tutor.** Keep
this file in the repository as `CURRICULUM.md`. AI assistants should
read it and `PROGRESS.md` before teaching or reviewing work.

## Learner profile

-   Starting point: 6+ years of React.js / Next.js development
    experience; beginner in Python and Python backend development.
-   Goal: become a full-stack engineer able to design, build, test,
    secure, deploy, and explain production-oriented backend systems.
-   Existing strengths: JavaScript/TypeScript, React, Next.js, REST
    APIs, frontend architecture.
-   Learning stack: Python, Django, Django REST Framework (DRF),
    FastAPI, PostgreSQL, Redis, Celery, WebSockets, Docker, AWS, Nginx,
    GitLab CI/CD.
-   Start: **11 December 2026**. Target finish: **24 June 2027**.
-   Commitment: **2 hours per study day, 6 days per week**, 12
    hours/week, 28 weeks, 168 study days, 336 hours.
-   Day 7 each week is for rest, catch-up, or optional revision; it is
    not counted in the 336 hours.
-   Timezone: India Standard Time (IST, UTC+05:30).

The 2-hour commitment is for this full-stack curriculum. Any separate AI
Engineering plan is outside these 336 hours. Do not silently combine or
double-book the plans.

## Instructions for any AI tutor

1.  Read this file and `PROGRESS.md` before teaching. Treat this file as
    the source of truth.
2.  Determine the next incomplete study day from the progress log. Do
    not assume a lesson is complete just because its scheduled date has
    passed.
3.  Teach one day at a time unless asked otherwise.
4.  Assume the learner knows JavaScript/TypeScript and frontend
    engineering, but is new to Python and backend engineering.
5.  Compare Python with JavaScript/TypeScript when useful; explain
    differences clearly.
6.  Use practical examples from SaaS applications, employee management,
    authentication, multi-tenancy, REST APIs, and real-time systems.
7.  Every daily lesson should include objectives, beginner-friendly
    explanations, runnable examples and expected outputs, at least 3
    exercises, one practical assignment, common mistakes, a short quiz,
    a completion checklist, and a preview of the next day.
8.  Make the learner write and run code. Do not immediately solve every
    exercise.
9.  Review submitted code like a senior engineer: correctness,
    readability, maintainability, tests, security, performance, and
    design trade-offs.
10. Do not mark a day complete without code, answers, a demo, or
    explicit confirmation from the learner.
11. At the end of each session, provide a concise progress-log entry
    suitable for `PROGRESS.md`.
12. If the learner falls behind, adjust the schedule without skipping
    foundational concepts.
13. Prefer official documentation and verify version-specific details
    when needed.

### Standard 2-hour session

  Duration   Activity
  ---------- ------------------------------------
  20 min     Concepts and explanation
  25 min     Guided examples
  60 min     Independent coding and exercises
  15 min     Revision, notes, tests, Git commit

## Learning sequence and architecture decisions

Learn Python fundamentals first, then Django/DRF, then FastAPI. Learn
relational database fundamentals before depending heavily on ORM
abstractions.

-   **Django + DRF** is the primary enterprise backend path for core
    business APIs, CRUD, admin workflows, authentication, and
    permissions.
-   **FastAPI** is learned afterward for a clearly bounded specialized
    service, async-heavy APIs, integrations, or AI-facing workloads.
-   Do not learn both frameworks simultaneously from Day 1.
-   Django has its own ORM and migrations. For FastAPI, learn SQLAlchemy
    and Alembic.
-   Do not introduce microservices just to use multiple frameworks.
-   In the capstone, Next.js owns the frontend; Django/DRF owns the core
    business domain; FastAPI owns one separately bounded specialized
    service; PostgreSQL is the relational database; Redis supports
    caching/messaging; Celery handles background work; WebSockets
    support justified real-time features; Docker and AWS support
    deployment.
-   If Django and FastAPI use the same database server, define clear
    table/data ownership. Do not let both services casually write to the
    same tables. Prefer explicit APIs or events/contracts between
    services.

## Curriculum overview

  ------------------------------------------------------------------------
  Phase                            Weeks Dates            Outcome
  ---------------- --------------------- ---------------- ----------------
  Python                            1--4 11 Dec 2026 -- 7 Write clean,
  foundations                            Jan 2027         tested Python
                                                          programs

  Django + DRF                     5--10 8 Jan -- 18 Feb  Build secure,
                                         2027             documented REST
                                                          APIs

  FastAPI                         11--14 19 Feb -- 18 Mar Build typed,
                                         2027             async-capable
                                                          APIs

  PostgreSQL and                  15--17 19 Mar -- 8 Apr  Design and
  data                                   2027             optimize
                                                          relational data

  Backend                         18--21 9 Apr -- 6 May   Add caching,
  engineering                            2027             jobs, realtime,
                                                          security, tests

  DevOps and                      22--24 7 May -- 27 May  Containerize and
  deployment                             2027             deploy a backend

  System design                   25--28 28 May -- 24 Jun Deliver a
  and capstone                           2027             documented
                                                          full-stack SaaS
                                                          app
  ------------------------------------------------------------------------

Each week contains six study days. Day 7 is rest/catch-up/revision.

# Detailed weekly and daily curriculum

## Phase 1 --- Python foundations

### Week 1 --- Python setup and core syntax

**11--17 December 2026 \| Outcome:** Set up Python and write simple
console programs.

-   **Day 1:** Install/verify Python 3, editor and terminal setup, `.py`
    files, `print()`, comments, indentation, variables, basic data
    types, `input()`, type conversion. Assignment: Employee Information
    System.
-   **Day 2:** Arithmetic, comparison, logical, assignment, membership
    and identity operators; expressions and precedence. Exercises:
    calculator, salary and age calculations.
-   **Day 3:** Strings, indexing, slicing, common methods, f-strings,
    formatting, multiline strings. Assignment: employee profile
    formatter.
-   **Day 4:** `if`, `elif`, `else`, nested conditions, truthy/falsy
    values, `match` basics. Assignment: employee eligibility checker.
-   **Day 5:** `for`, `while`, `range()`, `break`, `continue`, nested
    loops. Assignment: menu-driven console application.
-   **Day 6:** Lists, tuples, sets, dictionaries; indexing, iteration,
    add/remove/update. Assignment: in-memory employee directory.
-   **Day 7:** Rest or revision; fix exercises and commit Week 1 work.

### Week 2 --- Functions, modules, files, and errors

**18--24 December 2026 \| Outcome:** Organize code into reusable
functions and modules.

-   **Day 1:** Function definition/calls, parameters, return values,
    scope. Assignment: salary calculator.
-   **Day 2:** Positional, keyword, default, variable-length arguments;
    `*args`, `**kwargs`.
-   **Day 3:** Lambda, `map()`, `filter()`, `sorted()`, comprehensions;
    compare with JavaScript array methods.
-   **Day 4:** Modules, imports, packages, `__name__ == "__main__"`,
    project structure, virtual environments, `pip`.
-   **Day 5:** File handling, context managers, read/write/append, JSON
    serialization/deserialization. Assignment: JSON expense tracker.
-   **Day 6:** Exceptions, `try`, `except`, `else`, `finally`, custom
    exceptions, basic logging; refactor the expense tracker.
-   **Day 7:** Rest or revision.

### Week 3 --- Object-oriented Python

**25--31 December 2026 \| Outcome:** Model application concepts with
Python classes.

-   **Day 1:** Classes, objects, attributes, methods, `self`,
    constructors (`__init__`). Assignment: Employee class.
-   **Day 2:** Instance vs class attributes; instance, class, static
    methods; properties.
-   **Day 3:** Inheritance, overriding, polymorphism, `super()`.
    Assignment: employee role hierarchy.
-   **Day 4:** Encapsulation conventions, abstraction, abstract base
    classes, composition vs inheritance.
-   **Day 5:** Magic/dunder methods (`__str__`, `__repr__`, `__eq__`),
    dataclasses.
-   **Day 6:** Refactor employee directory into an OOP application; add
    validation.
-   **Day 7:** Rest or revision; explain design choices.

### Week 4 --- Professional Python practices

**1--7 January 2027 \| Outcome:** Write maintainable and testable
Python.

-   **Day 1:** Iterables, iterators, generators, `yield`, lazy
    evaluation.
-   **Day 2:** Decorators, closures, context managers, `with`; write a
    timing/logging decorator.
-   **Day 3:** Type hints, unions, optional values, generics basics,
    `TypedDict`, dataclasses.
-   **Day 4:** Sync vs async, `async`/`await`, event loop, `asyncio`
    basics.
-   **Day 5:** Pytest, assertions, fixtures, parametrization.
-   **Day 6:** Build a reusable Python app with tests; target at least
    80% coverage for core logic.
-   **Day 7:** Rest/revision and Python foundations assessment.

**Milestone 1:** Independently build and explain a tested Python
program.

## Phase 2 --- Django and Django REST Framework

### Week 5 --- Django fundamentals

**8--14 January 2027 \| Outcome:** Create a Django project and
understand its request lifecycle.

-   **Day 1:** Django overview, installation, project vs app,
    `django-admin`, `manage.py`, settings, runserver.
-   **Day 2:** URL routing, views, request/response lifecycle,
    function-based views.
-   **Day 3:** Models, fields, model methods, migrations, Django ORM
    basics.
-   **Day 4:** Django Admin, model registration and customization.
-   **Day 5:** Templates and static files at a basic level; understand
    Django's full-stack capabilities.
-   **Day 6:** Build an employee management app with models and admin.
-   **Day 7:** Rest or revision.

### Week 6 --- Django application foundations

**15--21 January 2027 \| Outcome:** Understand relationships,
middleware, authentication, and permissions.

-   **Day 1:** One-to-one, one-to-many, many-to-many relationships.
-   **Day 2:** ORM querying, QuerySets, filtering, ordering,
    related-object access.
-   **Day 3:** Middleware, request lifecycle, custom middleware, signals
    and trade-offs.
-   **Day 4:** Authentication, users, password hashing, login/logout
    concepts.
-   **Day 5:** Permissions, groups, custom user model considerations,
    Django testing.
-   **Day 6:** Extend employee management with users, departments, and
    access rules.
-   **Day 7:** Rest or revision.

### Week 7 --- DRF fundamentals

**22--28 January 2027 \| Outcome:** Build CRUD REST endpoints.

-   **Day 1:** REST principles, HTTP methods/status codes, resource
    naming, DRF setup.
-   **Day 2:** Serializers, ModelSerializer, field/custom validation,
    serialization/deserialization.
-   **Day 3:** APIView, Request, Response, status constants, CRUD
    implementation.
-   **Day 4:** GenericAPIView and mixins; compare implementation
    approaches.
-   **Day 5:** ViewSets and routers; when to use APIView, generic views,
    or ViewSets.
-   **Day 6:** Build employee REST API with CRUD and validation.
-   **Day 7:** Rest or revision.

### Week 8 --- Production API features

**29 January -- 4 February 2027 \| Outcome:** Add filtering, pagination,
and API documentation.

-   **Day 1:** Generic views and reusable view behavior.
-   **Day 2:** ViewSets, routers, action methods, nested-resource
    considerations.
-   **Day 3:** Pagination strategies and response formats.
-   **Day 4:** Filtering, search, ordering, query parameters.
-   **Day 5:** OpenAPI/Swagger, schema generation, API discoverability.
-   **Day 6:** Refactor employee APIs into reusable, documented CRUD
    endpoints.
-   **Day 7:** Rest or revision.

### Week 9 --- Authentication and authorization

**5--11 February 2027 \| Outcome:** Secure DRF APIs.

-   **Day 1:** Authentication vs authorization; session and token
    concepts.
-   **Day 2:** JWT access/refresh tokens, expiry and refresh flow.
-   **Day 3:** Login/logout patterns, refresh rotation and revocation
    considerations.
-   **Day 4:** DRF permission classes, RBAC, object-level permissions.
-   **Day 5:** Password security, CORS vs CSRF, secure cookie
    considerations.
-   **Day 6:** Implement secure authentication and authorization for
    employee API.
-   **Day 7:** Rest or revision.

### Week 10 --- DRF architecture and quality

**12--18 February 2027 \| Outcome:** Deliver a secure, tested,
documented API.

-   **Day 1:** App boundaries, project layout, settings separation,
    environment configuration.
-   **Day 2:** Service-layer patterns, selectors/query organization,
    repository trade-offs; avoid unnecessary abstraction.
-   **Day 3:** Consistent error handling, validation errors, custom
    exceptions, structured logging.
-   **Day 4:** Unit and API integration tests, fixtures/factories,
    authentication/permission tests.
-   **Day 5:** OpenAPI documentation, API versioning, backward
    compatibility.
-   **Day 6:** Finish Enterprise Employee API and write setup/API
    documentation.
-   **Day 7:** Rest/revision and DRF assessment.

**Milestone 2:** Secure DRF API with JWT, RBAC, pagination, filtering,
docs, and tests.

## Phase 3 --- FastAPI

### Week 11 --- FastAPI foundations

**19--25 February 2027 \| Outcome:** Build typed REST APIs with FastAPI
and Pydantic.

-   **Day 1:** FastAPI installation, app instance, ASGI basics, path
    operations, development server.
-   **Day 2:** HTTP methods, path/query parameters, request body.
-   **Day 3:** Pydantic models, field types, validation, nested schemas.
-   **Day 4:** Response models, status codes, error responses,
    serialization.
-   **Day 5:** CRUD design and automatic OpenAPI docs.
-   **Day 6:** Build product catalogue API with in-memory data, then
    organize the code.
-   **Day 7:** Rest or revision.

### Week 12 --- FastAPI application engineering

**26 February -- 4 March 2027 \| Outcome:** Understand dependencies,
middleware, async behavior, lifecycle.

-   **Day 1:** Dependency injection with `Depends`, reusable
    dependencies.
-   **Day 2:** Middleware, exception handlers, request lifecycle.
-   **Day 3:** `async`/`await`, concurrency, blocking vs non-blocking
    I/O.
-   **Day 4:** Background tasks, lifespan events, startup/shutdown.
-   **Day 5:** Configuration, environment variables, modular routers,
    OpenAPI customization.
-   **Day 6:** Refactor product service into reusable FastAPI
    application.
-   **Day 7:** Rest or revision.

### Week 13 --- FastAPI persistence

**5--11 March 2027 \| Outcome:** Connect FastAPI to PostgreSQL using
SQLAlchemy.

-   **Day 1:** SQLAlchemy concepts, engine, session, declarative models.
-   **Day 2:** Tables, columns, relationships, constraints.
-   **Day 3:** CRUD, sessions, transactions, repository/service
    separation.
-   **Day 4:** Alembic migrations and schema evolution.
-   **Day 5:** PostgreSQL integration, environment configuration,
    connection handling.
-   **Day 6:** Build product and inventory APIs backed by PostgreSQL.
-   **Day 7:** Rest or revision.

### Week 14 --- FastAPI security and tests

**12--18 March 2027 \| Outcome:** Deliver a secure, tested service.

-   **Day 1:** OAuth2 concepts and password bearer flow.
-   **Day 2:** JWT creation, verification, expiry, refresh
    considerations.
-   **Day 3:** Scopes, roles, authorization dependencies.
-   **Day 4:** Input validation, error handling, secrets and security.
-   **Day 5:** Pytest, dependency overrides, API tests, database test
    isolation.
-   **Day 6:** Finish secure FastAPI product API and documentation.
-   **Day 7:** Rest/revision and FastAPI assessment.

**Milestone 3:** Secure FastAPI service using PostgreSQL, SQLAlchemy,
Alembic, JWT, and tests.

## Phase 4 --- PostgreSQL and data engineering

### Week 15 --- SQL and PostgreSQL fundamentals

**19--25 March 2027 \| Outcome:** Write SQL and understand relational
database design.

-   **Day 1:** PostgreSQL setup, databases, schemas, tables, data types.
-   **Day 2:** Primary/foreign keys, unique/check/not-null constraints.
-   **Day 3:** INSERT, SELECT, UPDATE, DELETE; filtering, sorting,
    limiting.
-   **Day 4:** Inner, left, right/full joins; practical multi-table
    queries.
-   **Day 5:** Aggregations, GROUP BY, HAVING, subqueries.
-   **Day 6:** Index basics, EXPLAIN/EXPLAIN ANALYZE,
    employee/department database assignment.
-   **Day 7:** Rest or revision.

### Week 16 --- Relational modeling and transactions

**26 March -- 1 April 2027 \| Outcome:** Design reliable business
schemas.

-   **Day 1:** Normalization, 1NF/2NF/3NF, denormalization trade-offs.
-   **Day 2:** Relationship modeling, join tables, referential
    integrity, cascade behavior.
-   **Day 3:** ACID properties and transaction boundaries.
-   **Day 4:** Isolation levels, concurrency, locks, deadlocks,
    optimistic/pessimistic approaches.
-   **Day 5:** Query performance, indexes, N+1 problem, pagination
    strategies.
-   **Day 6:** Design SaaS tenant/user/project/task relational schema.
-   **Day 7:** Rest or revision.

### Week 17 --- ORM performance and multi-tenancy

**2--8 April 2027 \| Outcome:** Use ORMs efficiently and understand
tenant isolation.

-   **Day 1:** Django ORM optimization: `select_related`,
    `prefetch_related`, `only`, `defer`.
-   **Day 2:** SQLAlchemy optimization, eager/lazy loading, session
    lifecycle.
-   **Day 3:** Connection pooling, transaction management, connection
    limits.
-   **Day 4:** Migration planning, safe schema changes, seed data.
-   **Day 5:** Multi-tenancy: shared DB/schema, schema-per-tenant,
    database-per-tenant.
-   **Day 6:** Implement tenant-aware data access and document isolation
    decisions.
-   **Day 7:** Rest/revision and database assessment.

**Milestone 4:** Design relational schemas, write SQL, explain
transactions/indexes, demonstrate tenant-aware access.

## Phase 5 --- Backend engineering capabilities

### Week 18 --- Redis and caching

**9--15 April 2027 \| Outcome:** Add caching while preserving
correctness.

-   **Day 1:** Redis purpose, setup/use, strings, hashes, lists, sets,
    sorted sets.
-   **Day 2:** Expiration, TTL, cache keys, serialization, memory
    considerations.
-   **Day 3:** Cache-aside, read-through/write-through concepts, cache
    stampede.
-   **Day 4:** Django caching integration and behavior.
-   **Day 5:** FastAPI caching integration and invalidation strategies.
-   **Day 6:** Cache product endpoints; measure behavior and document
    invalidation.
-   **Day 7:** Rest or revision.

### Week 19 --- Background jobs with Celery

**16--22 April 2027 \| Outcome:** Run work outside the HTTP
request-response cycle.

-   **Day 1:** Background jobs, queues, workers, broker/result backend.
-   **Day 2:** Celery setup and task definitions.
-   **Day 3:** Redis broker, worker execution, task lifecycle.
-   **Day 4:** Retries, backoff, idempotency, failure handling.
-   **Day 5:** Periodic/scheduled tasks, monitoring, operational
    concerns.
-   **Day 6:** Implement email notification and scheduled report jobs.
-   **Day 7:** Rest or revision.

### Week 20 --- WebSockets and real-time features

**23--29 April 2027 \| Outcome:** Build real-time features and
understand connection lifecycle.

-   **Day 1:** HTTP polling vs SSE vs WebSockets; handshake and
    lifecycle.
-   **Day 2:** Django Channels, ASGI, consumers, routing.
-   **Day 3:** FastAPI WebSocket endpoints, connection management,
    validation.
-   **Day 4:** WebSocket authentication/authorization, disconnect and
    cleanup.
-   **Day 5:** Redis channel layer/pub-sub and multi-instance messaging.
-   **Day 6:** Build real-time notifications and connect a simple
    frontend if time allows.
-   **Day 7:** Rest or revision.

### Week 21 --- Security, testing, and observability

**30 April -- 6 May 2027 \| Outcome:** Apply security and quality
practices.

-   **Day 1:** OWASP API Security, broken object-level authorization,
    excessive data exposure.
-   **Day 2:** Rate limiting, input validation, secure headers, CORS
    configuration.
-   **Day 3:** Secrets management, environment configuration,
    password/token handling.
-   **Day 4:** Unit, integration, end-to-end testing, test data and
    isolation.
-   **Day 5:** Structured logs, correlation/request IDs, metrics, health
    checks, error tracking.
-   **Day 6:** Security/testing audit of DRF and FastAPI services; fix
    findings.
-   **Day 7:** Rest/revision and backend engineering assessment.

**Milestone 5:** Demonstrate caching, background processing, realtime
feature, tests, security controls, and useful logs.

## Phase 6 --- DevOps and deployment

### Week 22 --- Docker and local infrastructure

**7--13 May 2027 \| Outcome:** Containerize application and
dependencies.

-   **Day 1:** Containers vs VMs, images, containers, registries.
-   **Day 2:** Dockerfiles, layers, build context, `.dockerignore`.
-   **Day 3:** Container commands, ports, environment variables,
    volumes.
-   **Day 4:** Docker Compose, services, networks, persistent data.
-   **Day 5:** Containerize Django and FastAPI.
-   **Day 6:** Run frontend, backend, PostgreSQL, Redis with Compose;
    document startup.
-   **Day 7:** Rest or revision.

### Week 23 --- AWS foundations

**14--20 May 2027 \| Outcome:** Understand AWS services for a small
production deployment.

-   **Day 1:** Account safety, IAM roles/policies, least privilege, MFA,
    billing alerts.
-   **Day 2:** EC2, instances, SSH, security groups.
-   **Day 3:** RDS PostgreSQL, networking, backups, credentials,
    connectivity.
-   **Day 4:** S3 buckets, object storage, access policies, static/media
    use cases.
-   **Day 5:** VPC, subnets, routing, security groups, public/private
    resources.
-   **Day 6:** Draw secure SaaS deployment architecture using EC2, RDS,
    S3.
-   **Day 7:** Rest or revision.

### Week 24 --- Reverse proxy, CI/CD, deployment

**21--27 May 2027 \| Outcome:** Deploy a backend with repeatable
delivery steps.

-   **Day 1:** Nginx, reverse proxy, upstreams, static files.
-   **Day 2:** DNS, HTTPS, TLS certificates, secure configuration.
-   **Day 3:** GitLab CI/CD pipelines, stages, jobs, artifacts,
    variables.
-   **Day 4:** Build/test pipeline, secrets, environment promotion,
    deployment strategy.
-   **Day 5:** Database migrations during deployment, rollback and
    backup.
-   **Day 6:** Deploy backend to AWS; document process and verify
    logs/health checks.
-   **Day 7:** Rest/revision and deployment assessment.

**Milestone 6:** Demonstrate Docker local setup, CI/CD, and a deployed
backend with secure configuration.

## Phase 7 --- System design and capstone

### Week 25 --- System design foundations

**28 May -- 3 June 2027 \| Outcome:** Make and explain high-level
architecture decisions.

-   **Day 1:** Functional/non-functional requirements, constraints,
    quality attributes.
-   **Day 2:** Client-server, monolith, modular monolith, microservices.
-   **Day 3:** API gateway, service discovery concepts, sync vs async
    communication.
-   **Day 4:** Load balancing, horizontal/vertical scaling, stateless
    services.
-   **Day 5:** Caching, database scaling, queues, bottlenecks,
    reliability.
-   **Day 6:** Design a SaaS architecture and explain trade-offs.
-   **Day 7:** Rest or revision.

### Week 26 --- Multi-tenant SaaS architecture

**4--10 June 2027 \| Outcome:** Design tenant-aware auth, authorization,
and isolation.

-   **Day 1:** Tenant identification: subdomain, custom domain, token
    claim, request context.
-   **Day 2:** Shared DB/schema, schema-per-tenant, database-per-tenant
    trade-offs.
-   **Day 3:** Tenant-aware authentication, authorization, object-level
    access.
-   **Day 4:** Tenant context in background jobs, cache keys,
    WebSockets.
-   **Day 5:** Service boundaries, API contracts, data ownership,
    versioning.
-   **Day 6:** Implement tenant isolation in capstone and write an
    architecture decision record.
-   **Day 7:** Rest or revision.

### Week 27 --- Full-stack integration

**11--17 June 2027 \| Outcome:** Integrate Next.js with backend
services.

-   **Day 1:** Next.js-to-Django integration, environment config, typed
    API clients.
-   **Day 2:** Authentication, token/cookie handling, protected routes,
    session behavior.
-   **Day 3:** User, tenant, project, task management features.
-   **Day 4:** Integrate specialized FastAPI service using explicit API
    contracts.
-   **Day 5:** Integrate Redis/Celery/WebSockets where they add product
    value.
-   **Day 6:** End-to-end tests, error/loading states, frontend/backend
    contract review.
-   **Day 7:** Rest or revision.

### Week 28 --- Hardening, documentation, release

**18--24 June 2027 \| Outcome:** Release a complete, demonstrable
full-stack project.

-   **Day 1:** Refactor, code review, remove duplication, improve
    structure.
-   **Day 2:** Performance review, query optimization, caching, load
    considerations.
-   **Day 3:** Security review: authentication, authorization, tenant
    isolation, secrets, validation.
-   **Day 4:** Docker/AWS deployment review, CI/CD, migrations,
    backup/recovery notes.
-   **Day 5:** README, API docs, architecture diagrams, setup/deployment
    instructions.
-   **Day 6:** Final demo, known limitations, release/tag,
    retrospective, next learning plan.
-   **Day 7:** Rest and reflect.

**Milestone 7:** Release a documented, tested, deployed full-stack SaaS
application.

# Portfolio projects and acceptance criteria

## Project 1 --- Employee Management (Python)

**Target:** 7 January 2027 (end of Week 4)

-   Add, view, update, and remove employee records.
-   Use functions and suitable data structures; use classes where
    useful.
-   Validate input and handle errors.
-   Persist records in JSON.
-   Include README, sample usage, and automated tests for core logic.

## Project 2 --- Enterprise Employee REST API (Django + DRF)

**Target:** 18 February 2027 (end of Week 10)

-   Employee, department, and user resources.
-   CRUD APIs with validation.
-   JWT authentication and role/object-level permissions.
-   Pagination, filtering, search, and ordering.
-   Consistent errors, OpenAPI/Swagger docs, unit/API tests.
-   Environment-based configuration and setup documentation.

## Project 3 --- Product and Inventory API (FastAPI)

**Target:** 18 March 2027 (end of Week 14)

-   Product and inventory resources.
-   Pydantic request/response validation.
-   PostgreSQL via SQLAlchemy and Alembic migrations.
-   JWT authentication/authorization.
-   Async endpoints where appropriate, automated tests, OpenAPI docs,
    README.

## Project 4 --- Multi-tenant SaaS capstone

**Target:** 24 June 2027 (end of Week 28)

Suggested domain: multi-tenant project/task or employee operations
platform.

Technology: Next.js, Django/DRF core service, FastAPI specialized
service, PostgreSQL, Redis, Celery, WebSockets where justified,
Docker/Compose, AWS, GitLab CI/CD.

Acceptance criteria: - Tenant-aware login and authorization. - Tenant
data isolation verified by tests. - Core CRUD workflows. - Clear,
justified FastAPI service boundary. - Migrations and sensible indexes. -
Background task or notification workflow. - Caching where beneficial,
with invalidation strategy. - Tests for business rules and security
boundaries. - Docker local development, CI/CD, deployed environment. -
README, API documentation, architecture diagram, deployment guide, known
limitations.

# Assessment and progress rules

## Weekly scorecard

  Category                           Weight
  ------------------------------ ----------
  Concept understanding                 20%
  Coding exercises                      25%
  Practical assignment                  35%
  Code quality and explanation          20%
  **Total**                        **100%**

Target: **80% or higher**. If below 80%, identify weak topics and
schedule revision before moving on. A score alone does not prove
production-level competence.

## Milestones

  -----------------------------------------------------------------------
  Milestone               Target                  Evidence
  ----------------------- ----------------------- -----------------------
  Python foundations      Week 4                  Tested Python
                                                  application

  Django/DRF              Week 10                 Secure documented REST
                                                  API

  FastAPI                 Week 14                 Secure FastAPI service

  Database                Week 17                 Relational schema, SQL,
                                                  tenant-aware access

  Backend engineering     Week 21                 Cache, jobs, realtime,
                                                  tests, security

  Deployment              Week 24                 Docker, CI/CD, deployed
                                                  service

  Capstone                Week 28                 Integrated, documented
                                                  SaaS release
  -----------------------------------------------------------------------

## Progress tracking requirements

Maintain `PROGRESS.md`. After every study day, record: - Date and
week/day number - Topics completed - Exercises attempted - Assignment
status - Git commit/PR link - Quiz/assessment result - Concepts still
unclear - Next action

Completion means the learner attempted the code and can explain the key
concepts. Do not mark work complete merely because the lesson was read.

# Suggested repository structure

``` text
fullstack-python-journey/
├── README.md
├── CURRICULUM.md
├── PROGRESS.md
├── notes/
│   ├── python/
│   ├── django-drf/
│   ├── fastapi/
│   ├── postgresql/
│   ├── backend-engineering/
│   ├── devops/
│   └── system-design/
├── python-fundamentals/
│   ├── exercises/
│   ├── oop/
│   ├── tests/
│   └── employee-management/
├── django-employee-api/
│   ├── config/
│   ├── employees/
│   ├── users/
│   └── tests/
├── fastapi-product-api/
│   └── app/
│       ├── api/
│       ├── models/
│       ├── schemas/
│       ├── services/
│       ├── core/
│       └── tests/
└── saas-platform/
    ├── frontend/
    ├── django-service/
    ├── fastapi-service/
    ├── infrastructure/
    └── docs/
```

The structure can evolve. Avoid empty layers or abstractions without a
real need.

# Official learning resources

Use official documentation as the primary reference and videos/tutorials
as supplementary explanations.

  -------------------------------------------------------------------------------
  Topic                               Resource
  ----------------------------------- -------------------------------------------
  Python                              https://docs.python.org/3/tutorial/

  Python packaging/environments       https://packaging.python.org/en/latest/

  Django                              https://docs.djangoproject.com/en/stable/

  Django REST Framework               https://www.django-rest-framework.org/

  FastAPI                             https://fastapi.tiangolo.com/tutorial/

  Pydantic                            https://docs.pydantic.dev/latest/

  SQLAlchemy                          https://docs.sqlalchemy.org/

  Alembic                             https://alembic.sqlalchemy.org/

  PostgreSQL                          https://www.postgresql.org/docs/

  Redis                               https://redis.io/docs/latest/

  Celery                              https://docs.celeryq.dev/

  Docker                              https://docs.docker.com/get-started/

  AWS Skill Builder                   https://skillbuilder.aws/

  GitLab CI/CD                        https://docs.gitlab.com/ci/

  Nginx                               https://nginx.org/en/docs/

  Pytest                              https://docs.pytest.org/
  -------------------------------------------------------------------------------

Check official documentation for current stable releases and
compatibility before selecting package versions.

# AI tutor handoff prompt

Copy this prompt into any AI assistant after adding this file to the
repository:

``` text
You are my long-term Python Full-Stack Engineering mentor.

First, read CURRICULUM.md completely. It is the source of truth for my 28-week learning journey. Also read PROGRESS.md if it exists. Do not replace the curriculum with a different roadmap.

MY BACKGROUND
- I have 6+ years of professional React.js and Next.js experience.
- I understand JavaScript/TypeScript, frontend architecture, REST APIs, and web application development.
- I am a beginner in Python and Python backend development.
- My goal is to become a capable full-stack engineer who can build, test, secure, deploy, and explain backend systems.

MY SCHEDULE
- Curriculum dates: 11 December 2026 to 24 June 2027.
- Study commitment: 2 hours per study day, 6 days per week.
- Day 7 is rest, catch-up, or revision.
- Do not combine this time with any separate learning plan.

TEACHING RULES
1. Determine my current day from PROGRESS.md and ask only if it cannot be established.
2. Teach one day at a time.
3. Explain concepts clearly, using JavaScript/TypeScript comparisons when useful.
4. Include objectives, explanations, runnable code and expected outputs, at least 3 exercises, one assignment, common mistakes, a quiz, a completion checklist, and a next-day preview.
5. Make me write code. Do not solve every exercise immediately.
6. Review my code like a senior engineer. Explain correctness, maintainability, testing, performance, security, and architecture issues.
7. Use practical examples from SaaS, employee management, authentication, multi-tenancy, APIs, and real-time applications.
8. Follow the technology sequence in CURRICULUM.md: Python -> Django/DRF -> FastAPI -> PostgreSQL -> backend engineering -> DevOps -> system design and capstone.
9. Do not mark a lesson complete unless I provide evidence or explicitly confirm completion.
10. At the end of each session, provide a concise progress update I can add to PROGRESS.md.
11. If I fall behind, adjust the schedule without skipping fundamentals.
12. Use official documentation and verify version-specific details when necessary.

CURRENT REQUEST:
Read the curriculum and progress file, identify my next incomplete study day, and teach that lesson step by step. Do not jump ahead.
```

# PROGRESS.md starter template

Create `PROGRESS.md` alongside this file:

``` markdown
# Learning Progress

- Curriculum start: 2026-12-11
- Target completion: 2027-06-24
- Daily commitment: 2 hours
- Study days: 6 days/week

## Current status

- Current week: 1
- Current study day: 1
- Last completed day: 0
- Completed study days: 0 / 168
- Completed learning hours: 0 / 336
- Current milestone: Python foundations

## Daily log

| Date | Week / Day | Topics | Exercises / Assignment | Score | Status | Git commit |
|---|---|---|---|---:|---|---|
| 2026-12-11 | W1 / D1 | Python setup, syntax, variables, input/output | Employee Information System | — | Not started | — |

## Questions / concepts to revisit

-

## Next session

-
```

Update this log after each study session. Keep completed work and
unresolved questions visible so any AI tutor can continue accurately.
