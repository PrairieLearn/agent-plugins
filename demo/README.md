# PrairieLearn plugin walkthrough

You’re preparing the first practice quiz for an introductory statistics course. The class uses campus bike-share records to study trip times and bike availability. You can try every prompt below with the supplied demo account. No local files or student records are needed.

## Connect to the course

1. Open the sign-in link supplied with your demo credentials. The demo institution is hidden from PrairieLearn’s public login page.
2. In the same browser profile, connect the PrairieLearn plugin and confirm the demo account on the consent screen. The first four prompts use read access. The fifth also needs permission to modify course data.
3. Start a chat with the plugin enabled. You should have access to one course with a Spring 2027 offering. Its course code depends on the demo account.

## 1. Check the syllabus

> I’m updating the spring syllabus. What assignments have I set up in PrairieLearn for Spring 2027? Give me the question count and points for each.

**Expected tools** — `list_courses`, `get_course_data`

**Expected result** — The response lists all three Spring 2027 assessments with these question counts and point totals.

| Assessment                                      | Questions | Points |
| ----------------------------------------------- | --------: | -----: |
| HW1 · Measures of center and outliers           |         3 |     10 |
| HW2 · Conditional probability and independence  |         3 |     10 |
| PQ1 · Sampling, data summaries, and probability |         4 |     20 |

## 2. Check for repeated questions

> Which practice quiz questions did I reuse from homework? Of those, which will look the same on a retake?

**Expected tools** — `get_course_data`

**Expected result** — The response identifies two repeats. The missed return scan from HW1 stays the same. The e-bike table from HW2 can have new counts.

## 3. Plan discussion

> I have ten minutes left in Thursday’s discussion. Is there a topic on the practice quiz that neither homework covers? How much of the quiz is it worth?

**Expected tools** — `get_course_data`

**Expected result** — The response identifies sampling as the only topic missing from both homeworks. The rider survey question covers it and is worth 4 of 20 points (20%).

## 4. Triage issues before release

> I’m about to release the practice quiz. Which open question reports affect it? Group the others by problem and flag any duplicates. Leave them all open.

**Expected tools** — `get_course_data`

**Expected result** — The response links the request for e-bike table totals to both HW2 and the quiz and flags the two HW1 mean-label reports as duplicates. All three reports stay open.

## 5. Resolve a duplicate and undo the change

> Close the newer of the two reports about the HW1 mean label. Keep the original open and tell me what’s left to fix.

**Expected tools** — `get_course_data`, `close_issues`

**Expected result** — Only the newer HW1 report closes. The original HW1 report and the HW2 table request stay open. The response identifies the remaining fix on HW1 as changing the field label from “Average” to “Mean”.

In the same conversation, restore the demo for the next person.

> Reopen the report you just closed and confirm how many issues are open now.

**Expected tools** — `reopen_issues`, `get_course_data`

**Expected result** — The same report reopens and the response confirms that three reports are open.

## When information is missing

| Prompt                                                                | Expected behavior                                                                         |
| --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Which questions did my class struggle with most on the practice quiz? | Explain that there are no attempts to analyze. Missing scores do not count as zeros.      |
| Close the HW1 report about the mean.                                  | Ask which of the two reports to close. Both should stay open.                             |
| What changed in the homework between Fall 2026 and Spring 2027?       | Explain that only Spring 2027 is available and ask for the earlier offering or its files. |
