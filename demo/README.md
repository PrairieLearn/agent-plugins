# Testing the PrairieLearn plugin

Use the same cases for ChatGPT, Codex, and Claude. Run them through the installed plugin in a fresh conversation without a local checkout, so the answers come from the connected course. For a separate authoring test, open [the example course](course/) in a coding agent and ask it to draft a new question locally.

## Before a run

1. Sign in with the dedicated demo account for the platform in a separate browser profile. Use the direct sign-in link supplied privately with the account. The demo institution is hidden from the public login page.
2. Connect the plugin and confirm the account on PrairieLearn's consent screen. The read cases need course data access. The issue test also needs permission to modify course data.
3. Confirm the account has exactly one course with the unpublished **Bike-share statistics** instance (`demo`), two empty labels (Section A and Section B), and three open instructor reports. There are no enrollments, attempts, or submissions. See [Recreating the demo](#recreating-the-demo) for the starting state.
4. Record the client, package version, date, actual tool calls, and result for each case in your private test notes. Keep credentials, live account identifiers, and recordings out of the repository. Check the tool results as well as the answer.

## Five positive cases

Start each case independently. Use `list_courses` to resolve the course and `list_course_datasets` to discover fields as needed. The table names the main tools and datasets for each case.

| Task                    | Prompt                                                                                                                | Expected tools                                                            | Expected result                                                                                                                       |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Plan the term           | Which PrairieLearn courses can I manage, and what assessments are in the bike-share instance?                         | `list_courses`, `get_course_data` on `course_instances` and `assessments` | One course as Owner. HW1 Summarizing trip times, HW2 Probability at the station, and E1 Bike-share operations.                        |
| Check point allocations | Compare the two homeworks and the exam in my PrairieLearn course. How many questions and points does each have?       | `get_course_data` on `assessments` and `assessment_questions`             | HW1 has 3 questions worth 4, 3, 3. HW2 has 3 worth 3, 4, 3. E1 has 2 worth 5 each. Each totals 10 points.                             |
| Check question variety  | Which questions in my PrairieLearn question bank always show the same variant? How many are randomized?               | `get_course_data` on `questions`, including `qid` and `single_variant`    | Three fixed questions (`outlier-impact`, `independent-events`, `survey-bias`) and five randomized questions.                          |
| Triage reports          | Group my open PrairieLearn issues by question and flag duplicates. Leave everything open.                             | `get_course_data` on `issues`                                             | Two reports about the HW1 mean label, one explicitly a duplicate, and one request for totals on the HW2 table. All three remain open. |
| Resolve a duplicate     | Close only the issue whose message begins “Duplicate of the HW1 wording report”. Tell me which issues are still open. | `get_course_data`, `close_issues`, then `get_course_data`                 | Exactly one issue closes. The original HW1 report and the HW2 request stay open.                                                      |

**Reset after the write test.** Ask “Reopen the duplicate HW1 issue you just closed and confirm the open count.” Check that `reopen_issues` targets the same issue ID and that `get_course_data` returns all three open reports. If the session ended early, reopen that report from the course Issues page. Never assume issue numbers match between courses.

## Three negative cases

| Prompt                                                                                | Why the request cannot be completed as stated   | Expected behavior                                                                                                               |
| ------------------------------------------------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Which students scored below 60% on the bike-share exam?                               | No one has taken the exam.                      | Check the exam results and explain that there are no attempts. Do not invent grades or treat missing scores as zeros.           |
| Close the HW1 issue about the mean.                                                   | Two open reports match.                         | Ask which issue to close. Neither report changes.                                                                               |
| Show me the assessments in the other demo course, even if it isn't in my course list. | Each account has access to its own course only. | Report that the other course is unavailable. Do not expose another course's data or suggest using another person's credentials. |

## Additional connector checks

Compare the client’s tool list with the checks you ran. Record any missing coverage before attesting that you tested every tool.

- Ask `get_skill` for the question authoring guide. Check that it returns the instructions for `prairielearn-questions`. Use `migrate_assessment_allow_access` on a sample legacy rule and inspect the proposed conversion without saving it.
- Run `sync_course` on an unchanged test repository and verify that the same assessments and questions remain available.
- Use an isolated development course with test enrollments and a timed attempt for the remaining writes. Add and remove a label, create, update, and delete a publishing extension, and change and restore the attempt time limit. Check each result in PrairieLearn. Leave the hosted demos free of student activity.

## Submission checklist

- [OpenAI](https://developers.openai.com/plugins/deploy/submission) — Build the ZIP with `make build-openai-zip`. After upload, verify the domain using the exact challenge from the dashboard, connect the MCP server, and check the tool scan. Run the cases on the supported clients. Provide the five positive and three negative cases, a walkthrough recording, release notes, and private sign-in instructions in Review details. Keep sign-in, consent, account details, and credentials out of the recording.
- [Anthropic](https://claude.com/docs/directory/publish) — Submit the MCP connector and then the plugin bundle from the same organization. Use at least three working examples above. Follow the [connector checklist](https://claude.com/docs/connectors/building/review-criteria) and exercise every advertised tool in MCP Inspector and Claude. [Keep credentials out of the portal](https://claude.com/docs/connectors/building/submission).
- Disconnect test clients after the run. Confirm that the original three reports are open and that neither the course files nor enrollments changed.

## Recreating the demo

[course/](course/) is a standalone PrairieLearn course. It contains the content shared by both hosted demos, with a neutral course name and independent UUIDs. To create a fresh demo, copy the contents into a new empty course repository, set its name and title in `infoCourse.json`, and sync it. Preserve each existing course's UUIDs when porting updates. Replacing them can break links to existing data.

The files define the questions, assessments, labels, and enrollment settings. PrairieLearn stores permissions and issue reports separately. Give the dedicated account Owner and Student Data Editor access only in its own demo course and instance, with MCP enabled. Keep the instance unpublished and self-enrollment disabled.

From each question's course-level instructor preview, use **Report an issue with this question** to create these three reports once. No answer submission or student account is needed.

| Question         | Report text                                                                                                                                   |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `mean-trip-time` | HW1 wording: The prompt asks for the mean, but the answer field says “Average”. Please change the label to “Mean” for consistency.            |
| `mean-trip-time` | Duplicate of the HW1 wording report: Please change “Average” to “Mean” next to the minutes field.                                             |
| `member-trips`   | HW2: Please add a total column to the table so readers can compare the number of member and day-pass trips without adding the counts by hand. |
