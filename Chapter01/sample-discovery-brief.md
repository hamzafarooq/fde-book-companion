# Sample discovery brief: Mexican-Spanish translation widget

Companion to Chapter 1, "Putting it into practice". The customer is hypothetical. Every number here is a placeholder until the customer's own data replaces it.

## Business outcome

Spanish-speaking shoppers in Mexico can understand product, delivery and return information and complete checkout without contacting support because of language.

## What we know

| Item | Type | Source / owner |
|---|---|---|
| Some customers contact support before buying because the site is English-only | Confirmed fact | Product owner, support team |
| Confusion is concentrated in product specs, delivery conditions and returns | Assumption | Product owner (tickets not yet analyzed) |
| Delivery information changes more often than product descriptions | Confirmed fact | Product owner |
| Localization team approves marketing and legal terminology | Confirmed fact | Localization lead |
| Reviewed translations of the highest-ticket pages will reduce language-related tickets | Engineering hypothesis | FDE, to be tested in pilot |

## Three unanswered questions

1. Which pages generate the most language-related support tickets? Owner: support lead. Method: categorize the last 90 days of tickets.
2. How long can a newly published page stay untranslated before it causes harm? Owner: product owner. Method: agree a publication window per content type.
3. What should a shopper see when translation fails: last approved Spanish, English with a notice, or a support link? Owner: product owner with localization lead.

## Pilot

- Scope: the 20 product pages and the checkout flow most linked to language-related tickets (final list from question 1).
- Glossary: fixed, approved by the localization team before launch.
- Workflow: translate at publication time, human approval before a page goes live, no real-time generation.
- Rollback: feature flag per page; English remains available at all times.
- Duration: four weeks of live traffic after launch.

## Acceptance criteria

| ID | Criterion | How it is measured |
|---|---|---|
| A1 | Critical glossary terms match the approved glossary on every pilot page | Automated glossary check on each published translation |
| A2 | SKUs, product codes and brand names are unchanged | Automated identifier check; zero tolerance |
| A3 | A provider timeout shows the agreed fallback and checkout still completes | Fault-injection test in staging |
| A4 | Language-related tickets for pilot pages fall against the pre-launch baseline | Weekly ticket report; target set once question 1 gives a baseline |

## Stakeholders

| Person | What we need from them | By when |
|---|---|---|
| Product owner | Decide fallback behavior and publication window | Before build starts |
| Localization lead | Approve glossary; review pilot translations | Glossary before build; reviews weekly |
| Support lead | Ticket categorization and weekly report | Baseline before launch |
| Frontend engineer | Language selector, loading state, fallback display | Pilot build |
| Security reviewer | Confirm no restricted data is sent to the translation provider | Before launch |

## Explicitly not decided yet

- Which model or translation provider to use
- Whether to cache translations or regenerate on change
- Expanding beyond the pilot pages
