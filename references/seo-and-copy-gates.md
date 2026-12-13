# SEO Reconciliation, Copy Quality & Visual/DOM Verification Gates

This playbook prevents the two costliest failure modes of site overhauls: (1) destroying existing organic search rankings while rewriting copy, and (2) shipping broken layouts or AI-slop text because only excerpts were checked.

## Gate A: Pre-Rewrite Search / SEO Data Reconciliation (Phase 4)

Run BEFORE modifying a single `title`, `description`, `H1`, URL, or link attribute in `src/`:

### 1. Pull Live Search & Audit Data (Read-Only)
- **If the site is tracked in a local/managed SEO audit system or database:**
  Query its read-only audit/core tables for:
  - Target semantic core phrases mapped to each URL;
  - Regional targeting code (e.g., Moscow vs nationwide vs local region);
  - Open automated audit failures (`FAIL` / `WARN`) such as `links_internal_nofollow`, `snippet_title_matches_h1`, `search_target_phrase`, `schema_*`, `meta_description_length`, `h1_missing`.
- **For any site (standard search tools):**
  Pull Google Search Console Top-10 organic pages, Yandex Webmaster / Metrika top entry pages, and keyword demand (Wordstat, Ahrefs, Semrush, or DataForSEO/Firecrawl MCP if connected).

### 2. Produce a Search-Lock Table Before Rewriting
Create a short lock checklist for all wave workers:
- **Protected URLs (Top-10 / traffic winners):** Exact URL slugs that MUST NOT change (or must have 301 redirects if consolidated).
- **Required Commercial Phrases:** Exact search queries that MUST stay in `title`, `H1`, and first paragraph (with natural Russian inflection).
- **Title vs H1 Distinctness:** `title` and `H1` MUST NOT be identical (`snippet_title_matches_h1` rule). Keep `title` concise with geo/commercial modifier (`50–68` chars) and `H1` punchy (`<= 70` chars, `<= 3–4` lines visually).
- **Internal Link Hygiene:** NEVER add `rel="nofollow"` to internal links (even to `/legal/`, `/privacy/`, or secondary pages: triggers `links_internal_nofollow` FAIL in search audits).
- **Schema.org & IndexNow:** Preserve valid JSON-LD fields (priceCurrency, address, telephone, areaServed) and keep the `<key>.txt` IndexNow file in `public/`.

---

## Gate B: Assembled-Site Text, Legal & SEO Audit (Phase 5, Post-Build)

**Why excerpt scanning fails:** Checking only the paragraph you edited misses layout headers, shared cards, footers, repeated CTAs, and build-time typography transforms (like `remark-ru` / `typo()` injecting `U+2060` invisible word-joiners around numeric ranges `2–3`, which causes `humanizer-ru` to false-flag `-45` points unless stripped!).

Run the bundled deterministic verifier over EVERY built HTML page in `dist/`:

```bash
python3 ~/.claude/skills/mba-business-audit/scripts/audit_built_site.py \
  --dist dist \
  --domain https://<project-domain> \
  --min-score 90
```

Useful optional flags:
- `--skip-prefix /blog/,/docs/`: skip archived/non-commercial sections if out of current scope (report explicitly if used).
- `--legal-prefix /legal/,/privacy/,/consent/,/offer/,/requisites/`: automatically passes `--genre legal` to `humanizer-ru` on legal pages.
- `--ban-words "под ключ,админка,лучший,№1"`: project-specific forbidden vitrine phrases from `04-tov-compliance-guardrails.md`.
- `--max-h1-chars 75`: catch verbose H1s before visual QA.

### Acceptance Criteria (Gate B)
- **`humanizer-ru` hard bans:** `0` across 100% of audited pages (zero tolerance).
- **`humanizer-ru` purity score:** Average `>= 90/100`; investigate and tighten every commercial landing page `< 90/100`.
- **`ru-text` (Ильяхов) stop-words:** `0` bureaucratic determiners (`данный/данная/данное`: note: the script avoids false positives on literal IT nouns like `база данных` / `обработка данных` / `персональные данные`), `0` dead clichés (`индивидуальный подход`, `высокое качество`, `широкий спектр`, `динамично развивающаяся`), `0` forbidden vitrine words (`под ключ`, `админка`, `Wordstat` on commercial pages).
- **Typography:** `0` em-dashes `—` in rendered copy.
- **HTML & SEO integrity:** `1` H1 per page, unique `<title>` and `<meta name="description">`, `title != h1`, `0` heading level skips, `0` broken local `#anchor` links, `0` missing SVG `<use href="#...">` targets, `0` internal `rel="nofollow"`.

---

## Gate C: 2-Engine Playwright Visual & DOM Geometry QA (Phase 5, Post-Build)

Build passing + `overflow = 0` is NEVER enough. Real CSS specificity bugs, 8-line mobile H1s, and placeholder photo captions pass simple build checks and ruin live pages.

Serve the built `dist/` locally (e.g., `npx astro preview` or `python3 -m http.server`) and run Playwright across **TWO engines**:
1. **Chromium:** `1440x900` (desktop) and `1024x768` (small laptop).
2. **WebKit (Safari/iPhone):** `393x852` with `isMobile: true` (and `CHROME_PATH` pointing to Playwright's Chromium if running Lighthouse, never launching the user's personal Chrome).

### Mandatory DOM Geometry Assertions (Every Audited Page)
1. **Horizontal overflow:** `document.documentElement.scrollWidth <= window.innerWidth + 1`.
2. **Above-the-fold H1 & CTA:**
   - `H1` rendered line count `<= 4` lines (`Math.round(rect.height / lineHeight) <= 4`) on desktop `1440x900` and `<= 5` lines on `393x852`.
   - Primary hero CTA bottom (`ctaRect.bottom`) visible within first viewport (`<= 900px` desktop, `<= 852px` iPhone) or immediately reachable without giant text walls.
3. **Cramped `border-top` Spacing Check (Catches CSS Specificity Bugs!):**
   Find all visible elements with `borderTopWidth >= 1px` and non-transparent border color that contain text: verify `paddingTop >= 8px` (catches rules like `#page p { margin: 0 }` overriding component utility padding and gluing text onto horizontal divider lines!).
4. **Media & SVG Integrity:**
   - Every visible `<img>`: `complete === true && naturalWidth > 0`.
   - Every `<use href="#id">`: target `#id` exists in DOM.
   - Zero placeholder captions ("Постановочное фото", "Lorem ipsum", "TODO").
5. **Runtime Cleanliness:** `0` uncaught `pageerror`, `0` console errors, `0` failed local asset requests (`status >= 400`).

### Visual Inspection (Mandatory)
Capture full-page or above-the-fold screenshots of key changed pages (home, flagship service, pricing/shop, mobile iPhone hero) into `/tmp/qa-shots/` and **inspect them visually with `read_file`** before signing off. Delete `/tmp/qa-shots/` when done.

---

## Gate D: Production Release Checklist (Only After Owner "Да" / "Выкатывай")

1. **Workspace hygiene:** If another agent has dirty changes in unrelated directories, commit ONLY your verified files cleanly (use clean worktree if needed; never touch unrelated apps).
2. **Multi-remote Git verification:** Check `git remote -v` and push to ALL configured remotes (e.g., `origin` GitHub AND `gitea`/GitLab mirror) and verify identical HEAD SHA on every remote.
3. **Deploy & Live HTTP Check:** Deploy via the project's documented script/pipeline, then curl key live URLs and confirm `HTTP 200` + expected new `H1`/`title` in live HTML.
4. **Search Engine Notification & Worklog:**
   - Verify IndexNow `<key>.txt` is live (`HTTP 200`) and submit changed URLs if configured.
   - Log SEO/copy changes in your team's SEO worklog or commit trailers if tracked.
5. **Cleanup:** Remove temporary test scripts, screenshots, and preview servers from `/tmp`.
