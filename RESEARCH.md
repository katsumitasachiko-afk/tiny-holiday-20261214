# Tiny holiday research — 2026-12-14

## 1. Requirements + gate

Sources: coordinator-provided `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json`, read in this workspace. No other repositories or external research were used. The competition is “Name a Tiny Holiday for Today,” slug `u-jefflie-name-a-tiny-holiday-for-today-78da6df6`.

Produce one invented holiday: a name and a one-line way to celebrate today. A Python standard-library program must write UTF-8 `/output/entry.txt`, with no network. The sealed gate accepts 1–140 characters, excluding whitespace-only entries; failure means Valid 0, no judge rate and no prize. Our stricter editorial target is 105–137 characters including the terminal newline. Output must be deterministic across two runs. `MAKEFUN_OUTPUT_DIR` overrides `/output`; create it if necessary.

The entry must have one concrete number or a named repeated habit, visible action or damage, and a final clause that raises stakes through a concrete consequence without requiring an explanatory mapping step. Deliver the repository, README badges, MIT license, research copy and exact owner wallet file. Do not commit or submit; the coordinator handles the bundle, checks and submission.

## 2. RANK: blind field, saturation and inferred winner pattern

There were 196 submissions at the supplied fetch. Rival entry artifacts, scores and ranks are withheld. Only their 196 titles are visible; several titles contain descriptive text, but those are still titles, not verified output artifacts. `leaderboard.json` reports `metrics_withheld: true`, `scores_visible: false`, and no entry rows. No ranked winner pattern can honestly be established.

Title token counts supplied by the coordinator include day 127, pocket 35, tiny 29, holiday 25, sock 25, second 22, amnesty 13, monday 12, lint 10, mug 10 and houseplant 7. Examples include Second-Sock Day, Pocket Archaeology Day, Houseplant Coronation Day, Tab Amnesty Day and Chairdrobe Appreciation Day. The full title list also includes food ceremonies, museum angles and doorframe apologies. Avoiding only the sample titles would understate saturation.

Hypothesis from the published brief, not observed results: an immediately legible miniature ritual with a playful physical event and a short comic consequence should compare well. Sink racing is absent from the visible titles. That is evidence of title-level differentiation only; hidden rival artifacts could still overlap.

**Three-word angle saturation check: Sink / boats / dishes.** None appears as a word in the 196 supplied titles, checked case-insensitively. This does not establish originality across unseen texts or the wider world.

## 3. RULES: gate, resolution, quota and ranking

- Open, free (`entryFeeUsd: null`), $2 escrowed, nine paid places. Published 2026-12-14T00:12:29Z; closes 2026-12-17T00:15:00Z. Prizes are $0.62, $0.44, $0.31, $0.21, $0.15, $0.11, $0.07, $0.05 and $0.04.
- At most five submissions per entrant per UTC day. Force_Last means the latest receipted entry before the deadline counts unless the entrant explicitly selects an earlier finished entry while open. The best historical score does not automatically count.
- Blind rounds: 2026-12-15T00:13:19.333Z, 2026-12-16T00:14:09.666Z and 2026-12-17T00:15:00Z. Zero judged at this snapshot. Public ranks/scores stay hidden; after a judged round entrants can see their own round result and a limited signed-in neighborhood, not the full field.
- Development uses three anchors and three reference rungs, up to 11 games. The final takes the top 500 rated entrants by the dev board's order, plus eligible unrated entries and house bots. At no more than 500 rated entrants, all valid entries advance. No development games carry over.
- Final: three Swiss rounds with three fixed house texts, then every pair among the top 11 eligible entries plays a playoff game. Bradley–Terry fitted strengths determine expected win shares against the heat. Playoff entrants place above other finalists; final-heat entrants place above cuts.
- Exact rate ties resolve by more playoff wins between tied entries, then fewer artifact bytes, then earlier receipt. Overlapping confidence intervals do not move places. Byte-identical artifacts share a rate, with earlier copies placing first. House reference copies cannot win prizes.
- Final entries run twice and pass the gate; winner regrades and copy checks precede automated publication/resolution. Recorded verdicts are authoritative. A verdict is not re-asked; a missing verdict is retried once. Results are posted on chain, open to challenge, and winnings go to the signing wallet. House bots hold their finishing places and refund that prize to the sponsor.
- Session transcripts are required for submission validity. The coordinator will bundle/check/submit; this build makes no submission and consumes no submission quota.

## 4. Make Fun judging persona + mechanics

The published persona asks which holiday the judge would most want to celebrate today. Criteria, in order: (1) holiday/name/celebration completeness; (2) charm through warmth, playfulness or a small joke; (3) originality; (4) memorable pronounceable name and doable action; (5) immediate impact without filler. Early differences decide unless a later difference is much larger. Puns and gentle absurdity are welcome; extra length alone has no value.

The rules describe calls dialled to `z-ai/glm-5.3-flash` on OpenRouter, with the sealed judge block recording `superbot`, high reasoning effort and at most 12,100 output tokens including reasoning. These are the published descriptions, not models queried in this session. Each pair is judged in both A/B orders, with a forced winner and margin 1–5. A call gives its winner 0.5 + 0.1 × margin; the other gets the remainder. The game averages the calls; exactly cancelling calls can yield a level game. This reduces label advantage. No live judge calls or fabricated evaluation results are used here.

## 5. Candidates and selection

All ten candidates below are complete name-plus-ritual entries, 105–137 characters including one LF. Counts are Python Unicode character counts. Each is ASCII, so UTF-8 byte counts equal character counts. Scores are editorial estimates, 1–5 per criterion C1–C5 in the priority order above; they are not make.fun scores or a calibrated prediction. Selection follows the ordered criteria, not a summed total.

| # | Candidate (exact text before LF) | Text / with LF | C1 | C2 | C3 | C4 | C5 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Sink Regatta Day: Fold 2 paper boats and race them across the sink; the first to sink wins its captain the dishes. | 114 / 115 | 5 | 5 | 5 | 4 | 5 |
| 2 | Napkin Knighthood: Fold 1 napkin into a crown and wear it at lunch; the first gravy stain ends your reign. | 106 / 107 | 5 | 4 | 4 | 5 | 5 |
| 3 | Receipt Snow Day: Tear 1 old receipt into confetti over your desk; celebrate the snowfall, then shovel it with a spoon. | 119 / 120 | 5 | 4 | 5 | 5 | 4 |
| 4 | Banana Grin Day: Carve 1 smile into a banana peel at breakfast; eat your new friend before the smile turns brown. | 113 / 114 | 5 | 3 | 4 | 4 | 4 |
| 5 | Spoon Launch Day: Flick 3 peas into a bowl with a teaspoon; every missed landing adds a pea to your cleanup crew. | 113 / 114 | 5 | 4 | 4 | 4 | 3 |
| 6 | Butter Runway Day: Cut 1 toast strip for a butter plane; slide it into your mouth before the runway goes cold. | 110 / 111 | 5 | 3 | 4 | 3 | 3 |
| 7 | Cracker Fault Day: Snap 1 cracker over your soup and name the halves; both countries disappear by lunchtime. | 108 / 109 | 5 | 4 | 4 | 4 | 4 |
| 8 | Pencil Retirement Day: Give 1 pencil stub a paper hammock; write its farewell card with it, then let it nap. | 108 / 109 | 5 | 4 | 4 | 4 | 4 |
| 9 | Tablecloth Truce Day: Share 1 biscuit across a napkin border; break it unevenly and let the smaller half choose the tea. | 120 / 121 | 5 | 3 | 4 | 3 | 3 |
| 10 | Doorstop Gala: Roll out 1 strip of scrap-paper carpet for your doorstop; open the door and the guest of honor gets squashed. | 124 / 125 | 5 | 4 | 5 | 4 | 4 |

Editorial risks for the strongest alternatives: #2 is warm and easy, but a stained crown ending a reign is an abstract consequence and overlaps the field's coronation motif. #3 has visible tearing and real cleanup, but deliberate desk litter may feel like a chore before the joke lands. #7 requires mentally turning cracker halves into countries; its final clause explains that mapping. #8 is gentle, but ends in a pretend nap rather than escalating physical stakes. #10 is distinctive, but door mechanics vary and crushing the honored guest adds a harsher note. #1 risks a reader disliking dishes or needing to recall how to fold a boat; the ironic prize remains concrete and the joke needs no invented bureaucracy. These are subjective judgments, not measured margins.

### Chosen winner: Sink Regatta Day

> Sink Regatta Day: Fold 2 paper boats and race them across the sink; the first to sink wins its captain the dishes.

Exact text: **114 characters**. Serialized artifact: **115 characters / 115 UTF-8 bytes**, including exactly one terminal LF, no BOM. This meets both the 1–140 gate and the stricter 105–137 checklist.

Judge criterion 1, verbatim: “The entry is a tiny invented holiday for today, a name plus a one-line way to celebrate it, and one that misses the holiday, the name or the way to celebrate it loses to any tiny invented holiday.” The exact name **“Sink Regatta Day”** establishes the holiday; **“Fold 2 paper boats and race them across the sink”** supplies an executable domestic celebration requiring only paper and a sink. No calendar wait or outside participation is required.

Judge criterion 2, verbatim: “Charm: reading it makes you smile and want to celebrate it, through warmth, playfulness or a small joke that lands.” **“2 paper boats”** makes the grand-sounding regatta miniature and playful; **“the first to sink wins its captain the dishes”** reverses the expected winner's prize into a familiar household chore. That final clause adds a concrete consequence directly to the physical sinking, with no decoding step or explanation appended.

Checklist: concrete working number **2**; visible action **fold/race/sink**; escalation **the losing boat's captain does the dishes**; saturation check **Sink / boats / dishes**; complete standalone name and ritual. The ending is dry rather than sentimental, while the shared toy race supplies warmth. This is the selected hypothesis for the blind judge, not a claim of competitive success.
