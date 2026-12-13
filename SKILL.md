---
name: mba-business-audit
description: Use when auditing or overhauling a business project, its unit economics, pricing, target audiences (ICP/JTBD/CJM), value propositions, or full-site copy and CRO, or when asked for an MBA-level strategy package, interactive HTML strategy portal, and wave-based website rewrite ("разбери проект по MBA", "проработай ЦА и офферы", "почини экономику и сайт", "аудит текстов всего сайта", "собери HTML-портал стратегии").
---

# MBA Business Audit, Economics & Full-Site Overhaul

## Core Principle

Ground every figure, price, SLA, and legal claim in actual project files or verified data before writing strategy or copy. Never jump straight from business ideas to editing website pages: separate grounding, MBA documentation, adversarial fact-check, owner sign-off, search/SEO reconciliation, and wave-based execution behind hard gates.

## 6-Phase Pipeline

```text
Phase 0: Grounding (code, prices, CRM/taxes/laws) -> tag [ФАКТ] vs [ГИПОТЕЗА]
   |
Phase 1: MBA Package (01..05 + audit-clusters/) -> Economics, ICP/JTBD/CJM, Offers, Guardrails, Site Audit
   |
Phase 2: Independent Adversarial Audit (00-AUDIT-REPORT.md) -> fresh subagent vs code/prices/laws -> 0 P0
   |
Phase 3: Offline HTML Portal (scripts/build_portal.py) -> Owner review & sign-off on all [ГИПОТЕЗА]
   |
Phase 4: Search/SEO Data Reconciliation (GSC / Yandex Webmaster / SEO audit DB) -> lock URLs, titles, H1, rel
   |
Phase 5: Parallel Non-Overlapping Waves -> Build -> Per-Page Audit (scripts/audit_built_site.py) + 2-Engine Playwright QA -> Owner "yes" -> Live Deploy
```

### Phase 0: Grounding & Source-of-Truth Extraction
Read actual project sources BEFORE drafting a single number or claim:
- Pricing configs, offer JSON/YAML, tariffs, billing/CRM exports, analytics, existing pages, and `CLAUDE.md` / `HANDOFF.md`.
- Tax regime (ИП УСН vs ООО ОСНО/НДС, п. 1 ст. 145 НК РФ), payment methods (54-ФЗ, ЭДО), procurement barriers (44-ФЗ/223-ФЗ, Реестр ПО), and NDA/client anonymization rules.
- Mark every number found in code/records as `[ФАКТ]`. Mark every estimate, benchmark, proposed price, or unverified SLA as `[ГИПОТЕЗА: проверить у владельца]`. Never present an invented SLA, compensation, or price as confirmed fact.

### Phase 1: MBA Documentation Package (`docs/mba-strategy-<YYYY-MM>/`)
Create the 5 modular documents (detailed blueprints in [references/mba-deliverables-spec.md](references/mba-deliverables-spec.md) and [references/unit-economics-and-pricing.md](references/unit-economics-and-pricing.md)):
1. `01-market-economics-porter.md`: Market shifts & PESTEL, Unit Economics & Margin-Killer diagnosis (ARPU, COGS, support ticket cost, Gross/Contribution Margin, CAC, LTV, Payback), Founder/Team Capacity 80/20 math, RF Tax & Pricing TCO, Porter + 3-Year TCO Battlecards vs competitors, Brand Architecture, and Portfolio Kill/Fix/Scale Echelons (1/2/3).
2. `02-icp-jtbd-cjm-objections.md`: 100% URL-to-Persona map, deep ICP profiles (`P1..Pn` with JTBD Functional/Emotional/Social, Hiring/Firing triggers, CJM friction + proof artifacts), and Top Objections Matrix grounded in facts.
3. `03-offers-pricing-roadmap.md`: Pricing ladder & packaging, ready-to-paste commercial offers (`H1`, lead, price, proof, CTA), Jargon-to-Money dictionary ("Было -> Стало"), URL/anti-cannibalization map, and prioritized P0 -> Wave 1A -> Wave 1B -> Wave 2 roadmap + KPIs.
4. `04-tov-compliance-guardrails.md`: Tone of Voice, Russian legal stop-list (152-ФЗ, 38-ФЗ, 54-ФЗ, ст. 437 ГК РФ, tax/VAT wording), NDA/anonymization rules, and forbidden words/clichés.
5. `05-full-site-copy-audit.md` (+ `audit-clusters/*.md` for sites > 20 pages): Audit EVERY existing page by cluster with 0–10 CRO/copy score, critical defects, and concrete "Было -> Стало" fixes.

### Phase 2: Independent Adversarial Audit (`00-AUDIT-REPORT.md`)
MANDATORY before building the HTML portal or touching site code:
- Launch a fresh read-only subagent with zero drafting history to audit `01`–`05` against real repository code, pricing configs, and RF laws (prompt template in [references/mba-deliverables-spec.md](references/mba-deliverables-spec.md)).
- Fix every P0 blocker (fabricated numbers, pricing mismatches, legal/NDA leaks, conflicting offers, missing `[ГИПОТЕЗА]` tags) and verify `0 P0` remain.

### Phase 3: Interactive Offline HTML Portal + Owner Sign-Off
Build a single self-contained HTML portal directly from `00`–`05` so the owner reviews structured tabs instead of raw markdown:
```bash
python3 ~/.claude/skills/mba-business-audit/scripts/build_portal.py \
  --docs-dir docs/mba-strategy-<YYYY-MM> \
  --title "<Project Name>"
```
Verify the generated `index.html` opens cleanly with `0` console errors and `0` horizontal overflow (desktop + mobile). Present the portal alongside a concise list of `[ГИПОТЕЗА]` decisions requiring owner sign-off. Wait for approval before touching website code.

### Phase 4: Search / SEO Data Reconciliation
BEFORE rewriting any `title`, `H1`, URL, or link attribute, pull live search data per [references/seo-and-copy-gates.md](references/seo-and-copy-gates.md):
- Check your SEO tracker / audit database (read-only), Google Search Console Top-10 pages, Yandex Webmaster / Wordstat demand, regional targeting, and open SEO audit flags (`links_internal_nofollow`, `snippet_title_matches_h1`, `search_target_phrase`, `schema_*`).
- Never silently drop a working commercial search phrase, duplicate `title === H1`, add `rel="nofollow"` to internal links, or break an existing ranking URL.

### Phase 5: Parallel Wave Execution & Assembled-Site Quality Gates
Orchestrate copy/CRO/pricing changes in waves using parallel subagents with **strictly disjoint file lists** (playbook in [references/portal-and-waves-playbook.md](references/portal-and-waves-playbook.md)):
- **P0**: critical speed, broken UX, glaring vitrine jargon.
- **Wave 1A**: compliance, legal/tax wording, NDA fixes, pricing single-source sync.
- **Wave 1B**: home, core commercial services, SEO/trust/cases, main forms.
- **Wave 2**: secondary products, industry/long-tail landing pages.
- Coordinator alone runs full build between waves.

After the final build, run BOTH deterministic verification gates on the assembled output (`dist/`), NOT on edited excerpts:
1. **Per-Page Text, Legal & SEO Audit:**
   ```bash
   python3 ~/.claude/skills/mba-business-audit/scripts/audit_built_site.py \
     --dist dist --domain https://<domain>
   ```
   Requires: `0` `humanizer-ru` hard bans across 100% of built pages (script strips `U+2060` word-joiners and uses `--genre legal` on legal paths), average purity `>= 90/100`, `0` real `ru-text` stop-words/clichés/em-dashes, `0` broken `#anchors` or missing SVG `<use>` targets, `0` internal `rel="nofollow"`.
2. **2-Engine Playwright Visual & DOM Geometry QA:** Chromium (`1440x900`, `1024x768`) + WebKit iPhone 15 (`393x852`): `0` horizontal overflow, `H1 <= 4` lines & CTA visible above fold, no cramped `border-top` padding (`paddingTop < 8px` caused by CSS specificity overrides), `0` broken images/console errors, plus visual inspection of screenshots (rules in [references/seo-and-copy-gates.md](references/seo-and-copy-gates.md)).

Deploy to production ONLY after explicit owner confirmation ("выкатывай" / "да"). Push to all configured Git remotes, verify live HTTP 200, trigger IndexNow, and log SEO changes via `seo-worklog`.

## Iron Gates (Never Violate)

1. **No ungrounded numbers:** Every price, SLA, margin, or compensation is either `[ФАКТ]` from source files or explicitly tagged `[ГИПОТЕЗА: проверить у владельца]`.
2. **No single-file summary substitute:** Full audits require modular `01`–`05` + `00-AUDIT-REPORT.md` + generated offline `index.html` portal.
3. **No site edits before `0 P0` + owner sign-off + SEO sync.**
4. **No excerpt-only text checks:** Always scan every assembled HTML page in `dist/` with `scripts/audit_built_site.py` + 2-engine Playwright geometry.
5. **No silent prod deploy:** Explicit owner approval required before live deployment.

## Anti-Rationalization Table

| Excuse | Reality |
|---|---|
| "Времени в обрез, соберу всё в один `mba-audit.md` и 8 слайдов" | One flat file hides missing unit economics, compliance gaps, and page-level defects. Modular `01`–`05` + `build_portal.py` takes minutes and produces an actionable portal. |
| "Я сам всё внимательно написал, независимый аудит `00` не нужен" | Authors have blind spots: an independent auditor in production caught 20 P0 blockers (wrong VAT status, broken links, NDA leaks, conflicting prices) in freshly drafted docs. |
| "Придумаю реалистичный тариф 9 900 ₽ и SLA 15 мин для примера" | Unmarked invented numbers leak straight into live offers and legal liability. Tag every unverified assumption `[ГИПОТЕЗА: проверить у владельца]`. |
| "SEO проверим после переписывания, главное сохранить URL" | Rewriting `H1`/`title` without GSC/Wordstat/SEO-audit data destroys Top-10 commercial queries and triggers `snippet_title_matches_h1` or `links_internal_nofollow` regressions. |
| "Я проверил `humanizer-ru` на своих фрагментах, сайт чистый" | Assembled pages combine layouts, cards, footers, and build-time `U+2060` characters. Always run `scripts/audit_built_site.py` on every page of `dist/`. |
| "Сборка зелёная и overflow = 0, скриншоты смотреть не надо" | CSS specificity overrides (`margin: 0` on `border-top` captions), 8-line H1s, and missing SVG symbols pass `overflow = 0` and ruin live pages. Run DOM geometry checks + inspect screenshots. |
| "Сделаю правки всех 30–75 страниц в одном контексте" | Long single-context rewrites degrade copy quality and cause partial edits. Partition disjoint files across parallel wave subagents. |

## Red Flags (Stop Immediately)

- Drafting an offer with a price, SLA, discount, or compensation not verified in repo/owner data and missing `[ГИПОТЕЗА]`.
- Editing `src/` before `00-AUDIT-REPORT.md` shows `0 P0` and before checking search/SEO data.
- Reporting "все тексты проверены" without running `scripts/audit_built_site.py` over built `dist/`.
- Adding `rel="nofollow"` to internal links, duplicating `title` and `H1`, or using banned words ("под ключ", "админка", "лучший", "№1", em-dashes `—`).
- Putting engineering jargon ("15 из 15 автотестов", "Lighthouse 100") on commercial pages instead of owner money outcomes.

## Reference Files & Tools

- [references/unit-economics-and-pricing.md](references/unit-economics-and-pricing.md): Unit economics, margin-killer diagnosis, capacity 80/20 math, RF tax/VAT TCO, 3-yr Battlecards, portfolio kill/scale matrix.
- [references/mba-deliverables-spec.md](references/mba-deliverables-spec.md): Exact schema for `01`–`05` + `00-AUDIT-REPORT.md`, deep ICP/JTBD/CJM template, adversarial auditor prompt.
- [references/seo-and-copy-gates.md](references/seo-and-copy-gates.md): Search/SEO reconciliation (GSC/Wordstat/audit DB), per-page text/SEO gates, 2-engine Playwright geometry & visual QA, deploy checklist.
- [references/portal-and-waves-playbook.md](references/portal-and-waves-playbook.md): Generating the interactive HTML portal and orchestrating parallel disjoint wave subagents.
- `scripts/build_portal.py`: Standalone Python 3 generator for the interactive offline HTML portal.
- `scripts/audit_built_site.py`: Standalone Python 3 per-page `humanizer-ru`, `ru-text`, SEO, anchor, and SVG verifier for built `dist/`.
- Related skills: `humanizer-ru`, `ru-text`, `modern-web-guidance`, `site-craft`, `seo-worklog`.
