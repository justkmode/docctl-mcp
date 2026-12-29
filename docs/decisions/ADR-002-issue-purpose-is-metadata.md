# ADR-002: The issue purpose is metadata, not part of the file name

**Status:** accepted · **Date:** 2026-12-29

## Context
A document in SHARED can be issued for review, approval or construction (IFR, IFA, IFC), and this changes per file over time. Projects handle it differently: some put it in the file name, some in the drawing's title block, some as a column in the CDE. ISO 19650 treats status and revision as metadata of the file, so the file name (the document's identity) never changes.

## Decision
- DocCtl keeps the **issue purpose in its own column** (`issue_purpose`) in the master document list, filled in by the document controller (later: read from a CDE export).
- The file name stays the document's identity: number + revision, no status.
- The default vocabulary is the industrial set (FYI, IFR, IFA, IFT, IFC, AFC, ASB). ISO 19650 status codes (S1-S4, A1...) can be added as another vocabulary.
- Which purposes belong in which CDE state is configured per project (milestone M1.2).

## Consequences
- The list can be filtered and checked by purpose, per file.
- A drawing's title block can still *show* the purpose, but the list is where it is tracked. A later check can compare the title block (read from the PDF) with the list.
- "IFC" always means *issued for construction* in DocCtl, not the `.ifc` model format.
