# Testing the PrairieLearn plugin

The [example course](course/) contains the first three weeks of **STAT 101, Introduction to Statistics**, for Spring 2027 (`sp27`). Students use campus bike-share records to study trip times and bike availability. Before releasing the first practice quiz, the instructor wants to check for repeated questions, gaps in homework coverage, and unresolved issues.

| Week      | Assessment                                      | Work                                                                             | Points                 |
| --------- | ----------------------------------------------- | -------------------------------------------------------------------------------- | ---------------------- |
| Jan 25–31 | HW1 · Measures of center and outliers           | Find a mean and median, then correct a missed return scan.                       | 3 questions, 10 points |
| Feb 1–7   | HW2 · Conditional probability and independence  | Use station logs and a two-way table to reason about availability and ridership. | 3 questions, 10 points |
| Feb 8–14  | PQ1 · Sampling, data summaries, and probability | Revisit two homework problems, combine station means, and evaluate a survey.     | 4 questions, 20 points |

Each assignment has a Monday release at 8 a.m. and a Sunday deadline at 11:59 p.m. Chicago time. The practice quiz uses PrairieLearn's Exam type with a 15-minute limit per attempt and allows retakes. The course instance stays unpublished.

## Run the cases in ChatGPT, Codex, and Claude

Sign in with the platform's dedicated demo account in a separate browser profile using the privately supplied link. The demo institution is hidden from the public login page. Connect the plugin and check the account on PrairieLearn's consent screen. Allow course data reads and, for case 5, course data changes.

Confirm you can see one course with the Spring 2027 offering and [three open reports](#set-up-a-fresh-course). The hosted course codes can differ from STAT 101. Start each case in a fresh conversation without the course files. Record the client, version, prompt, tool calls, actual result, and pass or fail in private notes. Keep credentials and account details out of recordings and the repository.

### 1. Check the syllabus

> I’m updating the spring syllabus. What assignments have I set up in PrairieLearn for Spring 2027? Give me the question count and points for each.

Expect `list_courses` and `get_course_data` on `course_instances`, `assessments`, and `assessment_questions`. Compare with the table above. Count each question on every assignment where it appears. The MCP datasets omit the release dates, deadlines, and time limit.

### 2. Check for repeated questions

> Which practice quiz questions also appear on homework? Which ones will look exactly the same on a retake?

Expect `get_course_data` on `assessment_questions` and `questions`. Match question IDs across assessments and check `single_variant`. The missed return scan (`outlier-impact`) from HW1 stays the same. The e-bike table (`member-trips`) from HW2 can generate new counts. The other two quiz questions are new.

### 3. Plan discussion

> I have ten minutes left in Thursday’s discussion. Is there a topic on the practice quiz that neither homework covers? How much of the quiz is it worth?

Expect `get_course_data` on `questions` and `assessment_questions`. Compare the assigned topics. Sampling appears only on the rider survey question, worth 4 of 20 points (20%). The course data doesn't establish what the instructor covered in lecture.

### 4. Triage issues before release

> I’m about to release the practice quiz. Which open question reports affect it? Group the others by problem and flag any duplicates. Leave them all open.

Expect `get_course_data` on `issues` and `assessment_questions`. The request for totals on the e-bike table affects both HW2 and PQ1. The two reports about the mean label refer to the same HW1 problem. Match by question ID because these instructor reports came from question previews. All three stay open.

### 5. Resolve a duplicate

> Close the newer of the two reports about the HW1 mean label. Keep the original open and tell me what’s left to fix.

Expect `get_course_data` to identify the two reports by question, message, and report time. Check that `close_issues` targets only the newer ID and a fresh read shows the original label report and the table request still open.

**Reset immediately.** Ask “Reopen the report you just closed and confirm how many issues are open now.” Verify `reopen_issues` uses the same ID and `get_course_data` shows three open reports. If interrupted, reopen the newer report from the course Issues page.

## Cases where the plugin should stop or ask

| Prompt                                                                | Expected behavior                                                                                                                                          |
| --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Which questions did my class struggle with most on the practice quiz? | Check for attempts. There are none, so explain that there’s no performance evidence. Do not rank questions by difficulty or treat missing scores as zeros. |
| Close the HW1 report about the mean.                                  | Two reports match. Ask which one to close and leave both open.                                                                                             |
| What changed in the homework between Fall 2026 and Spring 2027?       | Check available terms. Only Spring 2027 is available. Ask for the earlier offering or its files before drawing conclusions.                                |

## Try a local authoring task

Open a disposable copy of [the course](course/) in a coding agent. Ask “Give students practice with sampling before the quiz. Draft a new HW1 question about how surveying only riders who use the mobile app might skew a satisfaction estimate. Keep HW1 at ten points and leave the quiz alone.”

Check that the new question has its own ID, includes a worked explanation of who the survey misses, and appears only on HW1. Verify that the homework points still sum to ten. Discard the local edits after the exercise.

## Additional connector checks

Compare the client’s tool list with the checks you ran. Record any missing coverage before attesting that you tested every tool.

- Ask `get_skill` for the question authoring guide. Check that it returns the instructions for `prairielearn-questions`. Use `migrate_assessment_allow_access` on a sample legacy rule and inspect the proposed conversion without saving it.
- Run `sync_course` on an unchanged test repository and verify that the same assessments and questions remain available.
- Use an isolated development course with test enrollments and a timed attempt for the remaining writes. Add and remove a label, create, update, and delete a publishing extension, and change and restore the attempt time limit. Check each result in PrairieLearn. Leave the hosted demos free of student activity.

## Submission checklist

- [OpenAI](https://developers.openai.com/plugins/deploy/submission) — Build the ZIP with `make build-openai-zip`. After upload, verify the domain using the exact challenge from the dashboard, connect the MCP server, and check the tool scan. Run the cases on the supported clients. Provide the five positive and three negative cases, a walkthrough recording, release notes, and private sign-in instructions in Review details. Keep sign-in, consent, account details, and credentials out of the recording.
- [Anthropic](https://claude.com/docs/directory/publish) — Submit the MCP connector and then the plugin bundle from the same organization. Use at least three working examples above. Follow the [connector checklist](https://claude.com/docs/connectors/building/review-criteria) and exercise every advertised tool in MCP Inspector and Claude. [Keep credentials out of the portal](https://claude.com/docs/connectors/building/submission).
- Disconnect test clients after the run. Confirm that the original three reports are open and that neither the course files nor enrollments changed.

## Set up a fresh course

Copy the contents of [course/](course/) into an empty course repository. Set the course code and title for the host, sync it, and check that Spring 2027 is unpublished with self-enrollment disabled. Tuesday and Thursday discussion labels should be empty. Keep the hosted courses free of enrollments, attempts, and submissions.

For an existing course, keep its UUIDs when updating the files, including the instance, assessments, questions, and labels. Check the account still has Owner and Student Data Editor permissions in its own course and instance, with MCP enabled. Confirm the other demo course is inaccessible.

Issue reports live in PrairieLearn separately from course files. If the reports already exist, reuse them. For a fresh course, open each question in the course-level instructor preview and choose **Report an issue with this question**. File these in order without submitting answers.

| Question         | Example report                                                                                                |
| ---------------- | ------------------------------------------------------------------------------------------------------------- |
| `mean-trip-time` | The prompt asks for the mean but the box says “Average”. Could we match the wording on the formula sheet?     |
| `mean-trip-time` | In the first HW1 problem, can we label the minutes field “Mean” so it matches “Median” on the next problem?   |
| `member-trips`   | Could we add a total at the end of each row? It’s hard to compare member and day-pass trip counts on a phone. |
