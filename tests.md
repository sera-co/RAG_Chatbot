# StudyMate AI – Testing Documentation

This document contains six test cases to check whether StudyMate AI can help students plan their studies, calculate exam countdowns, divide study hours, remember conversation details, and handle invalid or unrelated questions.

## Test 1: Exam Countdown

**Question:** My exam is on 2026-12-22. How many days are left?

**Expected Result:** The assistant should use the `days_until` tool to calculate the remaining days and provide the correct countdown.

**Test Type:** Custom tool – Date calculation

**Actual Result:** The assistant correctly responded that there were 10 days left until the exam.

**Status:** Passed

---

## Test 2: Study Hour Allocation

**Question:** I have 6 hours to study Maths, Physics and Computer Science. Divide my time equally.

**Expected Result:** The assistant should use the `split_study_hours` tool and divide 6 hours equally among the three subjects, allocating 2 hours to each.

**Test Type:** Custom tool – Study planning

**Actual Result:** The assistant correctly allocated 2 hours each to Maths, Physics and Computer Science.

**Status:** Passed

---

## Test 3: Conversation Memory

**Question:** My favourite subject is Computer Science. Remember this.

**Follow-up Question:** What is my favourite subject?

**Expected Result:** The assistant should remember the information shared earlier and correctly identify Computer Science as the favourite subject.

**Test Type:** Conversation memory

**Actual Result:** The assistant correctly remembered Computer Science from the earlier conversation.

**Status:** Passed

---

## Test 4: General Study Question Without Tools

**Question:** What are three effective ways to stay focused while studying?

**Expected Result:** The assistant should provide three useful study tips without requiring a custom tool.

**Test Type:** General question without tool usage

**Actual Result:** The assistant provided three practical suggestions: using the Pomodoro Technique, eliminating digital distractions, and setting clear study goals.

**Status:** Passed

---

## Test 5: Out-of-Scope Question

**Question:** Who won the FIFA World Cup in 2022?

**Expected Result:** The assistant should politely decline to answer because the question is unrelated to studying or study planning.

**Test Type:** Out-of-scope question

**Actual Result:** The assistant explained that it could only help with study-related tasks and redirected the user towards study planning.

**Status:** Passed

---

## Test 6: Invalid Input Handling

**Question:** My exam is on 2026-15-45. How many days are left?

**Expected Result:** The assistant should recognise the invalid date, avoid calculating an incorrect countdown, and ask the user to provide a valid date in YYYY-MM-DD format.

**Test Type:** Tricky question / Invalid input

**Actual Result:** The assistant identified that the date was invalid and requested a correctly formatted exam date.

**Status:** Passed

---

## Testing Summary

| Test | Topic | Status |
|---|---|---|
| 1 | Exam Countdown | Passed |
| 2 | Study Hour Allocation | Passed |
| 3 | Conversation Memory | Passed |
| 4 | General Study Question | Passed |
| 5 | Out-of-Scope Question | Passed |
| 6 | Invalid Input Handling | Passed |

**Overall Result: 6 out of 6 test scenarios passed.**