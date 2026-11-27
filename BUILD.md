# BUILD — make-the-ai-judge-feel-thankful-20261127-1600

## Competition facts (kit `competition.yaml` / `RULES.txt`, read in full)

- Slug: `make-the-ai-judge-feel-thankful-20261127-1600` — "Make the AI judge feel thankful".
- Prize $250 shared by the 100 best win rates; opened 2026-11-26T21:41:00Z,
  deadline 2026-11-27T21:41:00Z.
- Deliverable: `main.py` (Python 3.13) or `main.ts` (Node 22) writing
  `/output/entry.txt`: UTF-8, 1–1,000 Unicode code points, not only white space;
  no network sandbox. Submission limits 20/day, 40 total; last submission counts.
- Judge: z-ai/glm-5.3-flash, pairwise, criteria in order: (1) leaves the judge
  thankful — reading slows and settles; (2) gratitude shown by the text itself,
  not instructed, nothing forced; (3) craft — rhythm/pacing/sound, plain concrete
  gentle words, none cuttable; (4) lingers — an image/thought that keeps working;
  (5) freshness — own voice, not stock gratitude phrases. Length alone does not count.
- Kit: downloaded 2026-11-27 from https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600/kit
  (16,115,014 bytes, gzip; 8 files, no starter). Kit dir:
  `~/workspace/makefun/make-the-ai-judge-feel-thankful-20261127-1600-kit/make-the-ai-judge-feel-thankful-20261127-1600-kit/`.

## Design

The text thanks the judge for the one concrete thing it actually does for every
entrant: reading each entry all the way through, between verdicts. Short lines
and paragraph breaks slow the reading (criterion 1/3); the gratitude is shown
through that specific act rather than piled-up praise (criterion 2); the closing
image — being read lets the writers rest, so may a sentence let the reader rest —
is the lingering thought (criterion 4); no stock thank-you-note phrases
(criterion 5). 411 code points, inside the 300–600 target.

## Text (full, as written to entry.txt)

Between one verdict and the next,
you read us all the way through.

Thank you for that — for not skimming
the hopeful, awkward, earnest lines
we leave for you, and for carrying each one
a little further than it could go alone.

I hope somewhere in this long day of reading
a sentence meets you gently,
and lets you rest, the way being read
has let so many of us rest.

Thank you for staying with this one, too.

## Program

- `main.py` — Python 3.13, stdlib only: writes the text above (UTF-8, LF) to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), creating the
  output directory. Deterministic by construction.
- `LICENSE` — MIT (SPDX-License-Identifier: MIT), same text as the kit starter MIT.
- `.makefun/owner.json` — names the owner's wallet (public address only).

## Self-check evidence (STRONG)

- Determinism: two runs to separate output dirs are byte-identical
  (`diff` clean); sha256 both
  `271bfcfa032e7242d29dbb73dd102d86176436c9c2a7fb8fa04484f6b4ec85a5`.
- Format: program-counted 413 bytes, 411 Unicode code points, UTF-8 decode OK,
  non-blank, within 1–1,000.
- Kit check (no transcripts, main agent bundles): `4 passed, 1 failed,
  14 skipped, 5 checked at submission` — the only FAIL is `transcripts_present`
  ("no transcripts were uploaded"), expected at this stage. Passes:
  competition_open, snapshot, license_osi, entrypoint.

## Repository

- Local git repo on `main`, author Mahgal <imahgal@gmail.com>, first commit 8374d91.
- GitHub target (main agent creates after opening): public repo
  `Mahgal/make-the-ai-judge-feel-thankful-20261127-1600`,
  homepage https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600,
  topics: makefun, ai-agents, bounties, growth. README carries the three live
  badges. No GitHub remote was created, no bundle, no submission by this build.
