# mba-business-audit

**An open-source AI Agent Skill for Claude Code, Antigravity (Gemini CLI), OpenAI Codex, and Cursor** that turns your coding agent into a strict MBA strategy consultant, unit-economics diagnostician, CRO copywriter, and automated site-overhaul orchestrator.

Instead of letting an LLM hallucinate generic personas, invent fake SLAs, or blindly rewrite landing pages while breaking SEO, `mba-business-audit` enforces a **6-phase gated pipeline** backed by **zero-dependency Python 3 tools**:

1. **Source-of-Truth Grounding (`[ФАКТ]` vs `[ГИПОТЕЗА]`):** Reads actual pricing configs, code, billing, and tax/legal constraints before writing a single number.
2. **Modular MBA Strategy Package (`01`–`05` + `audit-clusters/`):** Unit economics & margin-killer table (ARPU, COGS, support load, CAC, LTV, Payback), Founder Capacity 80/20 math, 36-month TCO Competitive Battlecards, deep 8-slot ICP/JTBD/CJM personas, Objections Matrix, ready-to-paste commercial offers, legal/compliance guardrails, and page-by-page site CRO audit.
3. **Independent Adversarial Fact-Check (`00-AUDIT-REPORT.md`):** Spawns a fresh read-only auditor subagent to cross-check every claim, price, URL, and legal promise against your real codebase until `0 P0` blockers remain.
4. **Standalone Offline Interactive HTML Portal (`scripts/build_portal.py`):** Compiles your markdown strategy package into a single self-contained `index.html` with sidebar tabs, `⌘K` instant live search, responsive `@container` tables, collapsible accordions, one-click offer copy buttons, and `localStorage` roadmap checkboxes (works double-clicked offline in Safari/Chrome).
5. **Pre-Rewrite Search / SEO Reconciliation:** Locks ranking URLs, commercial search phrases, `title != H1` distinctness, Schema.org fields, and zero internal `rel="nofollow"` BEFORE editing `src/`.
6. **Parallel Non-Overlapping Wave Execution + Assembled-Site QA (`scripts/audit_built_site.py`):** Splits large site rewrites across disjoint parallel subagents (`P0 -> Wave 1A -> Wave 1B -> Wave 2`), then verifies 100% of assembled `dist/` HTML pages (copy purity, bureaucratic stop-words, em-dashes, broken `#anchors`, missing SVG `<use>` symbols, duplicate titles, internal `nofollow`) plus 2-engine Playwright geometry (Chromium + WebKit iPhone).

---

## Why This Skill Exists (What Fails Without It)

When asked to "audit my business by MBA standards and rewrite our 30–100 page site," standard AI agents predictably fail in 5 expensive ways:

| Default LLM Failure | How `mba-business-audit` Prevents It |
|---|---|
| Invents realistic-sounding prices, SLAs, or guarantees out of thin air | **Iron Gate 1:** Every unverified figure MUST be tagged `[ГИПОТЕЗА: проверить у владельца]` and signed off before touching code |
| Writes a shallow 1-file summary with 3-bullet textbook personas | **Modular 6-doc Spec:** Forces full unit-economics margin diagnosis, 3-yr TCO Battlecards, 8-slot ICP/JTBD/CJM profiles, and cluster-level audits |
| Misses factual, tax, or NDA contradictions in its own draft | **Phase 2 Adversarial Audit:** Fresh read-only subagent audits `01`–`05` vs real repo code (`0 P0` gate before portal/code edits) |
| Breaks Top-10 SEO rankings while improving copy | **Phase 4 Search-Lock:** Reconciles GSC / Webmaster / Wordstat / SEO audit flags before modifying a single `title` or `H1` |
| Checks text quality only on edited snippets, missing layout & CSS bugs | **Phase 5 Assembled-Site Gates:** `scripts/audit_built_site.py` scans every page in `dist/` + 2-engine Playwright checks `H1` line-wrap and cramped `border-top` padding |

---

## Architecture & Pipeline

```text
Phase 0: Grounding (code, prices, CRM/taxes/laws) -> tag [ФАКТ] vs [ГИПОТЕЗА]
   |
Phase 1: MBA Package (01..05 + audit-clusters/) -> Unit Economics, ICP/JTBD/CJM, Offers, Guardrails, Site Audit
   |
Phase 2: Independent Adversarial Audit (00-AUDIT-REPORT.md) -> fresh subagent vs code/prices/laws -> 0 P0
   |
Phase 3: Offline HTML Portal (scripts/build_portal.py) -> Owner review & sign-off on all [ГИПОТЕЗА]
   |
Phase 4: Search/SEO Data Reconciliation (GSC / Yandex Webmaster / SEO audit DB) -> lock URLs, titles, H1, rel
   |
Phase 5: Parallel Non-Overlapping Waves -> Build -> Per-Page Audit (scripts/audit_built_site.py) + 2-Engine Playwright QA -> Owner "yes" -> Live Deploy
```

---

## Installation (1 Command)

This skill follows the cross-runtime Agent Skills (`SKILL.md`) specification and works identically in **Claude Code**, **Antigravity (Gemini CLI)**, **OpenAI Codex CLI**, and **Cursor**.

### Claude Code (Canonical)
```bash
git clone https://github.com/Hwingard/mba-business-audit.git ~/.claude/skills/mba-business-audit
```

### Antigravity (Gemini CLI) & OpenAI Codex (Symlink to Same Copy)
```bash
mkdir -p ~/.gemini/skills ~/.codex/skills
ln -sfn ~/.claude/skills/mba-business-audit ~/.gemini/skills/mba-business-audit
ln -sfn ~/.claude/skills/mba-business-audit ~/.codex/skills/mba-business-audit
```

### Project-Local Installation (Cursor / Team Repo)
```bash
git clone https://github.com/Hwingard/mba-business-audit.git .claude/skills/mba-business-audit
```

**Requirements:** Python 3.9+ (standard library only, zero `pip install` needed for both scripts). Optional: `humanizer-ru` (Russian text purity scanner) and Playwright for 2-engine visual QA.

---

## Usage & Example Prompts

Once installed, trigger the skill naturally inside any project repository:

**English:**
> "Run a full MBA business audit on this project: diagnose our unit economics and pricing ladder, build ICP/JTBD/CJM profiles and 3-year TCO battlecards, run an independent fact-check, compile an offline HTML strategy portal, and prepare a wave-based website copy overhaul."

**По-русски:**
> «Разбери этот проект по MBA: просчитай юнит-экономику, маржу и прайсинг, проработай портреты ЦА (ICP/JTBD/CJM) и офферы под все разделы, проведи независимый факт-чек, собери интерактивный HTML-портал стратегии и перепиши тексты сайта волнами без провала по SEO».

---

## Bundled Zero-Dependency Scripts

### 1. Offline Interactive HTML Portal Generator (`scripts/build_portal.py`)
Turns any `docs/mba-strategy-*/` folder (`00`–`05*.md` + optional `audit-clusters/*.md`) into a single self-contained offline HTML application:

```bash
python3 ~/.claude/skills/mba-business-audit/scripts/build_portal.py \
  --docs-dir docs/mba-strategy-2026-12 \
  --title "Acme B2B" \
  --subtitle "acme.example · 2026-12" \
  --version "v1.0 PASS"
```

**Features built-in:**
- Auto-generated executive **Dashboard** with KPI tiles, key market shifts, positioning callout, and quick-nav cards (customizable via optional `portal-meta.json`).
- Sidebar navigation + mobile slide-over drawer (verified `0` overflow on iPhone WebKit `393x852`).
- Instant `⌘K` search across all documents + browser find-in-page (`hidden="until-found"` + `beforematch`) + "Show all as one page" mode + Print/PDF stylesheet.
- Modern CSS `@container` responsive tables (sticky headers on desktop, stacked labeled cards on mobile).
- Native `<details>/<summary>` accordions for personas (`### P1...`), objections (`### В1...`), and cluster audits (`audit-clusters/*.md`).
- One-click **Copy** buttons on ready commercial offer cards (`### O1...`).
- Interactive roadmap checklists (`- [ ]`) with progress bar persisted in `localStorage`.
- Automatic color-coded badges for `[ФАКТ]` (green) and `[ГИПОТЕЗА...]` (amber).

### 2. Assembled-Site Quality & SEO Verifier (`scripts/audit_built_site.py`)
Audits every built `*.html` page in `dist/` in seconds (parallelized):

```bash
python3 ~/.claude/skills/mba-business-audit/scripts/audit_built_site.py \
  --dist dist \
  --domain https://example.com \
  --min-score 90
```

**Checks performed per page:**
- Strips build-time invisible word-joiners (`U+2060`, `U+FEFF`, `U+200B`) before text analysis.
- Optional `humanizer-ru` per-page scan (auto-detects `~/.humanizer-ru/bin/python`, automatically passes `--genre legal` on legal/privacy/offer URLs, fails on any hard ban).
- Russian info-style (`ru-text` / Ilyakhov) bureaucratic stop-words and clichés (with smart exemptions for literal IT nouns like "база данных" / "персональные данные" and statutory "не является публичной офертой").
- Em-dash (`—`) and custom `--ban-words` detection.
- SEO & HTML integrity: missing/duplicate `<title>`, `<meta name="description">`, `<h1>` count & length, `title === H1` duplication, heading skips (`h1 -> h3`), broken `#anchor` links, missing local SVG `<use href="#...">` symbol targets, internal `rel="nofollow"` links, automatic handling of `noindex` technical pages.

---

## Repository Contents

```text
mba-business-audit/
├── SKILL.md                                  # Core 6-phase pipeline, Iron Gates, Anti-Rationalization table
├── README.md                                 # Documentation & installation guide
├── LICENSE                                   # MIT License
├── references/
│   ├── unit-economics-and-pricing.md         # ARPU/COGS/CAC/LTV/Payback, 80/20 capacity, RF tax TCO, 3-yr Battlecards, Echelons 1/2/3
│   ├── mba-deliverables-spec.md              # Exact schema for 01..05 + 00-AUDIT-REPORT.md & adversarial auditor prompt
│   ├── seo-and-copy-gates.md                 # Pre-rewrite Search-Lock, post-build audit, 2-engine Playwright geometry QA, deploy gate
│   └── portal-and-waves-playbook.md          # HTML portal usage & parallel disjoint wave orchestration
└── scripts/
    ├── build_portal.py                       # Standalone offline HTML strategy portal generator (Python 3 stdlib)
    └── audit_built_site.py                   # Per-page assembled-site copy, SEO, anchor & SVG verifier (Python 3 stdlib)
```

---

## О скилле по-русски

**`mba-business-audit`:** прикладной скилл для AI-агентов (**Claude Code, Antigravity, Codex, Cursor**), который проводит полный MBA-аудит бизнеса, экономики и сайта с измеримыми гейтами качества.

Что делает скилл на любом коммерческом проекте (B2B-услуги, SaaS, агентство, интернет-магазин):
- **Чинит экономику и прайсинг:** разбирает маржу по тарифам, находит убыточные "пожиратели поддержки", считает CAC/LTV/Payback, пропускную способность команды 80/20, налоговую нагрузку РФ (УСН без НДС vs ОСНО НДС 22 %, 54-ФЗ, ЭДО, 44-ФЗ / Реестр ПО) и 3-летний TCO против конкурентов.
- **Прорабатывает ЦА и офферы без воды:** строит 100 % карту URL -> персоны (`P1..Pn`) с JTBD, триггерами найма/увольнения, CJM и матрицей возражений, а также готовые H1, лиды, цены и CTA.
- **Ловит галлюцинации до правок сайта:** запускает независимого read-only аудитора (`00-AUDIT-REPORT.md`), который сверяет каждую цифру, цену и норму права (152-ФЗ, 38-ФЗ, 54-ФЗ, ст. 437 ГК РФ) с кодом репозитория.
- **Собирает офлайн HTML-портал стратегии (`build_portal.py`):** владелец читает всю стратегию в удобном интерфейсе с меню, поиском `⌘K`, аккордеонами, кнопками копирования офферов и интерактивным трекером задач вместо сырых `.md` файлов.
- **Обновляет сайт волнами без провала по SEO:** сверяет целевые фразы и правила аудита до правок, раздаёт непересекающиеся файлы параллельным субагентам, а после финальной сборки прогоняет каждую страницу `dist/` через `audit_built_site.py` и двухдвижковый Playwright (Chromium + WebKit iPhone).

Парный скилл для самого SaaS-продукта (меню, кнопки, пути клиентов, онбординг, NRR): [`saas-product-mba`](https://github.com/Hwingard/saas-product-mba).

---

## Sister Skill

Building or overhauling the **inside of a SaaS app** (OOUX menus, button hierarchy, 5-state screens, PLG onboarding/retention flows, event telemetry, and Playwright role QA)? Pair this with [`saas-product-mba`](https://github.com/Hwingard/saas-product-mba).

---

## License

[MIT](LICENSE)
