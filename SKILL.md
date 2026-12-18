---
name: edit-paper-with-history
description: Edit or revise academic-paper prose while preserving a scope-confirmed, timestamped, human-readable editing history. Use for manuscript editing, rewriting, shortening, polishing, restructuring, or terminology changes in LaTeX, Markdown, or other text paper sources when exact target sections or ranges must first be confirmed, the original text and its core idea summarized, and every completed addition, deletion, and replacement recorded as exact before-and-after passages. On request, apply empirical ML style, security venue style or ABC structure. (v2026.12.18.2)
---

# Edit Paper With History

Use a confirmation gate and a current-text baseline to keep paper edits bounded and auditable. Treat the target repository's existing content, including uncommitted changes, as user-owned.

## 1. Declare and confirm scope

Inspect the requested source files, then present a scope declaration containing:

- repository-relative target paths;
- one or more exact locators per file: section or subsection title, heading-to-heading interval, line interval, or quoted start and end anchors;
- the editing objective;
- optionally, a [writing style](#writing-style-options-opt-in) and the section type being edited (for example, "security venue style, introduction" or "ABC structure, methodology"); name a style only when the user asks for it, together with any user-supplied structure file;
- any read-only evidence source the edit draws on, such as a code repository or result files the user names;
- explicit exclusions, including adjacent sections that must remain unchanged.

Use section titles or quoted boundary anchors whenever line numbers may drift. Do not edit yet. Wait for explicit user confirmation of the declaration even when the initial request appears precise.

If the user expands or changes the scope later, issue a revised declaration and obtain confirmation again. Do not silently include synchronized copies, bibliography files, appendices, or nearby prose.

Before editing, resolve any wording exception under the [mandatory editing discipline](#mandatory-editing-discipline).

## 2. Capture the current baseline

After confirmation and immediately before editing:

1. Record a timezone-aware start timestamp.
2. Capture the current contents of every target file or confirmed passage in a uniquely named temporary directory outside the repository.
3. Read the captured passage and write a concise original-text summary and core idea or argument.
4. Note important qualifications, evidence boundaries, terminology, citations, or notation that the edit must preserve.
5. When a writing style is confirmed, note the applicable section guidance from each selected reference.

Use this capture—not Git `HEAD`, a commit, or a hash—as the session baseline. Never attribute pre-existing worktree changes to the current edit.

Keep the capture temporary. Do not add snapshots, manifests, or draft history records to the repository. If the session is aborted or produces no text change, remove or abandon the temporary capture and create no editing-history record.

## 3. Edit only the confirmed passage

Make the requested paper edit without crossing a confirmed boundary. Preserve user changes outside the captured scope and follow repository-specific manuscript instructions.

For a multi-file session, edit only the confirmed scope in each listed file. A conceptual need for synchronization does not authorize editing an unlisted source.

### Mandatory editing discipline

- Exclude self-weakening language about the paper's own work from edited main-text prose, including the abstract: "unfortunately," "merely," "still lags behind," "limited improvement," "rather than," and equivalent dismissive framing. The listed expressions are excluded even when intended as neutral comparisons. This ban concerns the paper's own results and contributions; describe prior work or an assumption that fails factually, naming the specific work or assumption, without dismissive wording.
- If such wording is necessary, present its exact text, justification, and location in a standalone Limitations section; obtain explicit user acknowledgement before applying the edit, pausing if the need arises during editing. General scope confirmation alone does not approve an exception. Confirm any required scope expansion under step 1. An exception permits the wording only in that Limitations section.
- Use transition words that express the actual relationship between statements, such as "Furthermore" for addition and "Consequently" for an evidence-supported consequence.
- State every evidence-supported advantage relevant to the passage explicitly, including its benefit and applicable conditions.
- Explain unfavorable results through supported differences in setting, goals, and reasonable trade-offs, using factual, neutral wording. Preserve numerical comparisons, uncertainty, and substantive qualifications where needed to interpret claims. If an explanation is unestablished, state that uncertainty; do not invent causes, conceal outcomes, or imply unsupported benefits.

### Writing style options (opt-in)

Apply a style only when the confirmed scope declaration names it. A topic, venue name or request to polish prose alone does not select a style.

- **Security venue style** — [references/security-venue-style.md](references/security-venue-style.md): section recipes, paragraph technique, and a wording bank distilled from top-tier security venues. Use it to bring prose toward ACM CCS, NDSS, IEEE S&P, or USENIX Security conventions.
- **ABC structure** — [references/abc-paper-structure.md](references/abc-paper-structure.md) gives section-specific guidance for claims, explanations, and evidence. When the user supplies their own structure file, read it, follow it wherever it differs from the bundled reference, and keep the reference's sources-of-content rules.
- **Empirical ML style** — [references/ml-writing-style.md](references/ml-writing-style.md) guides the presentation of ML methods, findings and comparisons. Use the guide's section examples when helpful. A request to inspect the corpus alone does not authorize a manuscript edit.

For any selected style, distinguish the overview from the main method by the passage's purpose. Reserve the basic idea and challenge–solution pairs for the overview. Organize the main method by the technical steps or components. A method-only edit does not require adding an overview.

When combining selected styles, follow the user's confirmed priorities. Otherwise use ABC for section structure, security venue style for threat framing and security terminology, and empirical ML style for ML mechanisms, experiments and interpretation. If ABC and security venue style are the only selections, keep ABC's structure and use security venue guidance for technical exposition and wording. A user-supplied structure takes precedence over the bundled structure.

Read each selected reference before editing and use its relevant guidance within the confirmed passage. A style reference never overrides the confirmation gate, the scope boundary, or the mandatory editing discipline above, and it never authorizes changing claims, numbers, citations, or notation. Draw required content only from the manuscript and the declared evidence sources, read those sources without modifying them, and list any required element that lacks supporting material as unfilled instead of inventing it.

Apply this discipline only within the confirmed editing scope. Preserve exact original wording in baseline captures and history records, including expressions excluded from final manuscript prose.

### Optional revision interval marks

Do not insert revision marks by default. Insert them only when the user explicitly requests marked revisions, and include that request in the scope declaration.

For manuscripts that define `\revisionmarkson`, `\revisionmarksoff`, `\revbegin{<id>}`, and `\revend{<id>}`:

- enable the marks with `\revisionmarkson` only in a confirmed preamble scope;
- when the preamble defines `\revisionmarkson` itself, place the enabling call only after `\newif\ifrevisionmarks`, `\newcommand{\revisionmarkson}{...}`, `\newcommand{\revbegin}{...}`, and `\newcommand{\revend}{...}`; retain the initial false state until those definitions are complete;
- preserve LaTeX comment semantics: when `%%` separates prose source lines, make `%%` the final content on its physical line and start the next prose or revision-mark command on the following line; never write `%% <prose>` or `%% <revision command>` on one line unless deliberately commenting out the remainder;
- place every `\revbegin` and `\revend` on an uncommented source line, and ensure that an interval crossing `%%` delimiters keeps all intended prose outside the comment portion of each line;
- wrap every changed interval, and no unchanged surrounding text, as `\revbegin{<short-stable-id>}<edited text>\revend{<short-stable-id>}`;
- use the same short, stable identifier at both boundaries of an interval;
- retain or disable the markers only as requested; do not silently leave visible revision markup in a normal manuscript build.

Report whether revision marks were inserted and whether they were enabled for rendering.

If an out-of-scope or concurrent modification appears:

- stop the session;
- preserve user work;
- do not overwrite or broadly revert the file;
- report the conflict and request direction;
- do not emit a completed history record.

## 4. Account for every completed change

Compare the temporary baseline directly with the final current text. Review both a line-oriented diff and, when useful for dense prose, a word-oriented diff.

Group adjacent edits only when they form one coherent replacement. Record every session-owned:

- addition;
- deletion;
- replacement;
- movement of text, represented as a deletion plus an addition unless exact before-and-after blocks make the move unambiguous.

For each entry, provide:

- repository-relative path;
- confirmed scope;
- change type;
- original and final line locators when available;
- exact `Before` passage;
- exact `After` passage;
- a concise factual reason; for a style-guided edit, name the recipe element or principle applied (for example, "states the failing assumption of prior work" or "ABC: adds the evidence for the claim").

Use `(empty)` for the missing side of a pure addition or deletion. Do not use vague statements such as "polished wording" in place of exact passages. Do not claim unchanged words or lines were changed.

## 5. Write the completed history

Create `editing_history/` at the target repository root only after the edit is complete and non-empty. Copy [assets/editing-history-template.md](assets/editing-history-template.md) and fill every applicable field.

Name the record:

`YYYY-MM-DDTHH-MM-SS+HH-MM--short-scope.md`

Use a filesystem-safe, timezone-aware completion timestamp and a short lowercase hyphenated scope slug. Keep paths repository-relative. One record may cover multiple files only if their scopes were confirmed together.

Before finishing, verify:

- the record says `completed`;
- start and completion timestamps include timezones;
- every target path and confirmed locator appears;
- each scope has an original summary and core idea;
- the exact before-and-after entries reproduce the complete session diff within the confirmed scope;
- no session-owned change falls outside the confirmed scope;
- the edited prose follows the [mandatory editing discipline](#mandatory-editing-discipline), and the history records any acknowledged exceptions using the template fields;
- when a writing style was confirmed, the record names it and lists every required element left unfilled for lack of supporting material;
- every `%%` used as a prose separator in a marked edit terminates its physical source line, so no intended prose or revision command is accidentally commented out;
- no hash, Git custody claim, commit, or push was added unless separately requested.

Report the edited paths, the new history-record path, and any unfilled structure elements to the user.
