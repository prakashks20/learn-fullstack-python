# Week 1 -- Day 1: Python Environment Setup and Fundamentals

**Programme:** 28-Week Full-Stack Python Engineering\
**Duration:** 2 hours\
**Level:** Beginner Python (with JavaScript/TypeScript experience)\
**Target environment:** macOS, Python 3.14.11

## 1. Today's outcome

By the end of this session, you should be able to: - Verify your Python
installation and run a `.py` file. - Explain what Python is and how a
Python script executes. - Recognise Python's indentation-based block
syntax. - Use `print()`, comments, variables, and basic data types. -
Compare basic Python syntax with JavaScript/TypeScript. - Build and run
a small personal profile program.

## 2. Two-hour study plan

  Time           Activity
  -------------- ----------------------------------------------
  0--15 min      Verify Python and prepare the project folder
  15--30 min     Understand Python and run your first program
  30--55 min     Learn variables, naming and basic data types
  55--75 min     Learn `print()`, comments and type checking
  75--100 min    Complete guided coding exercises
  100--115 min   Build the Day 1 assignment
  115--120 min   Review and record questions

## 3. Verify your Mac environment

Open Terminal:

``` bash
python3 --version
which python3
```

For this learning plan, use the Python 3.14.11 installation you
selected. The version command should report `Python 3.14.11`. If it
reports a different version, resolve the Python path/version before
continuing. Do not uninstall or overwrite macOS-managed Python.

Create a workspace:

``` bash
mkdir -p ~/learning/learn-fullstack-python/python-fundamentals/day-01
cd ~/learning/learn-fullstack-python/python-fundamentals/day-01
touch main.py
cursor .
```

If `cursor` is unavailable, open Cursor and choose **File → Open
Folder**.

## 4. Your first Python program

Add this to `main.py`:

``` python
print("Hello, Python!")
print("I am starting my Full-Stack Python journey.")
```

Run it:

``` bash
python3 main.py
```

Expected output:

``` text
Hello, Python!
I am starting my Full-Stack Python journey.
```

`print()` displays information in the terminal. Python executes
statements from top to bottom.

## 5. Python compared with JavaScript

### Printing output

JavaScript:

``` javascript
console.log("Hello, JavaScript!");
```

Python:

``` python
print("Hello, Python!")
```

### Variables

JavaScript/TypeScript:

``` typescript
const name: string = "Prakash";
let experience: number = 6;
```

Python:

``` python
name = "Prakash"
experience = 6
```

Python does not require `const` or `let`. Variables are created when you
assign a value. Python is dynamically typed, but it also supports
optional type hints, which you will learn later.

### Comments

JavaScript:

``` javascript
// This is a JavaScript comment
```

Python:

``` python
# This is a Python comment
```

### Blocks and indentation

JavaScript:

``` javascript
if (experience >= 5) {
    console.log("Experienced developer");
}
```

Python:

``` python
experience = 6

if experience >= 5:
    print("Experienced developer")
```

Python uses a colon (`:`) followed by indentation to define a block.
Indentation is part of the syntax. Use four spaces per indentation
level; do not mix tabs and spaces.

## 6. Variables and basic data types

Try these examples in `main.py`:

``` python
developer_name = "Prakash"       # str: text
experience_years = 6             # int: whole number
daily_study_hours = 2.0          # float: decimal number
is_learning_python = True        # bool: True or False

print(developer_name)
print(experience_years)
print(daily_study_hours)
print(is_learning_python)
```

Check each value's type:

``` python
print(type(developer_name))
print(type(experience_years))
print(type(daily_study_hours))
print(type(is_learning_python))
```

Expected type names:

``` text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

Python Boolean values are `True` and `False` (capitalised), unlike
JavaScript's `true` and `false`.

### Naming conventions

Prefer descriptive `snake_case` names in Python:

``` python
first_name = "Prakash"
total_experience = 6
```

JavaScript commonly uses `camelCase`:

``` javascript
const firstName = "Prakash";
const totalExperience = 6;
```

## 7. Guided exercises

### Exercise 1 -- Personal introduction

Create variables for your name, current role, years of frontend
experience, daily learning hours, and whether you are learning Python.
Print each value with a meaningful label.

### Exercise 2 -- Type inspection

Create one variable for each type: string, integer, float and Boolean.
Print the value and its type using `type()`.

### Exercise 3 -- Simple calculation

Create these variables and calculate the total planned study hours:

``` python
study_hours_per_day = 2
study_days_per_week = 6
programme_weeks = 28
```

Expected result: `336`.

### Exercise 4 -- Fix the errors

The following program contains mistakes. Identify and fix them:

``` python
name = "Prakash"
experience = 6
is_learning = true

if experience >= 5
    print(name + " is an experienced developer")
```

## 8. Day 1 assignment -- Developer Profile

Create `developer_profile.py`.

Your program must: 1. Store your name, current role, years of experience
and daily study hours in variables. 2. Store whether you are learning
Python in a Boolean variable. 3. Print a readable profile with labels.
4. Print the type of each variable. 5. Calculate your total planned
study hours for the 28-week programme. 6. Include at least two comments
explaining your code.

Example output (your values may differ):

``` text
===== DEVELOPER PROFILE =====
Name: Prakash
Role: Senior Frontend Developer
Experience: 6 years
Daily study commitment: 2 hours
Learning Python: True

===== DATA TYPES =====
Name type: <class 'str'>
Experience type: <class 'int'>
Daily hours type: <class 'int'>
Learning status type: <class 'bool'>

===== LEARNING PLAN =====
Total planned study hours: 336
```

Run it:

``` bash
python3 developer_profile.py
```

## 9. Definition of done

-   [ ] Confirm the Python version in Terminal.
-   [ ] Run `main.py` successfully.
-   [ ] Explain `print()` and comments.
-   [ ] Identify `str`, `int`, `float` and `bool`.
-   [ ] Explain one difference between Python and JavaScript variables.
-   [ ] Explain why indentation matters in Python.
-   [ ] Complete all four exercises.
-   [ ] Complete and run `developer_profile.py`.
-   [ ] Explain your solution without simply reading the code.

## 10. Reflection questions

Answer in your own words: 1. What is the difference between Python and
JavaScript variable declarations? 2. Why does Python use indentation? 3.
What is the difference between an integer and a float? 4. What does
`type()` return? 5. What happens if you write `true` instead of `True`
in Python?

Save your answers in `notes/day-01-reflection.md`.

## 11. Git checkpoint

From the repository root:

``` bash
git status
git add python-fundamentals/day-01
git commit -m "Complete Python fundamentals day 1"
```

Only commit after reviewing your files and confirming the program runs.

## 12. Ask your AI tutor

Use this prompt to start an interactive lesson:

> Teach me Week 1, Day 1 from this Markdown lesson. I have 6+ years of
> React/Next.js experience but I am a beginner in Python. Explain each
> concept using JavaScript/TypeScript comparisons. Teach one concept at
> a time, ask me to predict outputs, and let me write the exercises
> myself. Review my code, explain mistakes clearly, and give hints
> before showing solutions. Do not mark Day 1 complete until I
> demonstrate that the assignment runs and I can explain it.

------------------------------------------------------------------------

**Next lesson:** Week 1 -- Day 2: Python Operators, Expressions, Input
and Type Conversion.

**Reminder:** The objective is understanding, not speed. Type the
examples yourself rather than only reading them.
