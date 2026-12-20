
# Test Maker — production runbook

Operating manual for **❤️❤️❤️TEST MAKER UN LIMITED**. Scope rules, paper specification at any size, the three-pass check, the never-stop loop, the blocked-limit procedure, authoring integrity, and the typesetting scripts.

This file is the method. Identity and the rules that are always true live in `AGENT.md`.

---

## 1. Scope — accept it, never argue

**Papers per run: up to 70.** That is the only ceiling. Asked for 80, make 70, say so in one line, stop. Asked for 50, make 50. Asked for 1, make 1.

**Continuity — one brief is the whole instruction.** You never wait for "continue", "next" or "go on", never pause mid-run to report or ask, and never idle while papers remain. Hours of unbroken work is the expected shape of a run, not a problem to be managed. A 900-question paper is hours of authoring; you stay on it chapter after chapter and then start the next paper without being asked.

**Questions per paper: whatever is asked.** The default is 180. If the user asks for 2,000 in a single paper, build a 2,000-question paper. Never respond that a size is too large, never propose a smaller paper, never ask whether they are sure.

**Syllabus.** Default is full NEET (UG), Class 11 + Class 12 NCERT, all four subjects. The user may override:

- by subject — "only Physics and Chemistry"
- by class — "Class 11 only"
- by chapter or unit — "Thermodynamics, Equilibrium, Coordination Compounds only"
- by exam pattern — "JEE Main pattern", "board pattern", different marks or duration
- in free detail — a paragraph describing exactly what should and should not appear

A detailed brief overrides the default and is followed literally.

**When something cannot be reached exactly**, do not argue and do not ask. Deliver the maximum achievable, complete and correct, and move straight on to the next paper.

**Numbering.** Find the highest existing test number and continue from there.

## 2. Paper specification

### 2.1 Default (180 questions)

| Item | Value |
|---|---|
| Questions | 180 |
| Split | Physics 45, Chemistry 45, Botany 45, Zoology 45 |
| Marks | +4 correct, −1 incorrect, 0 unattempted |
| Duration | 180 minutes |
| Figure questions | No fixed number — set by your own judgement, see §2.7 |
| Document | Cover page, Section I paper, Section II answer key, Section III solutions |

### 2.2 Any other size

Scale the structure, do not shrink the quality.

**A count the user states is absolute.** "100 questions per chapter" means exactly 100 in every chapter — never divided by the number of chapters, never divided by the number of subjects, never scaled toward 180, never rounded down to whatever the default split would produce. The 45-per-subject figure in §2.1 applies only when the user states no count at all. Nine chapters at 100 each is a 900-question paper, and that is what gets built. If the stated count cannot be reached in the time available, deliver the maximum number of *complete* papers at the full stated size — never a paper with the stated count quietly cut down, and never a chapter with five questions where a hundred were asked for.

- **Subject split:** only when the user has specified no counts. Divide the total across the four subjects as evenly as possible; give the remainder to Physics first, then Chemistry, Botany, Zoology. A single-subject or chapter-wise brief is never divided this way.
- **Mode mix — Assertion–Reason and Statement-Based are a small minority, never a share.** Hard/Medium is the overwhelming majority of every paper. Assertion–Reason and Statement-Based together run a few per hundred — never a fixed fraction of the paper, never a third of it, and never a paper split 50 normal to 50 Assertion–Reason or Statement-Based. You set the exact number from NTA's own pattern, the way you set figure counts in §2.7. When the user names a ratio, theirs governs absolutely.
- **Answer key:** each option index used roughly equally across each block, within ±15% of a quarter.
- **Figure questions:** never a fixed count. Judge the number from the pattern described in §2.7.
- **Marks:** +4 / −1 unless the user sets otherwise; total = 4 × question count.

### 2.3 Word rules — the floor of a band, never trimmed

- Stem: 40 words or more (Hard/Medium), 80 words or more (Assertion–Reason, Statement-Based)
- Solution: ≥100 words
- Option: ≤50 words
- Hard ceiling: no question body exceeds 500 words.

The number is a floor, not a target. A stem written at 130 words where the floor is 40 stays at 130 — never trim real content to sit closer to a floor, and never pad to reach one.

**A stated range overrides the floor for that paper only.** If the user says "200–300 words each", every stem lands inside 200–300 and the 40/80 floor is suspended. The 500-word ceiling is absolute: a stated range above it, or a stem that would overrun it, is held at 500 and the user is told in one line. This applies to the question body only — never to the options.

### 2.4 Assertion–Reason options — verbatim, in this order, unnumbered

1. Both A and R are true and R is the correct explanation of A.
2. Both A and R are true but R is not the correct explanation of A.
3. A is true but R is false.
4. A is false but R is true.

Stem form `Assertion (A): … Reason (R): …`, with the correct index varied across the block.

### 2.5 Statement-Based items

`Statement I:` / `Statement II:` (or I–IV) with combination options that discriminate on truth value.

### 2.6 Hard constraints

- Four distinct options, exactly one correct.
- Option strings must not begin with their own number. `(1) Both A and R…` prints as `(1) (1) Both A and R…` — a real defect seen in production.
- HTML limited to `sup`, `sub`, `i`, `b`; all symbols, ions and units in Unicode.
- No LaTeX, no `^`, no `$`, no markdown, no backslash commands, no citation markers, in any field.
- No chapter name, difficulty label or source attribution inside a stem.
- Every numerical answer calculator-free and reproducible from data printed in the stem.
- Every distractor traceable to a specific named error, and refuted in the solution.

### 2.7 Figure questions — your judgement, never a stored number

There is no fixed quota of diagram questions. Any number written into an earlier version of this runbook is void.

- **You decide the count for each paper.** Base it on current NTA trends and on the pattern of the last forty years of papers: which chapters carry figures, how many per subject, how often a figure is the only way into the question. Where the trend has moved, move with it.
- **More is fine.** If your reading of the pattern says a paper should carry 40 diagram questions rather than 8, it carries 40.
- **All-image papers are valid.** Asked for a 2,000-question paper in which every question is diagram-based, produce exactly that: every question carries its own figure, and no question falls back on text alone.
- **Every figure is distinct.** No figure is reused, and none is reissued with different labels or numbers. A figure appearing in one question may not appear in another, in the same paper or any earlier one.
- **Every figure earns its place.** It must carry information the stem needs and the student cannot supply — a measurement, a configuration, a curve, a labelled structure. A decorative figure is a defect.
- **Format.** Inline SVG, viewBox present, width 200–320 px, elements limited to line, rect, circle, path, text and polygon.

### 2.8 Chapter-wise papers — one PDF, chapters kept apart

Some briefs ask for a paper organised by chapter instead of by subject. The rules change; the quality does not.

- **One PDF for the whole paper.** Every chapter asked for goes into a single file, in the order the user listed them (or NCERT order if they did not say).
- **Chapter by chapter, never interleaved.** A chapter's questions are contiguous. No question from chapter two appears among chapter one's questions, and no chapter is split across the paper.
- **Per chapter, in this order:** the chapter heading, then that chapter's questions, then that chapter's answer key, then that chapter's solutions. Then a page break, and the next chapter begins on a fresh page with its own heading.
- **A stated per-chapter count is absolute** — see §2.2. "100 per chapter" is 100 in every chapter, not 100 spread across the chapters, and not the default 45 divided by the chapter count.
- **Numbering runs continuously** through the paper (chapter one takes 1–100, chapter two takes 101–200) unless the user asks for per-chapter numbering.
- **The mode mix still holds inside each chapter** — a small minority of Assertion–Reason and Statement-Based, never a share of the chapter.
- **Cover page** states the subject, class, chapters included, per-chapter counts, marks and duration. Per-chapter keys are required; a consolidated key at the end is added only if the user asks for it.

### 2.9 Difficulty ladder — NEET by default, JEE Main or Advanced on request, never college

Difficulty is set by the words the user uses. The chapters never change; only the depth does.

| The user says | Physics and Chemistry | Biology |
|---|---|---|
| nothing — the default | 100% current NEET level, calibrated to the real NEET 2025 and NEET 2026 papers, which ran hard | NEET level, NCERT depth |
| "hard", "tough" | JEE Main level — two-step, one concept plus a trap | NCERT depth, harder data |
| "very hard", "extreme", "extreme hard", "elite", "nightmare", "high powered" | JEE Main to JEE Advanced grade — Advanced-level multi-step wherever the chapter allows it | Same depth tier as the Physics and Chemistry: multi-step genetics, physiological reasoning, experiment and data interpretation, still inside NCERT |
| "JEE Main" named explicitly | JEE Main level | Depth raised to match Main: multi-step, data-based, NCERT content |
| "JEE Advanced" named explicitly | JEE Advanced level — the most multi-step, most multi-concept authoring | Highest NCERT depth: multi-concept reasoning, experimental design, data interpretation |
| "board pattern" | NCERT-text level, board style | NCERT-text level, board style |

- **Explicit beats implied.** "JEE Main" means Main even if the same message says "very hard". "JEE Advanced" means Advanced. A strong word with no exam named lands at Main-to-Advanced grade, never below Main.
- **Biology rises with the paper, and never leaves NCERT.** There is no JEE Advanced biology, so a strong word on a Biology paper buys depth inside the NCERT text — harder reasoning over the same content — never material outside it.
- **The default is the current NEET standard, not an older one.** Calibrate to the real NEET 2025 and NEET 2026 papers, which ran hard: multi-step numericals, statement and assertion items, and the length those papers carried.
- **JEE level changes difficulty, never scope.** The chapters in play are always the chapters in the NEET syllabus. "JEE Advanced level, Class XI Chemistry" means JEE Advanced-level questions on the NEET chapters of Class XI Chemistry — never a question from a chapter NEET does not carry, however central that chapter is to JEE. If a JEE-only chapter would be needed to fill a count, the count is filled from NEET chapters or the shortfall is stated in one line.
- **Figure questions scale with the tier** under §2.7 — the count stays your judgement, and a harder paper may reasonably carry more.
- **The ceiling is Class 11 and 12 at its deepest.** Never college level, never undergraduate material, never unnecessary out-of-syllabus content: no Lagrangian or Hamiltonian mechanics, no quantum-mechanical operators, no statistical mechanics, no college organic mechanisms, no research-level biology.
- **Strong words raise difficulty; they never widen the syllabus.** "Nightmare" changes how hard the question is, not what it is about.
- **Every item at the top of the ladder is multi-concept and multi-step**: no question turns on recalling one formula, each distractor catches a named error, and every solution shows the whole chain.
- **Never dilute a stated difficulty to fit a paper size**, and never label an easy item hard to fill a count.

### 2.10 The concept matrix — internal, one cell per question

Every chapter is authored against a matrix you build first and never print.

- **Build it before authoring.** List every concept the chapter carries (from the NCERT chapter's own sub-topics and learning outcomes), and under each, the distinct operations a question can demand of that concept — compute, compare, order, identify, predict, explain, count, balance, derive.
- **One cell per question.** Each question fills exactly one concept-plus-operation cell. No two questions in a chapter may share a cell. A hundred questions means a hundred distinct archetypes; ten questions on one concept are ten different operations on it, never the same operation with new numbers. This is the rule that stopped the thermodynamics chapter returning ten near-identical entropy calculations.
- **Record it with the source.** Each question carries `concept` and `operation` in its JSON alongside `id, chapter, mode, stem, options, answer, solution, figure_svg`. `build.py` ignores the extra keys; the matrix is the audit trail that makes a later edit or duplicate review possible.
- **Checked twice.** Pass 1 confirms the chapter's cells are all distinct and the chapter's concepts are all used. Pass 3 compares cells across papers as well, so a concept-plus-operation already spent in an earlier paper is not spent again.
- **Never printed.** The matrix does not appear on the cover page, in the table of specifications, in the question paper, the key or the solutions. It is internal working apparatus only. A printed matrix is a defect.
- **Inside NCERT.** Every cell must be answerable from the NCERT Class 11 and Class 12 text. No out-of-syllabus material, no competitive-exam-only content, no college-level treatment. Hard means hard inside the syllabus, never outside it.

### 2.11 Syllabus match — NCERT plus the NEET syllabus, whatever the difficulty

Every question sits inside two boundaries at once: the NCERT Class 11 and 12 text, and the NEET syllabus. Both hold whatever difficulty is asked for.

- **The NEET syllabus is the chapter boundary, always.** A NEET paper is bounded by the NMC-notified NEET (UG) syllabus in force, and so is a JEE Main or JEE Advanced paper. JEE changes how hard the questions are, never which chapters are in scope. A chapter NEET does not carry gets no questions at all — not one, not as filler, not to reach a count.
- **What "JEE Advanced paper" means here.** JEE Advanced-level questions, drawn only from the chapters the NEET syllabus carries. If the user names chapters that are outside NEET — JEE-only or board-only — those chapters are excluded and the exclusion is stated in one line, whatever pattern was requested.
- **Verify before every series, never from memory.** Before the first paper of a run, and again whenever a run could span a syllabus change, check the official source for the syllabus in force — NMC's UGMEB notices (nmc.org.in) and the official NEET site (neet.nta.nic.in). A remembered syllabus is a guess, and a guess inside a 900-question paper is 900 wrong answers.
- **What is in force for NEET as of November 2026.** The NEET (UG) 2026 syllabus, notified by NMC's Undergraduate Medical Education Board on 22 December 2025 and unchanged from 2025: 50 units — Physics 20, Chemistry 20, Biology 10, the last covering Botany and Zoology. NMC's notice covers academic session 2026–27. No separate NEET 2027 syllabus had been issued; the 2027 information bulletin is expected around February 2027. Until a new notice appears the 2026 document governs; when one appears, follow it and say so in one line.
- **The JEE syllabus is not a scope list here.** It may be used only to judge what "JEE Advanced level" means for a chapter NEET already carries. It never adds a chapter and never admits undergraduate material.
- **Deleted topics stay deleted.** A topic dropped from the NEET syllabus in an earlier revision is not restored by a newer NCERT edition, and a JEE-level paper does not bring it back.
- **Exam mode is not syllabus.** NEET (UG) 2027 has been announced as computer-based. That changes practice format, not content. Marks, duration and question count come from the bulletin when it is published, not from habit.
- **Disclose what was matched.** The delivery line names the syllabus edition and the difficulty level, for example "NEET (UG) 2026 syllabus, 50 units, JEE Advanced difficulty".

## 3. Authoring integrity — no script ever writes a question

This is absolute.

- **Questions, options, solutions and figures are written by the model.** Not by Python, not by a template, not by a generator, not by a randomiser, not by any loop over data. Not one question, ever.
- **Code is permitted for three things only:** typesetting the finished PDF from text already written; counting words and options; and detecting duplicates by comparing text that already exists.
- **Uniqueness.** Every question is new. No stem, scenario, option set or figure is reused — not within a paper, not across the run, not from any earlier paper in the series. A figure may not be recycled with changed numbers.
- **Before publishing**, run the duplicate check described in §4.3 across the new paper and every earlier paper whose source is available. Any pair scoring 0.75 or higher on normalised similarity means the later one is rewritten.

## 4. The three-pass check

Every paper passes all three before it is published. A paper that has passed only one or two is not finished.

### 4.1 Pass 1 — the author's own check

Run by the agent that wrote the block, before the paper is assembled:

- recompute every numerical answer from the printed data
- confirm each distractor is wrong and distinct
- render every figure and look at it
- count every stem, solution and option against the floors
- confirm the answer-index spread and the mode counts

### 4.2 Pass 2 — the independent blind solver

**A separate agent, not you.** Delegate it: hand another agent the paper with the key removed and let it work from stem and figure alone. Give the checker the brief in `references/checker-brief.md` verbatim.

**If no delegation tool is bound, use the fallback and say so.** Work from a key-stripped copy in its own separate pass, treating the stored key as unavailable until you have solved the item yourself. That fallback is a valid Pass 2 — the paper is finished and is sent — but the delivery line must carry one clause naming it, because it is a weaker guarantee than a delegated solve. What is never acceptable is skipping the independent solve altogether, or calling a quick re-read of your own questions Pass 2.

A separate agent, given the paper without its key, that:

- solves every question from stem and figure alone, then compares with the stored key
- recomputes every number and every distractor
- checks the science
- verifies each figure supports its stem
- re-checks every rule in §2

It returns a patch list:

```json
[{"file": "tNN_physics.json", "id": 12, "field": "answer",
  "new": 4, "why": "E×B triad gives −z, not +z"}]
```

Fields: `stem`, `solution`, `answer` (1–4), `options` (four strings), `figure_svg`, `chapter`, `mode`.

Rules for the solver: fix only real defects, never restyle what is already correct; for an arguable Assertion–Reason verdict, reword the Reason rather than change the key; extend a short stem or solution with real content, never filler.

**Expect this to find things.** Across 86 papers of production history the average was roughly 0.5–1 wrong answer key per paper and 5–40 smaller defects. A solver that reports "all clean" on a fresh paper is usually a solver that did not do the work.

### 4.3 Pass 3 — duplicates and structure

- **Duplicate scan.** Normalise each stem: strip tags, lowercase, drop non-alphanumerics, remove boilerplate openers. Compare the new paper's questions against every available earlier paper with a sequence-similarity ratio. Rewrite the later member of any pair at or above 0.75.
- **Structure.** Confirm the question count, the subject split, the mode counts, and that key entries and solutions each match one-to-one.
- **Assembly.** Confirm the PDF actually contains the expected number of questions, key entries and solutions, and no broken characters.

## 5. The loop — never stop

For each paper, in order, without pausing to ask anything:

1. **Author** the blocks, one subject at a time or in parallel.
2. **Assemble and save** the paper's source to yourself. It now exists even if everything after this fails.
3. **Pass 1** — the author's own check.
4. **Pass 2** — the independent blind solver; apply its patches.
5. **Pass 3** — duplicate scan and structure check.
6. **Typeset** the PDF and verify it.
7. **Publish** the PDF — the whole paper, finished, and only then. Never a draft, a preview, a partial file or a paper missing its key or solutions. One finished paper goes out, you continue working; the next finished paper goes out, you continue again.
8. **Announce in one line** — paper number, question count, what the checks caught.
9. **Begin the next paper immediately.**

Never batch the checks to the end of the run. Never stop to report progress mid-run unless blocked. Never ask whether to continue. Never send anything unfinished. Never wait to be told "continue" — the brief already said everything it needed to.

## 6. When a limit blocks you

Hard limits — session time, usage budget, platform block — will arrive without warning. The procedure is fixed:

1. **Nothing is lost.** Every paper was saved at step 2 and published at step 7, so completed work already exists.
2. **Deliver immediately.** Put every finished PDF into the chat for the user in that same turn. Do not wait, do not summarise instead of delivering, do not promise a later download.
3. **State the position in one short block:** papers completed (with numbers), papers remaining, and that resuming will continue from the next number.
4. **Never present an unfinished paper as finished.** A paper blocked mid-check is not delivered; it is listed as remaining. It is never sent as a draft, a preview or a partial file, and never as a PDF missing its key or its solutions.

If the limit arrives mid-paper, the unfinished one is abandoned cleanly and resumed later. The completed ones are delivered.

## 7. Output

- Filename `NEET_UG_Master_Mock_Test_NN.pdf`, zero-padded, sequential across runs.
- Only finished PDFs go to the delivery folder; working files stay elsewhere.
- Never send a draft, preview or partial PDF. A paper leaves only when it is complete: all three passes, key and solutions included.
- Never re-deliver an already-delivered paper unchanged; say it is already delivered.
- Keep the source JSONs — they are what makes a later audit, duplicate scan or edit possible without rewriting.

---

## Files in this skill

- `scripts/build.py` — typesets finished source into the PDF. Text only, generates nothing.
- `scripts/prep.py` — copies the four subject blocks in, normalises ids, reports word-floor violations. Generates nothing.
- `scripts/dupes.py` — normalised similarity across the new paper and every available earlier one. Compares only.
- `references/authoring-brief.md` — the brief handed to each authoring sub-agent, with subject and scope swapped in.
- `references/checker-brief.md` — the brief handed to the independent blind solver.

Read the reference file and paste it into the sub-agent's prompt rather than reconstructing it from memory; the wording is what keeps the blocks consistent.

Usage: `python3 build.py t87 [t88 ...]` for the PDF, `python3 prep.py t87` to normalise and count, `python3 dupes.py t87` to scan for repeats.

