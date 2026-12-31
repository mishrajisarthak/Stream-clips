# Handoff to the Shorts editing agent

Read [CLIP_PREFERENCES.md](CLIP_PREFERENCES.md) and the creator's [editorial feedback](EDITORIAL_WORKFLOW.md) before using a new clip. Preserve the original scene's cause and consequence. A report is an editing brief, not proof that the footage was verified or a video was rendered.

## New report contract

Use [templates/clip-report.md](templates/clip-report.md) for Markdown. Each entry includes hook, setup, buildup, payoff, ending, source-absolute cut segments and purposes, calculated durations, exact opening/closing dialogue when known, exclusions and verification notes. The accompanying `clips.json` uses root `stream_id` and `clips` fields. Every clip supplies `id`, `title`, `priority`, `verification`, `segments`, `total_duration`, `opening_dialogue`, `closing_dialogue` and `editor_notes`. Segments contain numeric source-absolute `start`, `end` and `purpose`.

JSON priority values are `high`, `medium`, `low`. Verification values are `verified`, `partially_verified`, `unverified`, corresponding to the human-readable labels Verified, Partially verified, Unverified. This is an explicit naming convention for the new format. Older reports may use the legacy `source_segments` handoff format; do not treat them as already migrated.

The [creator-approved account-controls timing reference](references/TNEcNld_HFw_account-controls.clips.json) demonstrates the new numeric segment format. Its combined duration is 16.8 seconds. The creator approved those cut points; its opening/closing dialogue is deliberately left empty because independent exact speech verification is unavailable.

## Approved storytelling reference

The creator's Inspiration videos are by notbruce16. Use their approved structure: one clear situation → setup/expectation → actual gameplay or conversational exchange → payoff → useful immediate reaction. Preserve both sides of teammate banter and any essential callback. Fit the complete story within 30 seconds combined; end at the punchline when a reaction adds nothing.

Read each clip's Markdown context and JSON `editor_notes` for participants, expectation versus outcome, why the joke works, essential setup/callbacks, exclusions and verification gaps. Keep titles specific to the real moment. Use reaction emphasis or reframing only when useful, preserve the creator's own identity and do not assume the reference avatar or effects are required. Verify the source before final subtitles and cuts; reference styling cannot substitute for gameplay or audio evidence.

## Before extraction

Check the report's verification notes. When **GAMEPLAY VERIFICATION REQUIRED** appears, treat its intervals as narrow review windows until the required action is inspected. Never present an approximate subtitle boundary as a verified frame boundary. Resolve uncertain words and speakers from actual audio/footage. Do not identify a chat message as a teammate's spoken line without evidence.

Preserve the approach, encounter, attempt, outcome and useful reaction when they explain the joke. Do not delete silent gameplay because the transcript is blank. Verify the HUD, kill feed, scoreboard and spectator identity where necessary. Do not assign a teammate's play to the creator.

Check at least 60 seconds before/after each lead and earlier/later relevant rounds when connected context is missing. Follow recurring names, requests and promises through the match. Combine genuine setup/callback sections into one story, while making time jumps clear. Never join unrelated dialogue to fabricate an outcome.

## Cutting and delivery

Every finished Short must be at most 30 seconds, including combined sections, transitions and added pauses. Prefer the shortest complete joke. Reject or replace a candidate that cannot fit without losing its cause or payoff. Stop at the strongest natural ending; do not start an unrelated healing/chat/spectator exchange afterward.

Verify words against audio before producing final subtitles, and retime them to the actual assembled cut. Preserve essential gameplay and reactions when reframing. Use the account-controls reference for clean conversational escalation. Do not assume every candidate needs music, effects, an introduction or a lengthy reaction.

Run the numeric validator on the new format:

```powershell
python tools/validate_clips.py path/to/clips.json --source-duration 16268
```

The number after `--source-duration` is an example; use the actual source runtime. Validate the rendered video separately, including real duration, complete words, joins, action visibility and audible dialogue. Passing JSON validation does not verify the joke or footage.

Deliver an actual playable video only after rendering and checking it. Clearly distinguish an unverified candidate, rough cut and finished Short. Do not publish videos to social platforms without the creator's explicit authorisation. Keep full source videos, transcripts, private paths and credentials out of this public report repository.


## Compact handoff update

Follow the latest compact-report preference in CLIP_PREFERENCES.md: retain essential story, cut purposes and uncertainty in a few lines; keep shared evidence notes once per source and JSON editor_notes to 2–3 concise sentences. Existing historical reports retain their original length and verification status.
