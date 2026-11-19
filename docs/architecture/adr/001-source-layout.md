# ADR 001: Vendor the pinned TradingAgents tree

## Status

Accepted for this branch on 2026-11-18.

## Context

The course submission tree asks for the full application source and for offline and live tests. The course repository originally held TradingAgents as a git submodule at `9fa1196fffbcfd9de5146d2dd2869df84ab99838`. A clone of the course repository then contains only a pointer. Feature commits inside the submodule are not commits on `TauricResearch/TradingAgents`, so a parent gitlink to those commits would not be fetchable from upstream.

The development plan required an ADR before copying, deleting, or rewriting that submodule.

## Decision

Vendor the pinned tree into `TradingAgents/` as ordinary files in this course repository. The recorded upstream commit remains `9fa1196fffbcfd9de5146d2dd2869df84ab99838`. The first vendor commit is the unmodified pin. Later commits on this branch are the course changes.

Do not push those changes to `TauricResearch/TradingAgents`. Do not move the course files to a new `src/` root in this change. The package already lives under `TradingAgents/tradingagents/` and `TradingAgents/tests/`, which is the layout the pin ships and the layout its tests import. Course-level offline checks that call the same library live under `test/offline/`.

## Consequences

A clone of this course repository contains the source without a submodule checkout. Reviewers can diff the feature commit against the vendor commit. The upstream pin is still the origin of the unmodified tree. Future upstream merges have to be applied as patches onto this vendored tree, and each one needs its own note of the new pin.

## Update

The project introduction, page 5 ("Project Directory Organization"), and requirement-sheet section 5 put the full source under `src/`. ADR 002 moves this vendored tree from `TradingAgents/` to `src/TradingAgents/`. The pin and the package layout inside the tree stay as this ADR recorded them. The sentence above that said not to move the tree was the decision for the vendor commit. ADR 002 reopens only the path.
