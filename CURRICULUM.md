# 28-Week Full-Stack Python Curriculum

## Learner profile
- 6+ years React.js / Next.js experience; beginner in Python/backend.
- Goal: build, test, secure, deploy and explain production-oriented backend systems.
- Stack: Python, Django/DRF, FastAPI, PostgreSQL, Redis, Celery, WebSockets, Docker, AWS, Nginx, GitLab CI/CD.
- Dates: 11 Dec 2026 – 24 Jun 2027.
- Commitment: 2 hours per day, 6 days per week = 336 hours. Day 7 is rest/catch-up/revision.

## Teaching principles
- Teach Python first, then Django/DRF, then FastAPI. Do not teach both frameworks simultaneously at the beginning.
- Compare Python with JavaScript/TypeScript when useful.
- Every daily session: objectives, explanations, runnable examples, at least 3 exercises, one assignment, common mistakes, quiz, checklist and next-day preview.
- Learner must write code. Review code for correctness, maintainability, testing, security, performance and architecture.
- Read `PROGRESS.md` before deciding the next lesson. Dates alone do not prove completion.
- Update progress only when the learner supplies evidence or explicitly confirms completion.

## Architecture direction
Django/DRF owns core business APIs. FastAPI is reserved for one clearly bounded specialized service (e.g. integrations, async-heavy or AI-facing capability). Avoid microservices without a real reason. Django uses its ORM/migrations; FastAPI path uses SQLAlchemy/Alembic. If services share a database server, define table ownership; do not create casual dual-writers.

## Phases
1. Weeks 1–4: Python fundamentals, OOP, professional Python, pytest.
2. Weeks 5–10: Django, ORM, DRF, CRUD, auth/JWT/RBAC, API quality.
3. Weeks 11–14: FastAPI, Pydantic, DI, async, SQLAlchemy, Alembic, JWT, tests.
4. Weeks 15–17: PostgreSQL, SQL, normalization, transactions, optimization, multi-tenancy.
5. Weeks 18–21: Redis, caching, Celery, WebSockets, security, tests, observability.
6. Weeks 22–24: Docker, AWS, Nginx, HTTPS, GitLab CI/CD, deployment.
7. Weeks 25–28: System design, multi-tenant SaaS, Next.js integration, capstone release.

## Milestones
| Week | Evidence |
|---|---|
| 4 | Tested Python employee management CLI |
| 10 | Secure documented DRF employee API |
| 14 | Secure FastAPI product/inventory API |
| 17 | Relational schema, SQL skills, tenant-aware access |
| 21 | Caching, jobs, realtime, security and tests |
| 24 | Docker, CI/CD and deployed backend |
| 28 | Integrated documented full-stack SaaS release |

## Weekly scorecard
- Concept understanding: 20%
- Coding exercises: 25%
- Practical assignment: 35%
- Code quality and explanation: 20%
- Target: 80%+. Below 80%, revise weak concepts before progressing.

## Portfolio projects
1. Employee Management CLI (Python, JSON, OOP, pytest), due 7 Jan 2027.
2. Enterprise Employee REST API (Django/DRF, JWT, RBAC, pagination, filtering, OpenAPI, tests), due 18 Feb 2027.
3. Product and Inventory API (FastAPI, Pydantic, SQLAlchemy, PostgreSQL, Alembic, JWT, tests), due 18 Mar 2027.
4. Multi-tenant SaaS (Next.js, Django core API, FastAPI specialized service, PostgreSQL, Redis, Celery, WebSockets, Docker, AWS, CI/CD), due 24 Jun 2027.

## Official resources
- Python: https://docs.python.org/3/tutorial/
- Python packaging: https://packaging.python.org/en/latest/
- Django: https://docs.djangoproject.com/en/stable/
- DRF: https://www.django-rest-framework.org/
- FastAPI: https://fastapi.tiangolo.com/tutorial/
- Pydantic: https://docs.pydantic.dev/latest/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Alembic: https://alembic.sqlalchemy.org/
- PostgreSQL: https://www.postgresql.org/docs/
- Redis: https://redis.io/docs/latest/
- Celery: https://docs.celeryq.dev/
- Pytest: https://docs.pytest.org/
- Docker: https://docs.docker.com/get-started/
- AWS Skill Builder: https://skillbuilder.aws/
- GitLab CI/CD: https://docs.gitlab.com/ci/
- Nginx: https://nginx.org/en/docs/

Verify current stable versions and compatibility against official docs before installing dependencies.
