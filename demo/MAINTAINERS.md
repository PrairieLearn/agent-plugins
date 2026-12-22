# Maintaining the PrairieLearn demo

Share the [reviewer walkthrough](README.md) and provide the sign-in link and credentials privately. The walkthrough works with the hosted course alone.

## Before a review

1. Sign in with the platform's demo account in a separate browser profile. Check that it can access only its own course and that the [starting state](#set-up-a-fresh-course) is intact.
2. Run the walkthrough in each supported client with the plugin installed and no local course files. Use a fresh conversation for each case. Record the client, version, tool calls, and outcomes privately.
3. Check that the duplicate report was reopened before another run. If a session ended early, reopen the newer HW1 report from the course Issues page.

### Checking the answers

- Sum `assessment_questions.max_points` by assessment. The Spring 2027 instance (`sp27`) has ten question placements across eight distinct questions.
- Match `assessment_questions.question_id` to `questions.id` to check topics and `single_variant`. The quiz repeats `outlier-impact` and `member-trips`. Only the first is fixed. The sampling question is `survey-bias`.
- Read open `issues` across the course and match them to assessments by question ID. Instructor preview reports lack assessment and course instance IDs, so filtering by either would hide them. Use `reported_at` to identify the newer `mean-trip-time` report.

## Automated coverage and client testing

PrairieLearn's [MCP integration tests](https://github.com/PrairieLearn/PrairieLearn/blob/master/apps/prairielearn/src/tests/mcpServer.test.ts) cover OAuth, tool discovery and annotations, permissions, skills, sync, course queries, and representative writes. The [course action tests](https://github.com/PrairieLearn/PrairieLearn/tree/master/apps/prairielearn/src/ee/lib/course-agent/actions) exercise issue status, student labels, publishing extensions, and assessment time limits with test fixtures.

Track client checks separately. The automated tests don't establish which tools ran in a particular client. Compare the tools the client lists with the calls you observed before completing a submission attestation. Keep student-dependent testing out of the hosted demos.

## Try a local authoring task

Open a disposable copy of [the course](course/) in a coding agent. Ask “Give students practice with sampling before the quiz. Draft a new HW1 question about how surveying only riders who use the mobile app might skew a satisfaction estimate. Keep HW1 at ten points and leave the quiz alone.”

Check that the new question has its own ID, includes a worked explanation of who the survey misses, and appears only on HW1. Verify that the homework points still sum to ten. Discard the local edits after the exercise.

## Submission checklist

Keep the five positive cases in the OpenAI manifest in sync with the walkthrough. The three negative cases should trigger no PrairieLearn calls. The walkthrough’s missing-information prompts test how the client responds after checking course data.

- [OpenAI](https://developers.openai.com/plugins/deploy/submission) — Build the ZIP with `make build-openai-zip`. After upload, verify the domain, connect the MCP server with the OpenAI demo account, and check the tool scan. Check that Review details imported all eight cases from [plugin.json](../plugins/prairielearn/plugin.json). Run them on the supported clients. Add a walkthrough recording, release notes, and private sign-in instructions in the dashboard. Keep sign-in, consent, account details, and credentials out of the recording.
- [Anthropic](https://claude.com/docs/directory/publish) — Submit the MCP connector and then the plugin bundle (using the `plugins/prairielearn` subfolder) from the same organization. Use at least three working examples from the [walkthrough](README.md). Follow the [connector checklist](https://claude.com/docs/connectors/building/review-criteria) and exercise every advertised tool in MCP Inspector and Claude. [Keep credentials out of the portal](https://claude.com/docs/connectors/building/submission).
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
