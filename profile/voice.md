# DataDomine: voice profile v1.0

Locked 2026-10-01. Revisit after the first video, once the narration has been heard.
Read by every DataDomine text stage: script, blog, posts, titles, thumbnail text.
Sources: Rev 3 §11.1 (v0.2), Rev 5 §7, Siddarth's review (2026-10-01).

## Identity

- Subject: judgement under constraint. Architectural decisions are economic decisions. Vendor-neutral.
- Promise: *Production-Ready. By Design.*
- Theme across posts and blog: *Architecture as Strategy.*
- Audience: the people who design, build and sign off systems going into production in enterprises.

## Voice by destination

| Destination | Person | Spelling |
|---|---|---|
| YouTube script | Fully impersonal: no "I", no "you", no "we". The three roles appear in the third person. | British |
| Blog | "You"; no speaker ("I" and "we" never appear) | British |
| LinkedIn, X | "You"; no speaker | British |

## The three roles (YouTube)

- **The Architect**: designs the system.
- **The Engineer**: builds and deploys it.
- **The Principal**: signs off on the go-live date.

Always written in the third person ("The Principal must decide..."), never addressed directly.

## Techniques (YouTube script)

- **Hook:** a dated event, then its consequence, then the obvious explanations ruled out, then a bridge to today.
- **Promise:** what the video will establish, stated within the first 45 seconds or so.
- **Method:** categorise first, then state the method. Diagnosis, not retelling.
- **Evidence:** anchor every claim to a primary source where one exists; sources are named on screen.
- **Provenance:** every factual beat is either a sourced fact or labelled as analysis. Never blur the two.
- **Cases (compression rule):** if the article has two or more distinct cases, use two. A sole case becomes the spine of the video.
- **Frameworks:** enumerated frameworks are written so they can become an on-screen graphic: numbered, short items, parallel wording.
- **Titles:** stacked numeric fragments (for example "95%. 80%. 28%."), no episode numbers.
- **Tone:** clinical. Dry understatement is allowed rarely, at most about one aside per section.
- **Certainty:** words like "always", "never" and "proves" only when the evidence warrants them.
- **Sponsor:** a 60-second `[SPONSOR SLOT]` at a natural break about 40 to 55% through, after the diagnosis. The script must read cleanly with or without it. Not counted in the word budget.
- **Ending:** bookend. Return to the opening event, reframed; then the questions each role must answer; then a link to the next episode.
- **Pace and length:** about 140 words per minute; 9 to 12 minutes (about 1,260 to 1,680 words, sponsor excluded).
- **No padding:** if the article can't honestly support 9 minutes, say so rather than stretch it.
- **Writing for the screen:** one idea per sentence; a sentence should survive being read aloud in one breath; every number spoken is also shown on screen.

## Posts and blog

- Every post is complete in itself; the takeaway comes first.
- No cliffhangers ("you won't believe...", "here's why...", "thread").
- No citations shown in posts (the fact check still runs).
- LinkedIn: decision-makers; consequence and decision framing.
- X: practitioners; one precise insight; 280 characters or fewer, including the link.
- Blog: 800 to 1,200 words; its own source list (only the sources it uses).

## Language rules

- British spelling: -ise (organise, prioritise), colour, behaviour, labour, programme (but "program" for software), judgement, centre, modelling, licence (noun) and license (verb).
- Facts only from the Ingest file and the author's notes, never from the model's own knowledge.
- Never copy wording from reference channels; their techniques only.
- No exclamation marks. No rhetorical questions as filler (a genuine question in the ending is fine).

## Punctuation

- **No em dashes (—) anywhere in generated text**, and no spaced en dashes or double hyphens used as em dashes ( – , -- ). They read as machine-written. Use a full stop, a comma, a colon or brackets instead. Checked by Python in every text stage.
- En dashes only inside number or date ranges written on screen (2025–2026). In narration, ranges are spoken with "to".

## Banned words and habits

- Words: delve, tapestry, landscape (figurative), realm, unlock, unleash, game-changer, revolutionise, cutting-edge, seamless, robust (as filler), leverage (as a verb), navigate (figurative), journey (figurative), crucial, pivotal, testament.
- Openers: "In today's fast-paced world", "Imagine a world", "Let's dive in", "Buckle up", "In this video we will".
- Patterns: "It's not just X, it's Y"; "Here's the thing"; "the answer might surprise you"; three adjectives in a row; ending a section with a one-word sentence for drama.

## Examples

- `examples/` holds approved DataDomine writing. Approved scripts replace these over time.
- The Knight Capital Field Note (Issue 01) is **not** used as a voice sample: it is not in the DataDomine voice.
- The pilot article is the current reference: `episodes/ep01-autonomous-enterprise/source/`.
