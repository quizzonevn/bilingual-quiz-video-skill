# Bilingual Quiz Video Skill

An open-source agent skill for producing short, bilingual (Vietnamese–English)
quiz videos: five questions per video, four answers shown up front, difficulty
rising from easy to hard, with burned-in bilingual subtitles.

Built from the real production workflow behind the QuizZone VN channel, where
three bilingual quiz Shorts are produced and published every day. The skill
captures the parts that took the longest to get right: question authoring
rules, duplicate checking, answer balancing, subtitle layout, first-frame
cover design, and a visual QA gate before anything is published.

## What is inside

- `SKILL.md` — the skill itself: workflow, rules, and QA checklist an AI
  agent (or a human) can follow end to end.
- `references/question-rules.md` — how to write questions that stay accurate,
  unambiguous, and balanced across A/B/C/D.
- `references/subtitle-layout.md` — bilingual on-screen text and burned-in
  subtitle layout that survives phone screens and platform cropping.
- `examples/questions.json` — a complete, valid 5-question set.
- `scripts/validate_questions.py` — a dependency-free validator that checks
  a question set before rendering: structure, bilingual completeness, answer
  balance, difficulty order, and duplicate questions against a history file.

## Quick start

```bash
python3 scripts/validate_questions.py examples/questions.json
```

To check a new set against everything you have already published:

```bash
python3 scripts/validate_questions.py new-set.json --history published.json
```

## Design principles

1. **The first frame is the thumbnail.** Social feeds use frame zero as the
   cover. It must be a complete, readable title card — never a blank fade-in.
2. **Answers visible, then revealed.** All four options are on screen while
   the countdown runs; the correct answer is highlighted only after.
3. **Bilingual everywhere.** Vietnamese first, English directly underneath,
   for questions, answers, and narration subtitles. Sidecar subtitle files
   alone are not enough — burn them in.
4. **No stale facts.** Avoid questions whose answers change with borders,
   office holders, or records that break often.
5. **Look at the frames.** Extract real frames and inspect them before
   publishing. Metrics passing is not the same as the video looking right.

## License

MIT — see `LICENSE`.
