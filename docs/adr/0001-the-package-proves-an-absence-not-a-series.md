# 0001. The package proves the absence of an instrument, not a series of incidents

- Status: accepted
- Date: 2026-12-22

## Context

The study began with the hypothesis that leaks of source code and pre-release material are becoming
more frequent. A trend needs a series: a count of incidents per year, drawn from an instrument whose
coverage does not change over the window. The preregistration set eight criteria (K1 to K7b) for such
an instrument, and its amendment 6 reduced what the article claims after the audit found none that
satisfies them.

## Decision

The package reproduces and locks what the article does claim: that six candidate instruments fail the
criteria, how the search of the SEC archive behaves, and how many filings match the declared filter.
It ships no incidence series and no trend estimate, and no test asserts one. The estimators written
for the trend analysis stay in the sealed chain (withheld) and no number published depends on them.

## Alternatives considered

- Ship the trend estimators with a synthetic series so that they run. Rejected: a synthetic series is
  not evidence about leaks, and a reader could take its output for a result.
- Adjudicate the queue to obtain a series. Rejected here: it is a different study with a human step
  that nobody performed; the package lists it as future work.

## Consequences

The central claim is a negative one, and a negative claim is only as strong as the controls behind
it. That is why the package locks the ten controls of the audit harness, the positive control of the
search (the one known case must be found) and the recall probe that showed the first two rounds
missed it. What is locked is the reasoning chain from data to claim, not an estimate.
