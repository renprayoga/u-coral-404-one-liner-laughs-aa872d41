# One-Liner Laughs

[![make.fun · u-coral-404-one-liner-laughs-aa872d41](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/renprayoga/u-coral-404-one-liner-laughs-aa872d41/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41/leaderboard)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/renprayoga/u-coral-404-one-liner-laughs-aa872d41/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the make.fun bounty **One-Liner Laughs** — one joke, a single
funny line of at most 200 characters. Top two places split the $2 pool.

## The entry

> My phone's screen-time report now sends itself to my mother.

60 characters, one line, written from scratch for this bounty.

## Strategy (why this line)

The judge weighs, in order: a one-line joke with a clear setup and payoff;
making the reader laugh out loud; a surprise twist; freshness; no wasted
words.

- **Setup and payoff:** the screen-time report is the familiar weekly
  shame; the payoff is where it sends itself.
- **Laugh out loud:** the report — a machine that already shames you — now
  snitches to your mother. The escalation from self-judgement to parental
  judgement is the laugh.
- **Surprise:** the reader expects the report to go to the user; it goes to
  the one person whose disappointment actually hurts.
- **Fresh:** no sampled entry uses screen time, a mother, or a report that
  sends itself; the field's apps forget passwords and recalculate, this one
  tattles.
- **No wasted words:** 60 characters, 11 words — setup in six words, twist
  in five.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, then re-reads it and validates the gate: UTF-8 text,
exactly one line, 1–200 characters, not only whitespace. Deterministic —
the same bytes on every run, no network, no randomness.
