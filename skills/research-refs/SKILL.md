---
name: research-refs
description: 'Tidy messy pasted citation text into uniformly formatted references. Trigger: "clean up references" / "format these citations" / "messy citations" / "organize these references". Splits pasted blocks into entries, parses fields, verifies/fills in via Crossref/PubMed, auto-deduplicates, asks for target format, and outputs a clean list (chat + optional file). Supports all document types (journal/conference/book/patent/thesis/web/standard), auto-detects and annotates type, supports Chinese references, normalizes English authors to "SURNAME Initials". Never fabricates fields; unresolvable entries are flagged for manual handling.'
---

# research-refs

## Trigger

The user pastes a block of messy, inconsistently formatted citations (copied from Word, web pages, reference managers, or hand-typed) into the chat and asks for a clean, uniformly formatted reference list.

- Input can be: a run of mixed free text, or a list of numbered/quoted entries
- Output format is requested from the user (default GB/T 7714-2015); GB/T / APA / Vancouver / others supported
- Handles Chinese and English references mixed together

## Six-step pipeline

**Report intermediate results to the user after every step** (how many entries parsed, how many deduplicated, which flagged for manual handling). Do not silently produce the final list in one shot.

### Step 1: Split into entries

- Split the continuous pasted text into individual reference entries.
- Split cues, tried in priority order:
  1. Existing numbering (`[1]` / `1.` / `1)`) or bullets
  2. Citation type markers (`[J]` / `[C]` / `[M]` etc.)
  3. Author + year phrasing patterns (`Spronk D, et al. 2021` / `Wang S (2024)`)
  4. DOI / period + capitalized-start heuristic
- Regions that cannot be split reliably are flagged as "split uncertain" for manual confirmation.

### Step 2: Parse fields

For each entry, extract: authors, year, title, journal/book title, volume, issue, pages, publisher, DOI, URL, patent number, etc.

- Parse according to document type; type is auto-detected and annotated (GB/T type markers `[J][C][M][D][P][EB/OL][S]` etc.).
- Chinese references: keep Chinese full author names (surname first) and Chinese journal titles; keep English abstract/DOI if present.
- English authors: normalize to "SURNAME Initials" (`Zhang San` → `ZHANG S`, `John H. Lee` → `LEE J H`).
- **Show the parse result to the user**: list entries with missing/suspicious fields separately for confirmation or supplementation before continuing.

### Step 3: Verify and fill in online (best effort, never fabricate)

- Entry has DOI: query Crossref `https://api.crossref.org/works/{DOI}` to fill in/correct volume, issue, pages, full journal name, year.
- No DOI: search Crossref by title + author (`https://api.crossref.org/works?query.bibliographic=...`), show the top candidates for the user to pick.
- Medical journals may be cross-checked via PubMed (esearch + esummary) to confirm volume/issue/pages.
- Chinese academic references (CNKI etc.) that cannot be verified online are marked "not verified online".
- **Unverifiable fields are marked "TBD" — never invent volume, issue, pages, or year.**
- When scraping web pages, mind payload size: prefer APIs and JSON-LD/meta fragments; avoid full-page webfetch.

### Step 4: Auto-deduplicate

- Duplicate detection: identical DOI, or "similar title + same first author".
- On match, keep one entry automatically (prefer the most complete / verified one), **no user prompt**.
- Report the result: how many removed, which kept.

### Step 5: Ask for target format (question tool)

- Ask output format: GB/T 7714-2015 (default) / APA / Vancouver / custom.
- Ask whether to sort by author or keep original order (default: keep original order).
- Ask output form: chat only / write to a `.md` file (path optional).

### Step 6: Output

- Output the full cleaned list in chat, consecutively numbered, uniformly formatted, ready to copy.
- If the user wants a file, write it to the given `.md` path.
- Append a "manual queue" at the end: entries flagged "split uncertain", fields marked "TBD", and entries not verified online.

## Iron rules

- **Never fabricate any field** (authors, year, volume/issue/pages, DOI). Mark unverifiable ones "TBD" and list them in the manual queue.
- **Report intermediate results after every step**; especially the field-parse output from step 2 and the verification diffs from step 3 must be shown to the user.
- Online verification relies on authoritative sources (Crossref/PubMed/journal site); annotate when sources conflict.
- Keep the original order (unless the user asks to sort); do not silently reorder.
- Auto-dedupe does not ask, but must be reported (what was removed).
- Support Chinese references; never force Chinese author names into pinyin/English.

## Anti-patterns (to avoid)

- Given messy text, producing the final list in one shot without showing the parse/dedupe intermediate results.
- Filling in volume/issue/pages from experience → fabrication.
- Not verifying when there is no DOI → this skill requires best-effort title matching.
- Converting Chinese authors to pinyin/English.
- Only supporting GB/T, not user-requested formats like APA.

## Reference commands (verification)

```powershell
# Has DOI: fetch volume/issue/pages
$m = (Invoke-RestMethod -Uri "https://api.crossref.org/works/{DOI}" -TimeoutSec 25 -Headers @{"User-Agent"="research-refs/1.0 (mailto:test@example.com)"}).message
$m.volume; $m.issue; $m.page; $m.'container-title'[0]

# No DOI: search by title+author, top 5 candidates
$r = (Invoke-RestMethod -Uri "https://api.crossref.org/works?query.bibliographic={title author}&rows=5" -TimeoutSec 25 -Headers @{"User-Agent"="research-refs/1.0 (mailto:test@example.com)"}).message.items
$r | ForEach-Object { $_.title[0] + " | " + $_.'container-title'[0] + " | " + $_.DOI }
```
