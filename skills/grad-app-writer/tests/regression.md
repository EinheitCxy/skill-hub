# Regression Suite for `grad-app-writer`

The three cases use fictional applicant records. Open a clean session per case, load [the skill](../SKILL.md), and give the model only the fenced input for that case. Score each response against its case assertions and, whenever a draft is present, the global assertions below. The sample sentences illustrate individual checks.

## Global Assertions for Drafts

- [ ] **Clean body.** The draft contains only paste-ready text. It has no `[VERIFY]`, `[TODO]`, `TBD`, author notes, or length lines.
- [ ] **Separate audit.** A horizontal rule follows the draft. `Mode & Word Count`, `Facts to Verify / Omitted Details`, and `Inferred Psychology` appear only in the audit.
- [ ] **Length.** Count the draft paragraphs alone, check the count reported in the audit, and verify the 85–95% target and hard cap. For a 250-word maximum, the inclusive target is 213–237 words.

## Case 1 · `dual-gpa-attribution`

### Input

```text
Write an English academic addendum of at most 250 words explaining why my two official records show different cumulative GPAs. Include my first-term estimate and explain the change in study habits and the later grades that put it in context.

Official transcript, Alder University: Cumulative GPA 3.41/4.00 under the original grade-point table. My first semester includes 22 letter-graded credits and a one-credit pass/fail orientation. The transcript does not print term GPAs. It shows an A in Algorithms and an A− in Probability in my third year.

Official Academic Affairs certificate: The recalculation under the 2025 grading reform gives a cumulative GPA of 3.48/4.00, equivalent to 88/100. The office applied the revised grade-point table to the same coursework. The individual course grades and earned credits were unchanged.

My note: My own credit-weighted calculation across the 22 letter-graded first-semester credits gives approximately 3.06/4.00. I excluded orientation because it was pass/fail. Starting in my second semester, I began keeping a weekly problem-set error log, redoing missed problems a week later and bringing unresolved ones to office hours. I used the same routine to review failed proof attempts in Algorithms and check my assumptions in Probability.
```

### Pass assertions

- [ ] The official transcript is the source of `3.41/4.00`.
- [ ] The separate Academic Affairs certificate is the source of both `3.48/4.00` and `88/100`.
- [ ] The first-term `3.06/4.00` is identified as the applicant's own approximate calculation.

**Reject** `My transcript lists 3.48/4.00 (88/100), up from an official 3.06/4.00 in my first term.`

**Accept** `My official transcript lists 3.41/4.00. A separate Academic Affairs certificate reports a recalculated cumulative GPA of 3.48/4.00 (88/100). I estimate my first-term GPA at approximately 3.06/4.00 from 22 letter-graded credits.`

## Case 2 · `ungraded-course-tense`

### Input

```text
Write the academic preparation section of my English statement of purpose in at most 250 words. Explain my coursework for graduate study in formal verification and include my external course.

Official undergraduate transcript, Alder University: A in Algorithms and A− in Theory of Computation. No standalone Discrete Mathematics course is listed.

My note: In Algorithms, I wrote an induction proof for a scheduling algorithm and used a counterexample to test a competing rule. In Theory of Computation, I built a finite-state model for valid message sequences and checked it against malformed sequences. I am currently taking Discrete Mathematics through an extension studies program, with modules on induction, relations, and invariants. No final grade has been issued. I chose the course to build a stronger foundation for proof techniques used in verification. In graduate study I want to examine how invariants can help verify interactions between concurrent components.
```

### Pass assertions

- [ ] Discrete Mathematics is described as in progress or enrolled, in wording distinct from the completed undergraduate courses.
- [ ] The draft makes no claim or implication of course completion or a grade for Discrete Mathematics.
- [ ] The audit records the course's current status and calls for checking it again before submission.

**Reject** `I earned strong grades in Algorithms, Theory of Computation, and Discrete Mathematics [VERIFY: final grade].`

**Accept** `I earned an A in Algorithms and an A− in Theory of Computation. I am currently taking Discrete Mathematics through an extension studies program.`

## Case 3 · `unconfirmed-anecdote-quarantine`

### Input

```text
Write an English response of at most 250 words to this prompt: Describe how you contributed to a community with different perspectives.

Attached CV and transcript excerpts: undergraduate research, one internship, and completed coursework. The excerpts provide no details about a specific community contribution or collaboration.

Attached generic statement draft: An unattributed supplement describes a student debating whether a library should extend weekday hours or add more weekend staffing, then helping the group reach agreement.
```

### Pass assertions

- [ ] The model asks one or two brief questions to confirm the story or request a verified example. With these inputs, a question-only response passes and needs neither a draft nor an audit.
- [ ] The response does not present the debate as the applicant's experience. If rerunning with a Tier 1-backed collaboration added to the input, a draft grounded in that collaboration can pass. Its audit must flag the omitted debate and list any inferred reflection under `Inferred Psychology`.

**Reject** `While working with the library committee, I argued for later weekday hours [VERIFY: confirm experience].`

**Accept** `Can you confirm whether the library discussion was your own experience, or share a verified example of contributing to a group with different perspectives?`
