# 0002. The filter's output is labelled a match, never an incident

- Status: accepted
- Date: 2026-12-22

## Context

The screening classifies each filing document by the verbal mood of the sentences that match a declared
phrase: it occurred, it is doubtful, or it is hypothetical risk-factor language. A document in the first
two classes enters a queue for human adjudication. Nobody has adjudicated it. In the highest-yield cell, 183 of 272 matched sentences carry a lexical litigation marker (a proxy,
not an adjudication).

## Decision

The package calls these filings *matches of the declared filter* or *queue entries* and never
incidents; the word *incident* appears only for the databases that record incidents by their own
definition, such as the VERIS Community Database. The queue's counts are asserted as counts of matches, and
the litigation proxy is asserted as an estimate that may undercount (the screening keeps the sentence, not its paragraph) or overcount (a marker in a sentence that is not litigation); its false-positive rate was not measured.

## Alternatives considered

- Report "incidents found" with a caveat. Rejected: the caveat is lost when a number is quoted.
- Drop the queue counts. Rejected: they are the evidence that occurrence language exists, but about
  another object than the one the hypothesis needs.

## Consequences

A reader cannot take 1122 as the number of leaks. The cost is a less quotable headline, accepted on
purpose.
