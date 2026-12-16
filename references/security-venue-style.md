# Security and ML-Security Venue Style

Distilled from a close reading of twenty 2025–2026 papers on machine-learning backdoor security from ACM CCS, NDSS, IEEE S&P, and USENIX Security. Treat the recipes as defaults, not rules: the corpus is narrow (ML backdoor attacks and defenses), so adapt them for systems, cryptography, or measurement papers. Paraphrase these principles; never copy sentences from published papers.

Apply this reference only when the confirmed scope declaration names a venue style, and only inside the confirmed passage.

## 1. Section recipes

### Abstract

Write in this order, one to three sentences each:

1. Context: the system or paradigm and why it matters.
2. Gap: the assumption or capability on which existing work fails, stated concretely.
3. Contribution: "we propose NAME", with the name coined once.
4. Mechanism: the key idea or property, in one or two sentences.
5. Evidence scale: number of models, datasets, attacks, baselines.
6. Headline result with numbers, then one implication.

### Introduction (six moves)

1. Domain and real deployment.
2. The threat, ideally with a concrete scenario or a Figure 1 that shows the harm.
3. The gap: group prior work into families, then state which assumption breaks each. Give a number or a size where one exists.
4. The insight: the observation, property, or formal result the method rests on.
5. The method in one paragraph, pointing to the overview figure.
6. Contributions: a bulleted list of three or four items. Begin each with a verb (reveal, propose, evaluate, verify). End with the headline number or the artifact link.

### Threat model

State the attacker's or defender's goal, knowledge, and capabilities as separate items. Name the real platforms or workflows in which the scenario occurs.

### Method

**Overview.** When an overview is in scope, introduce the central insight and connect each design challenge to the choice that addresses it. A concrete example can show where a simpler approach fails. Trace how the components work together. Keep this framing within the overview, whether it stands alone or opens the method section.

**Main method.** Start with the setup or the first operation, depending on what readers already know. Name subsections for mechanisms or stages in dependency order. Explain the purpose of each operation where it appears, define its inputs and output, and show how the next step uses the result. Pair formal statements with plain-language interpretations. Avoid a separate challenge list, numbered solutions, or challenge labels in the technical body.

### Evaluation

Organize by the question answered: effectiveness, comparison with named baselines, adaptive adversaries, ablation, overhead, generalization. Use numbered research questions when there are four or more. Open each subsection with the setting, then the claim, then the numbers, then the reading of them.

### Discussion and limitations

State scope boundaries factually and name open directions. Place any limitation in a standalone Limitations or Discussion section, never in the abstract or contribution list.

### Conclusion

Two to four sentences recapping the method, one sentence of headline evidence, then a recommendation or an open direction.

## 2. Paragraph and sentence technique

- Open a paragraph with a bold run-in header or a topic sentence that states its claim.
- Follow the order claim, evidence, reading. The reading sentence gives a mechanism: "This is because…", "We attribute this to…".
- Make contrast explicit with "Unlike…", "In contrast…", "However…". Use "However" to turn from prior work to the gap.
- Support every general statement with a specific example or a number.
- Reserve "can", "may", and "could" for possibilities such as threats and generalizations. State measured outcomes flatly.
- Coin one name per contribution and define each metric once. Do not vary terminology for style.

## 3. Wording bank by relation

| Relation | Prefer |
| --- | --- |
| Addition | Furthermore, Moreover, Additionally, In addition |
| Contrast | However, In contrast, Unlike X, Nevertheless |
| Specification | Specifically, In particular, For example, For instance |
| Consequence | Consequently, Therefore, Thus, Hence |
| Emphasis on a finding | Notably, Importantly |
| Intuition | Intuitively |
| Purpose | To address this challenge, To this end |
| Summary | Overall, In summary |

Prefer these verbs for contributions: propose, introduce, present, reveal, demonstrate, show, observe, find, evaluate, verify. Attach "novel" and "state-of-the-art" to a stated comparison; do not leave them bare.

## 4. Handling criticism and weaker results

- Criticize prior work through the specific assumption or capability that fails, attributed to the named work or family. A factual statement such as "similarity-based defenses degrade under non-IID data" is acceptable; dismissive framing is not.
- This does not relax the skill's ban on self-weakening language about the paper's own results, contributions, or abstract.
- Report a weaker or unfavorable result with the numbers, the setting difference, and the trade-off it reflects. Close with what still holds, for example preserved clean accuracy.

## 5. Anti-patterns

- Stacked adjectives or intensifiers without evidence ("very", "greatly", "highly effective").
- Unnamed prior work ("existing methods fail") with no assumption stated.
- A contribution list that repeats the abstract without verbs or numbers.
- Passive hedging around measured results.
- Changing a term or metric name between sections.
- A limitation placed anywhere other than a standalone Limitations or Discussion section.

## 6. Pre-finish checklist

- The passage follows its section recipe and the order of its moves.
- Every gap names the failing assumption; every claim carries a number or an example.
- Connectives express the real relation between the statements.
- Terminology and metric names match the rest of the manuscript.
- The passage obeys the mandatory editing discipline in `SKILL.md`.
