# specs/refresh-on-source-change.md

## What we're building
When an English product page changes, mark its Mexican Spanish
page as stale and queue a new draft for review.

## How it's built
- Listen for the catalog's page-changed events; don't poll pages.
- Send stale pages through the existing translation flow,
  so new drafts use the same glossary and review queue.

## Done when
- A stale page is flagged within 10 minutes of the English change.
- The old approved translation stays live until a reviewer approves the new one.
- The review queue shows the English diff next to the new draft.

## Never
- Publish a translation that no reviewer has approved.
- Send customer reviews or personal data to the translation model.

## Edge cases
- The English page changes again while a draft is in review: replace
  the draft and keep the review history.
- A product is withdrawn while its translation is in the queue: remove
  it from the queue and publish nothing.
