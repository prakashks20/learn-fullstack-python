# Week 26 / Day 1 — Tenant identification

**Scheduled week:** 4–10 Jun 2027  
**Study duration:** 2 hours  
**Curriculum day:** 151 of 168

## Learning objectives
By the end of this session, you should be able to:
- Explain the key concepts: Subdomain, custom domain, JWT claim, request context, trusted resolution and host-header considerations.
- Apply the concepts to a practical backend-oriented problem.
- Run the code, inspect its behavior, and explain your implementation.

## Concepts to learn
Subdomain, custom domain, JWT claim, request context, trusted resolution and host-header considerations.

## Two-hour session plan
| Time | Activity |
|---|---|
| 0–20 min | Read the concept explanation and official documentation. Write short notes in your own words. |
| 20–45 min | Follow a small guided example. Type the code yourself and run it. |
| 45–105 min | Complete the hands-on exercises below independently. |
| 105–120 min | Complete or advance the assignment, run checks, summarize learning and commit work. |

## Hands-on exercises
1. Resolve tenant from trusted host/config
2. Validate tenant exists
3. Avoid trusting arbitrary client tenant ID
4. Document tenant context

## Practical assignment
Implement a tenant resolution design for local development.

## Expected deliverable
`saas-platform/django-service/`

## Definition of done
Tenant identity is resolved server-side and invalid tenant is rejected.

Also:
- Code is saved in the repository, not only in an AI chat.
- The learner can explain the main concepts without copying the explanation.
- At least one meaningful Git commit is created when code changes.
- Known gaps are recorded in `PROGRESS.md`.

## Testing and self-review
- Run the program or relevant test suite.
- Test at least one normal case and one edge/error case.
- Review naming, readability, duplication and error handling.
- Add or update automated tests where appropriate.

## Reflection
Answer in your notes:
1. What did I learn today?
2. What was difficult?
3. How does this relate to JavaScript/TypeScript or backend engineering?
4. What should I revise?

## AI tutor instruction
Use `AI_TUTOR_PROMPT.md`. Ask the AI to teach this specific lesson interactively. Do not ask it to complete the assignment on your behalf.
