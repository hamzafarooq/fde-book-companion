# Translation service

Translates the retailer's English product pages into Mexican Spanish.
Nothing is published until a localization reviewer approves it.

## Start here
- Read specs/00-overview.md before any change.
- The spec for the part you change wins over this file.

## Commands
- make dev     run the service against the staging catalog
- make evals   replay the evaluation set in evals/

## Rules
- Not done until make evals passes. Paste the summary.
- Never edit files in evals/.
- Use the approved glossary in glossary/es-MX.csv; never invent a term.
