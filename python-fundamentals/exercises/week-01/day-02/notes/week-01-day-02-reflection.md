# Week 1, Day 2 Reflection

## What did I understand well?

I understand that operators perform actions on values and that expressions combine values and operators to produce a result. I also understand arithmetic, comparison, and logical operators.

## What took the most effort?

Writing validation with `raise ValueError` and testing it with `try` and `except` took the most effort.

## What did I learn that is different from JavaScript/Node.js?

Python uses `raise` to explicitly raise an exception and `except` to catch it. The `else` clause of a `try` statement runs only when no exception was raised.

## What did I implement and how did I verify it?

I implemented `calculate_net_pay()` with validation for hourly rate, hours worked, and tax rate. I verified a valid calculation returning `1600.0` and an invalid-hours case that raises the expected `ValueError`.

## What should I revisit tomorrow?

I should revisit operator precedence, validation flow, and the difference between `try`, `except`, `else`, `assert`, and `raise`.
