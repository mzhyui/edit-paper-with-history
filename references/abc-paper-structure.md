# ABC Paper-Structure Template

When the confirmed scope calls for the ABC structure, read the manuscript and the supplied code repository before rewriting. Use academic prose suited to the target conference and domain. If the user also requests [security venue style](security-venue-style.md), use ABC for section and paragraph order.

Apply this reference only inside the confirmed passage. It governs structure and paragraph order; it never authorizes inventing claims, numbers, citations, components, or notation.

## 1. The ABC principle

Write every paragraph, and every component of an evaluation subsection, in this order:

- **A. Claim**: what it is, or what this paragraph is going to do.
- **B. Explain**: why we do this, or why it works.
- **C. Evidence**: specifically how it works, or what exactly we did — a mechanism, an example, a formula, or a number.

Make A the first sentence of the paragraph. Do not end a paragraph on B; the paragraph is complete only once C is given.

Prefer terminology familiar to readers in the domain, especially in the abstract. If an unfamiliar term is essential in the Introduction, give a short, intuitive explanation at first use. For terms needed in later sections, give a brief formal definition in Preliminary before readers encounter them there.

## 2. Labels that link sections

The template threads numbered labels through the paper. Coin each label once and keep it identical everywhere it appears:

| Label | Introduced in | Answered in |
| --- | --- | --- |
| Limitations L1, L2, L3 of existing work | Introduction, paragraph 3 | Introduction, paragraph 5, move C (one mechanism per limitation) |
| Categories of existing work | Introduction, paragraph 2 | Related Work, one paragraph per category |
| Challenges C1, C2, C3 | Methodology, challenges subsection | Methodology, solutions subsection (one-to-one) |
| Research questions RQ1, RQ2, … | Evaluation, opening paragraph | Evaluation, one subsection per RQ |

Three limitations and three challenges are the template's default count. Use the count the material supports; never pad to three or merge distinct items to reach it.

## 3. Section recipes

### Abstract

One or two sentences per move, in this order:

1. Background.
2. Limitation of existing work.
3. Our solution.
4. Why it works.
5. How it works.
6. What the effect is, with the headline numbers.

### Introduction (seven paragraphs)

1. **Background**: why the motivating problem is important.
2. **Existing work**: how prior work addresses it, briefly, grouped into categories.
3. **Limitations**: the limitations of existing work, labeled L1, L2, L3.
4. **Key insight or observation.** State the observation that motivates the design and explain why it suggests a way to address the preceding limitations.
5. **Our work**, written with ABC:
   - A. claim what the work is;
   - B. explain it, characterizing the part that most distinguishes it from previous work;
   - C. how it works, mapping each mechanism to the limitation it resolves (L1, L2, L3).
6. **Effect.** Report the measured comparison with the relevant baselines. Give the metric, values, and conditions that support each claimed improvement.
7. **Contributions.** Summarize the paper's contributions in an itemized list.

Paragraph 3 states the limitations of *prior work*. It never holds the paper's own limitations, and it is not the standalone Limitations section that the skill's wording-exception rule refers to.

### Related Work

- One paragraph per category of existing work named in Introduction paragraph 2, in the same order.
- One closing paragraph on the distinction of our work: what characterizes it as novel and different from the existing work.

### Preliminary

- One subsection per set of concepts the reader needs before advancing.
- One subsection **Problem statement**: what the problem or task is, formalized mathematically.

### Methodology

- **Threat model** subsection, when the paper is a security paper.
- **Basic idea** subsection: one example that conveys the intuition behind the work and why it achieves the expected effect.
- **Challenges** subsection: realizing the basic idea requires addressing C1, C2, C3. Write each challenge with ABC — what the challenge is, why it is challenging, and specifically where the difficulty lies.
- **Solutions** subsection, one solution per challenge, with ABC — what the solution is, why it works, and how exactly it works.

### Design Details

- **Overview** subsection, with ABC: which components the work is composed of, how they work as a whole, and how an input goes through the workflow.
- One subsection per component, each written with ABC.

### Evaluation

Open with four paragraphs:

1. The research questions (RQs) the evaluation answers.
2. Datasets and baselines: which ones, why they were chosen, and how they were prepared.
3. Evaluation metrics, and why they were chosen.
4. Experiment setup: evaluation environment, hyperparameters, and similar settings.

Then one subsection per RQ, each with three components, each component written with ABC:

1. **Experiment content**: what is run and why.
2. **Results**: what was measured, with the numbers.
3. **Observations**: the insight or conclusion the results support.

### Conclusion

Summarize the paper with ABC: what is proposed; why it works well and outperforms others; how exactly it does so.

## 4. Sources of content

- Ground implementation details in the manuscript and supplied code. Trace measured effects to reported results in the manuscript or named result files. Treat supporting code and result files as read-only.
- If a required element lacks support, such as a missing baseline value for Introduction paragraph 6, list it as unfilled in the report and the history record. Insert a placeholder only when the user asks for one.
- A recipe that implies edits outside the confirmed scope (for example, Related Work paragraphs that must mirror a rewritten Introduction paragraph 2) does not authorize them. Report the needed synchronization and wait for a revised scope declaration.

## 5. Pre-finish checklist

- The passage follows its section recipe and the order of its moves.
- Every paragraph opens with its claim and ends with its evidence.
- Every label (L, C, RQ, category) is coined once and answered one-to-one where the table in section 2 says.
- Every number traces to the manuscript or a named result source.
- Unfilled elements are listed, not invented.
- The passage obeys the mandatory editing discipline in `SKILL.md`.
