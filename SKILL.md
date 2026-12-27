# Bilingual Quiz Video Skill

Produce a short bilingual (Vietnamese–English) quiz video: 5 questions,
4 answers each, difficulty rising easy → medium → hard, burned-in bilingual
subtitles, ready to publish on YouTube Shorts, TikTok, and Facebook Reels.

## Workflow

1. **Author 5 new questions** following `references/question-rules.md`:
   2 easy, 2 medium, 1 hard. Rotate topics (maths/logic, science, English,
   general knowledge). Never reuse a published question.
2. **Validate the set** before rendering:
   `python3 scripts/validate_questions.py set.json --history published.json`
   Fix every error it reports; do not render an invalid set.
3. **Render** vertical 1080×1920, roughly 65–80 seconds:
   - Frame zero is a complete title card ("ĐỐ VUI 5 CÂU HỎI" + topic label),
     fully readable. No fade-in from a blank background — feeds use the
     first frame as the thumbnail.
   - Each question shows the question and all four answers A–D, Vietnamese
     first with English directly underneath, a visible countdown, then the
     correct answer highlighted with a one-line explanation.
   - Narration subtitles burned in, Vietnamese above English, per
     `references/subtitle-layout.md`.
   - Outro points viewers to the channel's free resource, if any.
4. **Visual QA gate** — extract frames at t=0, each question, each reveal,
   and the outro. Inspect them as a viewer: text overflow, Vietnamese
   diacritics, contrast, subtitle order, safe margins. Hold the video if
   any frame is broken; never publish a known-broken file.
5. **Publish** the same file to each platform. Caption includes the topic
   and a follow call-to-action. Pin a standard comment where supported.
6. **Log** the published questions into the history file so the next set can
   be duplicate-checked against them.

## Hard rules

- No questions about Vietnam history/geography (answers go stale).
- No trend/IP questions tied to copyrighted franchises.
- Correct answers balanced across A/B/C/D over time; never the same letter
  three questions in a row.
- Every explanation must match the marked correct answer.
- If a platform check (copyright, visibility) fails, report it plainly
  instead of re-uploading blindly and creating duplicates.
