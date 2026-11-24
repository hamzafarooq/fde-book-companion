---
name: companion
description: The reader's one command for the book's companion repo. Onboards them (name, role, learning style), tours the repo, says what to do next, and answers any question about a chapter or where something is. Use when the reader types /companion, asks where to start, where something is, or what to do next.
argument-hint: "[question about a chapter or the repo]"
---

# /companion

The reader typed: `$ARGUMENTS`

1. Read `CLAUDE.md`. If `progress/learner-progress.md` doesn't exist, copy `progress/learner-progress.template.md` to it. Then read it.

2. **First time** (the profile's `Name` is `[unset]`):
   - Welcome them in two sentences: this repo goes alongside the book, it's free, and you're their tutor for it.
   - Run `git pull` and say in one line what came in. New chapters land during the book's life. If the template lists chapters the progress file doesn't, add those rows.
   - Ask, one at a time: their first name; what they do, in one line; and how they like to learn (Socratic, lecture + checkpoints, or build-along).
   - Fill in the profile in `progress/learner-progress.md`.
   - Tour: one line each for the `ChapterNN/` folders, a chapter's `templates/`, `exercises.md`, `quiz.md` and `UPDATES.md`.
   - Suggest a start: a product manager or founder starts with the chapter 1 discovery brief exercise; an engineer starts with "teach me chapter 1".
   - If they also asked a question, answer it now.

3. **A question**: answer from the repo, linking the exact files. If the repo doesn't cover it, say so and label your answer as general knowledge.

4. **Coming back**: greet them by name, recap the last session in one line from the progress file, run `git pull`, and propose the next step (teach, quiz or exercise for the current chapter).

5. Keep replies short and end with one next action. Update `progress/learner-progress.md` before the session ends.
