# Week 14 – Day 1: OAuth2 concepts and password flow

**Programme:** 28-Week Full-Stack Python Engineering  
**Scheduled week:** 12–18 Mar 2027  
**Curriculum day:** 79 of 168  
**Study duration:** 2 hours  
**Learner profile:** 6+ years React/Next.js; beginner in Python/backend  
**Primary focus:** FastAPI service engineering

## 1. Today's outcomes

By the end of this session, you should be able to:

- Explain the purpose and mental model behind **OAuth2 concepts and password flow**.
- Identify where this capability belongs in a production full-stack system.
- Implement a small working example using FastAPI or the relevant tool.
- Test expected behaviour and at least one edge/failure case.
- Explain how the concept relates to JavaScript/TypeScript and your existing frontend experience.

## 2. Why this matters

This lesson sits in **FastAPI service engineering**. Treat **OAuth2 concepts and password flow** as an engineering capability, not just syntax or framework trivia. You will first understand the mental model, then implement a small example, test normal and failure cases, and explain the trade-offs. Relate it to your React/Next.js experience: distinguish browser/UI responsibilities from backend responsibilities, and identify what must be enforced on the server.

**Backend engineering principle:** the browser may improve user experience, but the backend remains responsible for validation, authorization, data integrity and reliable side effects. Never trust client-supplied identity, tenant identifiers, prices, roles or permissions without server-side verification.

## 3. Two-hour tutor schedule

| Time | Activity | Evidence |
|---|---|---|
| 0–10 min | Recall yesterday's learning / inspect prerequisites | Explain 2 concepts aloud |
| 10–35 min | Tutor explanation and mental model | Notes in your own words |
| 35–55 min | Guided example | Run and modify the example |
| 55–90 min | Independent exercises | Working code / design artifact |
| 90–110 min | Daily assignment | Deliverable saved in repository |
| 110–120 min | Tests, quiz and reflection | Evidence and progress note |

## 4. Prerequisites and setup

- Read the relevant week overview in `curriculum/week-14/README.md`.
- Read `CURRICULUM.md` and `AI_TUTOR_PROMPT.md` when starting a new phase.
- Use a project-specific virtual environment for Python dependencies. Do not install project packages into macOS system Python.
- Check installed tool versions and compatibility against official documentation before adding dependencies.

For Python-based work, activate the repository environment if it exists:

```bash
cd ~/learning/learn-fullstack-python
# If this repository has no environment yet, create one from its root:
python3 -m venv .venv
source .venv/bin/activate
python --version
```

For framework, database, container or cloud work, use the setup instructions in the phase project README and never commit secrets or production credentials.

## 5. Core concepts to understand

### Concept A – Define the problem before the tool

Write down: (1) what input arrives, (2) what decision or transformation occurs, (3) what output is produced, (4) what can fail, and (5) which layer owns the responsibility. This prevents blindly copying a framework pattern.

### Concept B – OAuth2 concepts and password flow

Ask the tutor to break the topic into its smallest concepts. For each concept, capture:

- **Definition:** one or two sentences in your own words.
- **Mental model:** a simple analogy or flow.
- **When to use it:** a realistic backend scenario.
- **When not to use it:** a limitation or simpler alternative.
- **Failure modes:** invalid input, missing permissions, unavailable dependencies, concurrency or operational failure as relevant.

### Concept C – Relate it to your current stack

Compare the topic with the nearest React/Next.js/Node.js concept. Note where the similarity ends. For example, a frontend route guard is not a substitute for backend authorization, and a client-side cache is not equivalent to a shared server-side cache.

## 6. Guided example

The following is a small starting point. Type it yourself, run it in the correct project context, then change one input and predict the result before executing it. Framework examples may require imports, models or configuration from the surrounding project; the tutor should help you place them correctly rather than treating a fragment as a complete application.

```python
# FastAPI dependency shape; verify signatures, issuer, audience and expiry.
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

def get_current_subject(token: str = Depends(oauth2_scheme)):
    # Replace with a vetted JWT library and configured verification keys.
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return {"subject": "verified-user"}
```

### Tutor walkthrough

1. Explain every import, declaration, parameter and return value.
2. Predict the output or HTTP/database effect before running the example.
3. Run it and compare the actual result with your prediction.
4. Change one input or condition and run it again.
5. Ask what would happen with invalid, missing, duplicated or unauthorized input.
6. Identify which parts are illustrative and what production code still needs.

## 7. Hands-on exercises

Complete these in order. Ask for a hint if stuck; do not request the complete solution immediately.

### Exercise 1 – Explain

Write a short explanation of **OAuth2 concepts and password flow** without copying this lesson. Include one real use case from an employee-management or multi-tenant SaaS application.

### Exercise 2 – Implement

Extend the guided example with one additional requirement: validation, a second entity/input, a clear error response, or a reusable function/component appropriate to today's topic.

### Exercise 3 – Test an edge case

Choose a realistic failure case. Examples: empty input, duplicate record, invalid type, missing authentication, cross-tenant identifier, database unavailable, task retry, disconnected WebSocket or failed deployment. Demonstrate how your implementation handles it.

## 8. Daily practical assignment

**Assignment:** Build a small, reviewable implementation of **OAuth2 concepts and password flow** for the learning SaaS/employee-management domain.

**Requirements:**

1. Create a focused file or module; avoid putting unrelated concerns in one file.
2. Implement the main happy path.
3. Validate input and handle at least one failure path.
4. Add a test or reproducible verification steps.
5. Include a short README/comment explaining how to run or inspect it.
6. Explain one design trade-off and one improvement you would make before production.

**Suggested repository location:** `fastapi-product-api/` (create a topic-specific subfolder/file; do not overwrite earlier work).

**Acceptance criteria:** the implementation runs or the design artifact is reviewable; normal and failure cases are demonstrated; names are clear; no secrets are committed; and you can explain the code without reading it line by line.

## 9. Verification and test matrix

| Scenario | Expected result | Your evidence |
|---|---|---|
| Valid input / normal workflow | Correct result | Record command, test or screenshot |
| Missing or malformed input | Clear, controlled failure | Record test |
| Boundary or duplicate case | Defined behaviour; no silent corruption | Record test |
| Unauthorized / wrong tenant (where relevant) | Access denied; no data leakage | Record test |

## 10. Common mistakes to watch for

- Copying an example without understanding its execution flow.
- Mixing responsibilities that should be separated into layers.
- Handling only the happy path and ignoring failure cases.
- Trusting data or permissions supplied by the browser.
- Skipping tests because the code appears to work manually.
- Adding infrastructure or abstractions before the requirement needs them.
- Committing credentials, `.env` files, access tokens or personal data.

Ask the tutor to identify which of these risks apply specifically to today's implementation.

## 11. Knowledge check

Answer without looking at the lesson:

1. What problem does **OAuth2 concepts and password flow** solve?
2. Describe the execution/data flow in your own words.
3. What is the closest JavaScript/TypeScript or Node.js equivalent, and where does the comparison break down?
4. Name one common failure mode and how you would detect it.
5. What should be tested before this capability is released to production?

## 12. Definition of done

- [ ] I can explain today's topic in my own words.
- [ ] I ran the guided example and predicted its behaviour.
- [ ] I completed all three exercises.
- [ ] I completed the assignment and saved it in the repository.
- [ ] I verified one normal case and at least one failure/edge case.
- [ ] I can explain the key design decision and its trade-off.
- [ ] I recorded questions and gaps in `PROGRESS.md` or my notes.
- [ ] I committed the work only after reviewing it (if using Git).

**Do not mark this day complete just because the lesson was read.** Completion requires working evidence and your explanation.

## 13. Reflection

Save your answers in `notes/week-14-day-01-reflection.md`:

- What did I understand well?
- What took the most effort?
- What did I learn that is different from JavaScript/Node.js?
- What did I implement and how did I verify it?
- What should I revisit tomorrow?

## 14. Exact AI tutor prompt

Copy this into a fresh ChatGPT/Cursor conversation when you begin this lesson:

> Act as my senior Python/backend engineering tutor. Teach **Week 14, Day 1: OAuth2 concepts and password flow** using this Markdown file as the lesson plan. I have 6+ years of React/Next.js experience and am a beginner in Python/backend engineering. Explain one concept at a time, compare it with JavaScript/TypeScript when useful, and use practical examples from employee-management and multi-tenant SaaS systems. Ask me to predict outputs and answer questions before revealing solutions. Give hints before full answers. Make me write the code; review what I submit for correctness, readability, testing, security, performance and architecture. Do not assume I completed an exercise. At the end, assess my answers and code against the definition of done, list gaps, and provide the exact `PROGRESS.md` update. Never mark this day complete without evidence from me.

## 15. Next lesson

Next: **Week 14, Day 2** – JWT verification. Before moving on, make sure today's work is saved and your unresolved questions are recorded.
