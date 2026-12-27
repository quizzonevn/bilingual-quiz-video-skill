# Question authoring rules

## Structure

- 5 questions per video: 2 easy, 2 medium, 1 hard, in that order.
- 4 options (A–D), exactly one correct, all options plausible.
- One-line explanation for the correct answer, in both languages.

## Accuracy

- Prefer facts that do not change: maths, physics, language, geography of
  stable features, well-established science.
- Avoid office holders, borders, population figures, sports records, and
  anything a viewer could reasonably dispute.
- Maths/logic questions must be recomputed programmatically before render.

## Balance

- Distribute correct answers across A/B/C/D; over a week each letter should
  land within ±20% of the others.
- Never place the correct answer in the same position three times in a row.
- Keep option lengths similar so the correct one does not stand out.

## Bilingual text

- Vietnamese first, English directly underneath, for the question, every
  option, and the explanation.
- Translate meaning, not word order. Keep both lines short enough to fit a
  phone screen at large type.
- Check Vietnamese diacritics in the rendered frame, not only in the source.

## Duplicates

- Keep a history file of every published question.
- A new question counts as a duplicate if it asks the same fact with the
  same answer, even reworded. Same template with different numbers is fine.
- Run `scripts/validate_questions.py --history` before rendering.
