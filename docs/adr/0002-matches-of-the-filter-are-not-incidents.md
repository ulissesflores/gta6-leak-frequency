# 0002. The filter's output is labelled a match, never an incident

- Status: accepted
- Date: 2026-12-22

## Context

The screening classifies each filing by the verbal mood of the sentences that match a declared
phrase: it occurred, it is doubtful, or it is hypothetical risk-factor language. A filing in the first
two classes enters a queue for human adjudication. Nobody has adjudicated it. In the largest cells,
a lexical proxy finds litigation language in about two thirds of the matched sentences, so many of
them describe a lawsuit over misappropriated information, not a release of source code.

## Decision

The package calls these filings *matches of the declared filter* or *queue entries* and never
incidents; the word *incident* appears only for the databases that record incidents by their own
definition, such as the VERIS Community Database. The queue's counts are asserted as counts of matches, and
the litigation proxy is asserted as a lower bound (the screening keeps the sentence, not its paragraph).

## Alternatives considered

- Report "incidents found" with a caveat. Rejected: the caveat is lost when a number is quoted.
- Drop the queue counts. Rejected: they are the evidence that occurrence language exists, but about
  another object than the one the hypothesis needs.

## Consequences

A reader cannot take 1122 as the number of leaks. The cost is a less quotable headline, accepted on
purpose.
