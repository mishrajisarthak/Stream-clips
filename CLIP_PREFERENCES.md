# Clip preferences

## Objective and taste

Find Instagram Reel-worthy Hindi/Hinglish Valorant moments with a complete, understandable story. Prioritise teammate banter, trolling, overconfidence, unexpected failures and funny conversations. Aim for 2–5 strong candidates when available; never fill a quota with weak material. The isolated “at least nobody survived” remark was rejected.

The creator's detailed editorial feedback is preserved in [EDITORIAL_WORKFLOW.md](EDITORIAL_WORKFLOW.md). Apply it to future analyses. The original account-controls cut below is the benchmark for conversational comedy. Later feedback supersedes older coarse time ranges and earlier approval when it identifies missing context.

## Approved reference style: notbruce16

The creator confirmed that the supplied Inspiration videos are by notbruce16 and approved this storytelling approach for future clip selection and storage. Prioritise one understandable situation: setup or confident claim → actual gameplay or conversation → payoff → brief useful immediate reaction. For teammate banter, retain the initiating line and the reply, escalation or callback that makes it funny. A reaction is optional when the punchline already provides the strongest ending.

Keep the attempt and outcome visible when they explain a reversal; do not reduce the story to a boast followed by death. Use a short, specific, curiosity-provoking title grounded in the actual moment. Suggested reaction emphasis, reframing or captions should serve the joke and the creator's own identity; the reference avatar or effects are not requirements.

When storing each candidate, explain who is involved (or mark uncertain), what was expected, what actually happened, why it is funny and where the story ends. Put the context in the existing Markdown story/why-it-works fields and JSON `editor_notes`; keep segment purposes explicit. Include any essential earlier setup or later callback, exclusions, and narrowly scoped verification needs so the editing agent can work without rediscovering the joke. Preserve source links, thumbnails and the existing date/title/video-ID folders. This reference style does not relax the combined 30-second limit or evidence requirements, and applies prospectively.

## Find the complete story

For every promising moment, search at least 60 seconds before and after it. Expand into earlier/later rounds and search the entire relevant match for recurring names, jokes, requests, promises and callbacks. Identify the actual beginning, triggering gameplay event and strongest ending. Merge connected moments into one Short when appropriate. Never manufacture a connection between unrelated events.

Describe the hook, setup, buildup, payoff and ending. Include a reaction only if it improves the joke. Keep silent gameplay, approaches, enemy encounters and failed attempts when they explain the punchline. Remove unrelated chat, unnecessary spectator footage, repeated explanations and dead time. Preserve meaningful anticipation and comedic pauses. Stop immediately after the strongest punchline or useful reaction.

## Gameplay verification and honest timing

Automatic captions cannot establish gameplay. When a joke depends on it, inspect accessible footage or relevant frames and check the player, encounter, attempt, failure, death, HUD, kill feed, scoreboard and spectator identity as needed. Do not assume a spoken failure describes the preceding image. Sparse frames cannot establish action they miss; widen the visual check when needed.

If the required footage is unavailable or inconclusive, mark **GAMEPLAY VERIFICATION REQUIRED** and provide a narrow review window. Do not call it an extract-ready verified cut. Label every candidate Verified, Partially verified or Unverified, and specify exactly what was checked. Unknown speakers and messages read from viewer chat must remain uncertain. Never imply that audio was heard when it was not.

Use millisecond precision only when supported by source timing or actual boundary checks. Exact cut boundaries must be grounded in the footage. Caption times may be word-timed but can still misalign with speech; disclose their precision and review status.

## Duration

Every finished clip is at most 30 seconds. All separated setup/gameplay/payoff sections share this combined budget, including extra pauses and transitions. Prefer the shortest version that preserves the full joke. Never discard essential context just to fit; reject or replace the candidate if the complete story cannot fit clearly. Rewind chapters may contain several clips, each capped at 30 seconds.

## Creator corrections to retain

### TNEcNld_HFw

- **I am pro, around 01:46:40.** Keep “I am pro, I am the one carrying you,” the approach, enemy encounter, failed attempt, actual death and the funniest brief reaction/excuse. Avoid a jump directly from boast to death, lengthy explanation and unnecessary spectator gameplay.
- **Ace to 3K, around 00:56:21.** Keep the ace prediction, one-enemy conversation, 3K claim and actual encounter. End immediately after “Crazy Chumban.” Exclude the subsequent healing conversation.
- **Photographer 2MP/4K, around 01:21:14.** Establish Photographer, the 2MP joke and 4K correction. Include Cypher's actual bad gameplay and the immediate 4K roast. The creator identifies **01:23:03–01:23:19 as essential gameplay context**. Add a later callback only if it improves the story.
- **Approved account-controls benchmark.** Use **00:05:44.500–00:05:50.000** and **00:06:00.200–00:06:11.500**. Combined source duration is **16.8 seconds**. Its structure is confident statement → sarcastic comeback → escalation → final punchline, with no unnecessary aftermath. These boundaries were supplied and approved by the creator; that does not mean this agent independently verified the audio.

### yBuN_l1J5H8

- **Vandal skin, around 04:46:17 and 04:49:29.** Treat the connected exchanges as **one story**, not two unrelated clips. Find the first pistol-round request around **04:45:08**, the response about asking too early, the later “Paisa Nikalo” exchange, relevant gameplay/death and the ending “Skin maangne ke baad chalana bhi hota hai.” Check earlier/later rounds and fit the whole useful story within 30 seconds or reject it.
- **Chamber, around 00:23:30.** Find Chamber's actual mistake and the immediate reaction before the Chamber Samaj, FIR and public-apology escalation. End on the strongest resolution and exclude unrelated stream-chat exchanges.

## Reports and editor handoff

Every new stream/video folder retains its existing date/title/video-ID structure, source link and thumbnail. Include the Markdown clip report and a sibling `clips.json` so another Codex agent can make rough cuts without rediscovering the story. Use [SHORTS_HANDOFF.md](SHORTS_HANDOFF.md), [the Markdown template](templates/clip-report.md) and the exact JSON structure in the editorial brief. Stable IDs and source-absolute seconds are required. Preserve source metadata without embedding private local paths or full transcripts in the public repository.

For each clip, provide title, stream ID, category, priority, verification, story beats, cut list with purpose and duration, total duration, opening/closing dialogue, why it works, exclusions, gameplay-verification notes and timestamped links. Mark unavailable exact dialogue explicitly rather than guessing it. Explain time jumps and callbacks. JSON is an editing brief, not a rendered Short.

## Low-token workflow and checks before publication

The creator has ChatGPT Plus. Use local scripts for caption cleaning, filtering, cross-round searches and calculations. Reuse downloaded captions; do not repeatedly send full transcripts to the model. Inspect video only around shortlisted moments, using lightweight FFmpeg frame extraction when a local source is available. No paid APIs, automatic Astra use, full-video downloads, new installations or unnecessary reanalysis of completed streams. If local source access or tooling is unavailable, report the gap rather than inventing evidence.

Calculate durations programmatically and run `python tools/validate_clips.py path/to/clips.json --source-duration SECONDS` when the source duration is known. The validator checks numeric/timing/schema invariants; editorial and visual checks remain human/model review responsibilities.

Before pushing, confirm a new viewer can understand the joke; the original setup and gameplay cause are included; earlier setups and later callbacks were searched; one story is not split unnecessarily; every segment earns its place; the ending is strong; cuts are directly extractable at the stated precision; the finished budget is within 30 seconds; and all unverified evidence is labelled honestly. Do not push an unreviewed draft or claim these editorial checks passed merely because the validator passes. When a necessary video check cannot be completed, a clearly labelled review candidate may be published instead of a verified cut.

Keep reports concise. Preserve existing user work and GitHub structure. The daily automation remains at **4 AM IST**. This update applies prospectively; older reports and legacy JSON are not silently reanalysed or rewritten. It does not authorise publishing videos to social platforms.


## Latest creator preference: compact handoffs

Keep future reports short to conserve usage: timestamps and total duration, 2–3 short context lines for participants/setup/payoff, and one brief verification note when needed. Retain required Markdown/JSON fields with single-line story beats; do not repeat the same explanation in every field. Put shared evidence, unknown exact dialogue/speakers and context-search notes once per source. JSON editor_notes should contain 2–3 concise sentences sufficient for the next editor. Continue the full context searches and essential gameplay checks; brevity must preserve cause, attempt and outcome. Apply prospectively; do not rewrite historical reports for length.
