# Interactive HTML Portal & Parallel Wave Execution Playbook

## Part 1: Generating the Interactive Offline HTML Portal (Phase 3)

After `00-AUDIT-REPORT.md` reaches `0 P0`, compile `docs/mba-strategy-<YYYY-MM>/` into a standalone offline `index.html` that the business owner can open directly in Safari or Chrome (double-click, zero server, zero internet):

```bash
python3 ~/.claude/skills/mba-business-audit/scripts/build_portal.py \
  --docs-dir docs/mba-strategy-<YYYY-MM> \
  --title "<Название проекта>" \
  --subtitle "<Домен и дата>" \
  --version "v1.0 PASS"
```

### What `build_portal.py` Builds Automatically
- **Auto-discovery:** Reads every `*.md` in `--docs-dir` in natural order (`01..05`, `00` as Audit tab) plus any `audit-clusters/*.md` embedded as collapsible deep-audit cards inside `05`.
- **Dashboard tab:** Extracts executive summary shifts from `01`, counts documents, tables, personas (`P1..Pn`), offers (`O1..On`), roadmap tasks, `[ГИПОТЕЗА]` items, and `00-AUDIT-REPORT.md` status into KPI tiles + Quick Nav cards.
- **Interactive components:**
  - Sidebar navigation + mobile drawer (tested 0 overflow at 393px WebKit).
  - Instant `⌘K` search across all documents + browser `beforematch` find-in-page + "Показать всё одной лентой" toggle + clean Print/PDF CSS.
  - Responsive `@container` pipe tables with sticky headers/first column and mobile stacked card labels (`--label-N`).
  - Native `<details>/<summary>` accordions with Expand/Collapse All button for personas (`### P...`), objections (`### В...` / `### Возражение...`), and cluster audits.
  - One-click **"Скопировать"** buttons on ready offer cards (`03*`).
  - Interactive roadmap checkboxes (`- [ ]` / `- [x]`) with progress bar persisted in `localStorage` per project.
  - Automatic visual pills for `[ФАКТ]` (green) and `[ГИПОТЕЗА...]` (amber) so unverified assumptions stand out immediately.
- **Optional `portal-meta.json`:** Place `portal-meta.json` inside `--docs-dir` to customize dashboard KPI tiles (`[{"val": "...", "label": "..."}]`) or brand accent color (`--pine`). If omitted, `build_portal.py` computes clean defaults automatically.

### Portal Smoke-Check Before Showing the Owner
Open the generated `index.html` via headless Playwright (Chromium `1440x900` + WebKit `393x852`) or inspect output stats:
- Confirm `0` em-dashes reported in source docs (fix source docs if any appear).
- Confirm `0` JS console errors and `0` horizontal overflow on desktop and mobile.

---

## Part 2: Parallel Non-Overlapping Wave Execution (Phase 5)

Never rewrite 30–100 website pages sequentially in one bloated conversation: context degradation causes missed stop-words, forgotten SEO phrases, and half-finished pages.

### Wave Ordering
1. **Sprint P0 (Fast Wins):** Critical hero performance, broken UX, glaring vitrine jargon.
2. **Wave 1A (Compliance & Single Source of Truth):** Tax/VAT wording, NDA/anonymization fixes, legal stop-list cleanup, shared pricing/offers data files.
3. **Wave 1B (Core Commercial & Trust):** Home page, flagship services/products, SEO/pricing pages, trust/about/cases/portfolio, primary conversion forms.
4. **Wave 2 (Long Tail & Secondary Products):** Secondary modules, industry/vertical landing pages, supporting product pages.

### Subagent Partitioning Rules
- Launch 2–5 parallel subagents (`self` type) **per wave**.
- **Strictly disjoint file ownership:** No two subagents in the same wave may ever touch the same file. Put shared data/layout files in Wave 1A before Wave 1B workers read them.
- **Coordinator owns builds and gates:** Workers NEVER run full site builds, Playwright, or `git commit`. When all workers in a wave finish, the coordinator runs `npm run build` (or project build), checks for broken imports/types, and then starts the next wave.

### Mandatory Worker Brief Template
Every wave subagent prompt MUST specify:
1. **Exact owned file list** (and explicit "DO NOT touch any other file").
2. **Source-of-truth references:** Exact sections of `03-offers-pricing-roadmap.md`, `04-tov-compliance-guardrails.md`, and `05-full-site-copy-audit.md` (or its `audit-clusters/*.md`).
3. **SEO locks from Phase 4:** Protected URLs, required search phrases, `title != h1`, `H1 <= 70 chars` (3–4 lines max), NO `rel="nofollow"` on internal links.
4. **Copy guardrails:** Zero em-dashes `—`, zero banned words ("под ключ", "админка", "лучший", "№1", bureaucratic "данный/является"), zero unverified numbers, zero engineering jargon on commercial pages.
5. **Return contract (<= 5 lines):** Modified files list, summary of key copy/price changes, any unexpected blockers or cross-file dependencies spotted.

### Post-Wave Integration Sequence (Coordinator)
1. Run full project build (`npm run build` / Astro / Next / static build).
2. Run `python3 ~/.claude/skills/mba-business-audit/scripts/audit_built_site.py --dist <dist> --domain <url>`.
3. Fix every hard ban, `< 90/100` commercial page, `ru-text` violation, broken anchor, or missing SVG target; rebuild and re-run until `exit 0`.
4. Run 2-engine Playwright visual/DOM geometry QA (Chromium + WebKit iPhone) and inspect key screenshots with `read_file`.
5. Fix any spacing/H1/overflow defects, rebuild, re-verify, and present concise evidence to the owner for deployment approval.
