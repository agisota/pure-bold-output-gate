# ADR-001: Ship related critique skills as an install manifest

## Status
Accepted

## Date
2026-05-19

## Context
`pure-bold-output-gate` orchestrates third-party critique, evidence, UX, and writing skills. The wrapper needs to be installable as a complete stack, but publishing third-party skill bodies directly would make licensing and update provenance unclear.

## Decision
Vendor only the wrapper skill and its own working files. Represent related skills as a manifest and install them through `clawhub` by slug.

## Alternatives considered

### Vendor all related skill folders
- Pros: fully offline after clone.
- Cons: unclear third-party licenses, stale copies, harder updates.
- Rejected: source ownership and update provenance are more important.

### Publish only the wrapper with no related install path
- Pros: smallest repo.
- Cons: does not satisfy the full critique stack installation goal.
- Rejected: users need one command to install the wrapper plus related pack.

## Consequences
- The repo is clean and public-safe.
- Related skills stay registry-managed.
- `clawhub` is required for automatic related-skill installation.
- The wrapper still works without related skills, but with degraded review coverage.
