# Umbrella insurance gap check

**An independent proof of concept for Coverage Cat, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Coverage Cat. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Coverage Cat is an online insurance broker that helps people get the right auto, home and umbrella coverage, with licensed agents and software that explains coverage in plain language, in states including CA, FL, NY, TX and WA.

## The problem I think you face

Umbrella policies are one of the most useful and least understood products in personal lines. Customers don't know how much umbrella they need, and many apply only to find their auto or home liability limits are below what the umbrella carrier requires, so the sale stalls while underlying policies are changed. Agents spend time explaining the same gaps by hand.

## What this proof of concept does

- Estimates a household's liability exposure from net worth, income and risk factors such as a teen driver, a pool, a dog or a boat.
- Suggests an umbrella limit in $1M steps, with a sensible cap.
- Checks the underlying auto, home and other vehicle limits against typical umbrella minimums and lists exactly which ones need raising.
- Returns a ready-to-bind flag, so an agent or the app knows whether to quote now or fix the underlying policies first.

## How it works

```mermaid
flowchart TD
    A[Household: net worth, income, risks] --> B[Estimate liability exposure]
    B --> C[Suggest umbrella limit in $1M steps]
    D[Current auto, home, boat policies] --> E{Meet umbrella underlying minimums?}
    E -->|no| F[List each limit to raise, have vs need]
    F --> G[Quote underlying changes first]
    E -->|yes| H[Ready to bind umbrella]
    C --> H
```

## Architecture

```mermaid
flowchart LR
    INTAKE[Customer intake] --> RL[umbrella.recommend_limit]
    POL[(Current policies)] --> UG[umbrella.underlying_gaps]
    RL & UG --> REP[umbrella.report]
    REP --> AG[Agent / app explanation]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (5 passed)
```

## Demo output

```text
Estimated exposure: $3,650,000
Suggested umbrella: $4,000,000

Underlying policies to raise before an umbrella can be bound:
  auto_bi_per_person     have $  100,000  need $  250,000
  auto_bi_per_accident   have $  300,000  need $  500,000
  boat liability         have $  100,000  need $  300,000

Ready to bind: False
```

## What's in the repo

| File | What it does |
|---|---|
| `umbrella.py` | Exposure estimate, limit suggestion and underlying-limit gap check |
| `data/household.json` | A made-up Texas household with a teen driver, pool, dog and boat |
| `demo.py` | Prints the suggested limit and the policies to raise |
| `tests/` | Tests for limits, the cap and the gap check |

## What I inferred, and the limits

I inferred this from Coverage Cat's umbrella and personal-lines products. The underlying minimums and exposure formula are illustrative, not any carrier's real rules and not advice; a real version would load each carrier's appetite and state rules.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
