# MBA Deliverables Specification (`00`–`05` + `audit-clusters/`)

Store all strategy documents in `docs/mba-strategy-<YYYY-MM>/` inside the project repository. Follow these exact filenames and heading conventions so `scripts/build_portal.py` automatically renders tabs, accordions, copy buttons, `[ГИПОТЕЗА]` badges, and interactive roadmap checkboxes.

## File Set & Structure

### 1. `01-market-economics-porter.md`
Required `##` sections:
1. `## 1. Executive Summary и главные сдвиги рынка`: 3–5 numbered shifts (`1. **Заголовок.** Суть и влияние на чек/спрос`) + concise table of open `[ГИПОТЕЗА]` items for owner confirmation.
2. `## 2. PESTEL-анализ рынка`: Political/Regulatory, Economic (rates, inflation, tax reform), Social/Behavioral, Technological (AI/GEO/automation), Environmental/Infra, Legal (152-ФЗ, 38-ФЗ, 54-ФЗ, отраслевые нормы).
3. `## 3. Юнит-экономика, маржа и диагностика утечек`: Full unit-economics table from `references/unit-economics-and-pricing.md` (ARPU, COGS, support load, Gross/Contribution Margin, CAC, Payback, Churn, LTV, LTV/CAC) + diagnosis of margin-killers + RF tax/billing reality.
4. `## 4. Пять сил Портера и Competitive Battlecards (TCO за 3 года)`: Porter's 5 Forces table + 36-month TCO Battlecard table vs real buyer alternatives, including honest weaknesses.
5. `## 5. Архитектура бренда, Capacity 80/20 и приоритизация портфеля`: Brand architecture (how contours/products coexist without confusing buyers), founder/team capacity math, Echelons 1/2/3 (Scale/Fix/Kill), and a single `> Positioning Statement` blockquote.

### 2. `02-icp-jtbd-cjm-objections.md`
Required `##` sections:
1. `## 1. Полная карта страниц сайта -> Сегменты ЦА`: Table mapping 100% of existing/planned site URLs to persona IDs (`P1..Pn`), funnel stage, and primary conversion action.
2. `## 2. Детальные портреты ЦА (ICP + JTBD + CJM)`: Each persona as a `### P1. <Название роли / сегмента>` block (automatically turned into collapsible accordions by `build_portal.py`). EVERY persona MUST fill all 8 slots:
   - **Кто ЛПР и кто ЛВПР** (должность, масштаб бизнеса/оборота, команда, бюджет, URL-вход на сайте)
   - **JTBD (Functional / Emotional / Social)**: на какую "работу" нанимают продукт
   - **Триггер найма (Hiring Trigger)**: конкретное событие, после которого идут искать решение сегодня
   - **Триггер увольнения старого решения (Firing Trigger)**: почему уходят от текущего подрядчика / статуса-кво
   - **Главные боли в деньгах и рисках** (без техжаргона: простой, слив бюджета, штрафы, потеря заявок, ФОТ)
   - **Критерии выбора и артефакты доверия (Proof)**: что должно быть на экране, чтобы поверил (демо, расчёт, договор, кейс, SLA)
   - **CJM (Осведомлённость -> Сравнение -> Решение -> Внедрение -> Удержание)**: точка трения на каждом шаге и как сайт её снимает
   - **Стоп-факторы (почему закроет вкладку за 5 секунд)**
3. `## 3. Матрица острых возражений и готовые ответы`: 6–10 sharpest real buyer objections as `### В1. "<Цитата возражения>"` blocks: underlying fear, exact factual answer (verified against `01` and `04`), proof link/artifact to place next to CTA.

### 3. `03-offers-pricing-roadmap.md`
Required `##` sections:
1. `## 1. Ценовая лестница и упаковка тарифов`: 4-step monetization ladder (Tripwire -> Entry -> Flagship -> Recurring MRR) with explicit add-on decoupling and VAT/no-VAT disclosure.
2. `## 2. Готовые бизнес-офферы по разделам сайта`: Each key page/section as a `### O1. <URL и название раздела>` block containing ready-to-paste copy:
   - `H1` (<= 75 chars, <= 3–4 lines on desktop/mobile, contains commercial intent)
   - Лид / подзаголовок (1–2 предложения на языке денег/результата владельца)
   - 3–4 буллита фактов и артефактов доказательства
   - Прайс / условия входа + честная рамка "что отдельно"
   - Первичный и вторичный CTA (конкретное действие, не просто "Отправить")
   - Target `title` and `description` (distinct from `H1`!)
3. `## 3. Словарь чистки жаргона ("Было -> Стало")`: Pipe table with 3 columns: `Раздел / Место`, `Было (жаргон / вода / риск)`, `Стало (язык денег и фактов)`.
4. `## 4. Карта URL и анти-каннибализация`: Which URL owns which commercial intent, where canonical/internal links point, single source of truth for prices (`offers.json` / config).
5. `## 5. Дорожная карта P0 -> Волна 1A -> Волна 1B -> Волна 2 и KPI`: Markdown checkboxes (`- [ ] ...`) grouped by wave (`### P0`, `### Волна 1A`, `### Волна 1B`, `### Волна 2`) so `build_portal.py` renders an interactive `localStorage` progress tracker, followed by a KPI table (baseline -> 30/90-day target, metric owner, measurement tool).

### 4. `04-tov-compliance-guardrails.md`
Required `##` sections:
1. `## 1. Tone of Voice и редакционные принципы`: Pipe table (`Принцип`, `Пишем так`, `Запрещено писать так`), voice rules for commercial pages vs legal/support/B2B enterprise.
2. `## 2. Юридический и налоговый стоп-лист РФ`: Exact rules for:
   - Tax/VAT phrasing (ИП УСН "без НДС" vs ООО ОСНО НДС 22 %)
   - 38-ФЗ «О рекламе» (banned superlatives: "лучший", "№1", "самый быстрый", "гарантируем топ-1/продажи" without documented proof)
   - 152-ФЗ (ПДн, локализация в РФ, согласие на обработку, оператор ПДн)
   - 54-ФЗ (онлайн-касса, эквайринг, чеки)
   - ст. 437 ГК РФ (оговорка "не является публичной офертой", где это требуется)
   - Отраслевые/закупочные барьеры (44-ФЗ, 223-ФЗ, Реестр ПО, лицензии)
3. `## 3. Конфиденциальность, NDA и кейсы`: Which clients can be named, which must stay anonymized, what numbers can/cannot be published.
4. `## 4. Чёрный список слов и штампов`: Pipe table (`Запрещено`, `Почему`, `Чем заменить`): "под ключ", "админка", "индивидуальный подход", "высокое качество", "широкий спектр", "данный/является/осуществлять", длинное тире `—`, инженерный жаргон на витрине ("15 из 15 автотестов", "Lighthouse 100", мелкие счётчики портфолио вроде "(11)").

### 5. `05-full-site-copy-audit.md` (+ `audit-clusters/*.md`)
Required `##` sections:
1. `## 1. Сводка аудита всех страниц сайта`: Total pages audited, average CRO/copy score (0–10), table of clusters (`Кластер`, `Страниц`, `Средний балл`, `Главные дефекты`, `Волна исправления`).
2. `## 2. Топ критических дефектов CRO, доверия и комплаенса`: Numbered P0/P1 defects found on the live site (with exact URL and file path).
3. `## 3. Разбор по кластерам`: For sites <= 20 pages, put page-by-page tables right here. For sites > 20 pages, run parallel read-only subagents to create `audit-clusters/cluster-01-*.md` ... `cluster-0N-*.md` (each page gets URL, file path, score 0–10, exact "Было -> Стало" defects, SEO risks) and summarize them in `05`. `build_portal.py` automatically embeds `audit-clusters/*.md` inside collapsible cards!

### 6. `00-AUDIT-REPORT.md` (Phase 2: Independent Adversarial Audit)
Produced by a **fresh read-only subagent** that did NOT author `01`–`05`.

#### Prompt Template for the Adversarial Auditor Subagent
Give the fresh subagent ONLY the paths to `01`–`05` + repository source paths (pricing configs, `CLAUDE.md`, `HANDOFF.md`, key templates) and instruct:
> "Ты независимый жёсткий аудитор MBA-стратегии и юридического комплаенса РФ. Ты НЕ писал эти документы и не обязан их защищать. Проверь `01`–`05` против реального кода репозитория, прайс-конфигов, налогового статуса, NDA-правил и законов РФ (152-ФЗ, 38-ФЗ, 54-ФЗ, НК РФ, ГК РФ).
> Найди все:
> 1. **P0-блокеры**: выдуманные цены/SLA/метрики без пометки `[ГИПОТЕЗА]`, расхождения цен с кодом, неверный статус НДС/налогов/Реестра ПО, утечки NDA, юридически опасные обещания/суперлативы, сломанные URL или противоречия между документами `01`–`05`.
> 2. **P1-пробелы**: слабые или поверхностные портреты ЦА (нет JTBD/триггеров/CJM), забытые страницы сайта в карте URL, канцелярит/штампы/длинные тире `—`, отсутствие 3-летнего TCO или слабый расчёт юнит-экономики.
> Верни структурированный реестр с точными цитатами, ссылкой на файл-первоисточник и конкретной правкой. Ничего не сглаживай."

Record findings in `00-AUDIT-REPORT.md` with columns: `ID`, `Приоритет (P0/P1)`, `Документ`, `Дефект и источник правды`, `Статус (FIXED / OPEN)`. Re-run verification until `0 P0` remain, and update the top status banner to `PASS (0 P0)`.
