# Creator editorial feedback

The following brief was supplied by the creator and is preserved verbatim. It applies to future analyses. The existing 4 AM IST schedule and archive structure remain unchanged.

Update your existing stream clipping workflow based on my editorial feedback. Apply these instructions to all future stream analyses and update CLIP_PREFERENCES.md accordingly.

OBJECTIVE

Find Instagram Reel-worthy moments from my Valorant streams. Provide precise, edit-ready timestamps so the editing agent can directly extract rough cuts without rediscovering the story.

My content style is Hindi/Hinglish gaming comedy, teammate banter, trolling, overconfidence, unexpected failures and funny conversations.

1. THINK LIKE A SHORT-FORM VIDEO EDITOR

Every recommended clip should have:

- Hook — Why would someone stop scrolling?
- Setup — What establishes the joke?
- Build-up — What creates anticipation?
- Payoff — What actually makes it funny?
- Reaction — Include only if it improves the joke.
- Ending — Stop at the strongest natural ending.

Do not remove gameplay that explains the punchline.
Do not extend clips unnecessarily after the joke lands.

2. LEARN FROM THESE PREVIOUS MISTAKES

STREAM ID: TNEcNld_HFw

A. I AM PRO — 01:46:40

Mistake:
The rough cut jumped from my confident statement directly to my death, followed by excessive explanation.

Correct approach:
- Keep "I am pro, I am the one carrying you."
- Preserve the approach, enemy encounter and actual failed attempt.
- Show how I died.
- Keep the funniest immediate reaction or short excuse.
- Remove unnecessary spectator gameplay and lengthy explanations.

B. ACE TO 3K — 00:56:21

Mistake:
The suggested range continued into unrelated healing requests.

Correct approach:
- Keep the ace prediction.
- Keep the one-enemy conversation.
- Keep the 3K claim and actual encounter.
- End immediately after "Crazy Chumban".
- Do not include the subsequent healing conversation.

C. PHOTOGRAPHER 2MP VS 4K — 01:21:14

Mistake:
The timestamps identified the setup and later roast but missed the actual gameplay that caused the roast.

Correct approach:
- Establish the Photographer character.
- Include the 2-megapixel camera joke.
- Include the 4K correction.
- Find and include Cypher's actual bad gameplay.
- Include the immediate 4K roast.
- Include the later callback only if it adds value.

The gameplay around 01:23:03–01:23:19 is essential context for this joke.

D. ACCOUNT CONTROLS — 00:05:42

This is an APPROVED reference.

The following cut worked perfectly:

00:05:44.500–00:05:50.000
00:06:00.200–00:06:11.500

Study this structure:
- Confident statement.
- Sarcastic comeback.
- Escalation.
- Final punchline.
- No unnecessary aftermath.

Use this as a benchmark for conversational comedy.

STREAM ID: yBuN_l1J5H8

E. VANDAL SKIN — 04:46:17 AND 04:49:29

Mistake:
Two connected moments were treated as separate clips, and the original first-round conversation was missed.

Correct approach:
- Find the FIRST occurrence of the Vandal skin request during the pistol round, around 04:45:08.
- Include my response about asking too early.
- Include the later "Paisa Nikalo" exchange.
- Include the relevant gameplay and death.
- End with "Skin maangne ke baad chalana bhi hota hai."

These moments form ONE complete comedy short across multiple rounds.

Always search earlier and later rounds for connected conversations and callbacks.

F. CHAMBER CONVERSATION — 00:23:30

Mistake:
The original selection missed the earlier gameplay and conversational context.

Correct approach:
- Find Chamber's actual gameplay mistake.
- Include my immediate reaction.
- Include the Chamber Samaj conversation.
- Include the FIR and public apology escalation.
- End at the strongest resolution.
- Keep unrelated stream-chat conversations separate.

3. CONTEXT DISCOVERY RULES

For every promising candidate:

- Search at least 60 seconds before and after the moment.
- Expand to earlier or later rounds when necessary.
- Search the entire relevant match for recurring names, jokes, promises, requests and callbacks.
- Identify where the story actually begins.
- Identify the gameplay event that triggered the reaction.
- Identify where the joke naturally ends.
- Merge connected moments when they create a stronger story.
- Never manufacture connections between unrelated events.

4. GAMEPLAY VERIFICATION

Automatic subtitles alone cannot establish gameplay.

Whenever a joke depends on gameplay:

- Inspect relevant video frames when accessible.
- Verify the player, encounter, attempt, failure, death or reaction.
- Check the HUD, kill feed, scoreboard and spectator identity where relevant.
- Preserve silent gameplay when it builds anticipation.
- Never assume that a spoken failure describes the immediately preceding visual.

If footage is unavailable, explicitly mark:
GAMEPLAY VERIFICATION REQUIRED

Provide a narrow review window instead of pretending the timestamps are verified.

5. RETENTION RULES

- Maximum finished duration: 30 seconds.
- Prefer the shortest duration that preserves the complete joke.
- Start with an interesting statement, interaction or action.
- Avoid unnecessary introductions.
- Remove unrelated conversation, repeated explanations and dead time.
- Preserve comedic pauses and meaningful anticipation.
- End immediately after the strongest punchline or reaction.
- Avoid starting another conversation after the payoff.
- Never sacrifice essential context simply to make a clip shorter.
- Reject weak moments instead of filling a quota.

6. REQUIRED OUTPUT FORMAT

For every clip, provide:

## Clip Title

Stream ID:
Category:
Priority: High / Medium / Low
Verification: Verified / Partially verified / Unverified

### Story

Hook:
Setup:
Build-up:
Payoff:
Ending:

### EXACT CUT LIST

| Segment | Start | End | Duration | Purpose |
|---------|-------|-----|----------|---------|
| 1 | HH:MM:SS.mmm | HH:MM:SS.mmm | Xs | Hook |
| 2 | HH:MM:SS.mmm | HH:MM:SS.mmm | Xs | Build-up |
| 3 | HH:MM:SS.mmm | HH:MM:SS.mmm | Xs | Gameplay |
| 4 | HH:MM:SS.mmm | HH:MM:SS.mmm | Xs | Payoff |

Total finished duration:
Exact opening dialogue:
Exact closing dialogue:
Why this clip works:
What must NOT be included:
Gameplay verification notes:
Timestamped YouTube links:

Use only as many segments as necessary.
Do not invent millisecond precision when unavailable.

7. MACHINE-READABLE OUTPUT

Alongside the existing Markdown report, generate a clips.json file for each stream using this structure:

{
  "stream_id": "VIDEO_ID",
  "clips": [
    {
      "id": "01",
      "title": "Clip title",
      "priority": "high",
      "verification": "verified",
      "segments": [
        {
          "start": 100.25,
          "end": 105.50,
          "purpose": "setup"
        },
        {
          "start": 120.20,
          "end": 128.40,
          "purpose": "gameplay_and_payoff"
        }
      ],
      "total_duration": 13.45,
      "opening_dialogue": "",
      "closing_dialogue": "",
      "editor_notes": ""
    }
  ]
}

All timestamps must be source-absolute seconds.
Calculate duration programmatically.
Validate every segment and the combined duration.

8. TOKEN-EFFICIENT WORKFLOW

I only have a ChatGPT Plus subscription.

- Use local scripts for subtitle processing and filtering.
- Reuse previously downloaded captions.
- Avoid sending complete transcripts to the AI repeatedly.
- Use keyword searches to locate relevant context.
- Inspect video only around shortlisted moments.
- Use FFmpeg for lightweight frame extraction where available.
- Do not use paid APIs.
- Do not reanalyse previously completed streams unnecessarily.
- Avoid verbose reports and repetitive explanations.
- Prioritise 2–5 strong candidates per stream when available.

9. FINAL QUALITY CHECK BEFORE PUSHING

Ask yourself:

- Would a viewer unfamiliar with my stream understand this joke?
- Is the original setup included?
- Is the actual gameplay behind the reaction included?
- Have I checked for an earlier setup or later callback?
- Am I accidentally splitting one story into multiple clips?
- Does every selected segment contribute something?
- Does the clip end at its strongest moment?
- Can the editing agent directly extract these timestamps?
- Is the finished duration within 30 seconds?
- Have I honestly identified anything unverified?

Only push the report after completing these checks.

Preserve the existing GitHub repository structure and daily automation schedule. Apply this editorial feedback permanently to future analyses.