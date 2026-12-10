# Week 04 / Day 4 — Asyncio fundamentals

**Scheduled week:** 1–7 Jan 2027  
**Study duration:** 2 hours  
**Curriculum day:** 22 of 168

## Learning objectives
By the end of this session, you should be able to:
- Explain the key concepts: Blocking vs non-blocking I/O, coroutines, async/await, event loop, gather and task scheduling.
- Apply the concepts to a practical backend-oriented problem.
- Run the code, inspect its behavior, and explain your implementation.

## Concepts to learn
Blocking vs non-blocking I/O, coroutines, async/await, event loop, gather and task scheduling.

## Two-hour session plan
| Time | Activity |
|---|---|
| 0–20 min | Read the concept explanation and official documentation. Write short notes in your own words. |
| 20–45 min | Follow a small guided example. Type the code yourself and run it. |
| 45–105 min | Complete the hands-on exercises below independently. |
| 105–120 min | Complete or advance the assignment, run checks, summarize learning and commit work. |

## Hands-on exercises
1. Write an async function
2. Run with asyncio.run()
3. Use asyncio.gather()
4. Explain why CPU-bound work is not automatically faster

## Practical assignment
Simulate concurrent API calls with asyncio.sleep; compare sequential and concurrent execution.

## Expected deliverable
`python-fundamentals/day-22/asyncio_demo.py`

## Definition of done
Learner can explain coroutine scheduling and safely run a simple async program.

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
