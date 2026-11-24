# Forward Deployed Engineering: the book's companion

Templates, worked samples, exercises and a built-in tutor for each chapter of *[[BOOK TITLE]]* (Packt). It's free, and nothing here is locked. You don't need to buy anything else to work through the book.

## Three ways to use it

1. **Read it on GitHub.** Each chapter has a folder under [`chapters/`](chapters/). Start with that folder's `README.md`.
2. **Learn with Claude Code.** Clone the repo, open it in Claude Code and type `/companion`. It asks how you like to learn, then teaches a chapter one idea at a time, quizzes you, or walks you through the exercises. It keeps track of where you are in `progress/learner-progress.md`.
3. **Use another coding agent.** Codex, Cursor and others read [`AGENTS.md`](AGENTS.md), which gives them the same tutor instructions.

```bash
git clone [[REPO URL]]
cd fde-book-companion
claude          # then type /companion
```

## Chapters

| Chapter | Folder | What's in it |
|---|---|---|
| 1. Think Like a Forward Deployed Engineer | [`chapters/ch01`](chapters/ch01/) | Discovery brief, problem-ownership record and requirements templates; a completed sample brief; interview practice prompts |
| 2. Design AI Systems for Production | coming soon | |
| 3. Build the Agent Harness | coming soon | |
| 4. Engineer the Inference Layer | coming soon | |

New chapters land here as the book progresses. Watch the repo to get notified.

## Found a mistake?

Open an issue. Errata, updated model names and anything that has changed since printing are tracked in [`UPDATES.md`](UPDATES.md).

## Who made this

I'm Hamza Farooq. I run [Traversaal.ai](https://traversaal.ai), a forward deployed engineering company: we embed with customers and build production AI systems with them. This repo is how I'd want to learn from the book myself. If your team ever needs that kind of help, Traversaal is where to find us. I also write about the gap between AI demos and production at [The Production Gap](https://boringbot.substack.com), which is free.
