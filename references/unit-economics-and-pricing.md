# Unit Economics, Pricing & Business-Model Diagnostic (MBA Workbook)

Use this workbook inside `01-market-economics-porter.md` and `03-offers-pricing-roadmap.md` to diagnose and fix the project's business model, not just its website copy.

## 1. Fact vs Hypothesis Discipline

Before calculating a single ratio, inspect real project files: tariff tables, offer configs (`*.json`/`*.ts`), CRM exports, billing/acquiring fees, analytics, and `CLAUDE.md`/`HANDOFF.md`.

| Tag | When to use | Example |
|---|---|---|
| `[ФАКТ]` | Verified in code, contract, bank/CRM export, or tax docs | `Цена лендинга: от 60 000 ₽ [ФАКТ: src/data/offers.ts]` |
| `[ГИПОТЕЗА: проверить у владельца]` | Any estimated CAC, churn, support hours, benchmark, or proposed new tariff/SLA | `Средняя нагрузка на поддержку тарифа "Старт": 2.5 ч/мес [ГИПОТЕЗА: проверить у владельца]` |

Never ship a financial model or website offer that blurs `[ФАКТ]` and `[ГИПОТЕЗА]`. Collect all `[ГИПОТЕЗА]` items into a short "Вопросы владельцу для подтверждения" block at the top of `01` so the owner can confirm or correct them in 5 minutes.

## 2. Per-Product Unit Economics & Margin-Killer Table

Build this table for EVERY tariff, service line, or SaaS tier. This immediately exposes which tiers feed the business and which tiers silently drain cash and team hours.

| Продукт / Тариф | ARPU / Чек (₽) | Прямая себестоимость COGS (₽ / ч) | Нагрузка поддержки (ч/мес × ставка) | Gross Margin (₽ и %) | CAC по каналам (₽) | Payback (мес) | Отток / Churn (% в мес) | LTV (₽) | LTV / CAC | Вердикт |
|---|---|---|---|---|---|---|---|---|---|---|
| Пример: Базовый | ... | ... | ... | ... | ... | ... | ... | ... | ... | Резать / Поднять чек |

### Diagnostic Red Flags in Unit Economics
- **Margin-Killer Tier:** Low check (e.g. 2 000–5 000 ₽/мес) + high human support/onboarding load = negative contribution margin once founder/engineer hours are priced at real market cost. Fix: raise floor price, automate onboarding, move human support to paid SLA tier, or retire the tier.
- **One-Off Treadmill:** Project revenue without a structured upsell into recurring MRR (SEO, support, hosting, SaaS, license renewal). Every new month starts at zero. Fix: design a mandatory post-launch transition offer inside the commercial ladder.
- **Hidden Acquiring & Tax Erosion:** Online acquiring (1.5–3.5 %), cash register (54-ФЗ), partner payouts, and tax regime differences eat 10–30 % of nominal margin if ignored.
- **Broken Payback:** `LTV / CAC < 3` or `Payback > 6–12 мес` for SMB B2B signals either wrong acquisition channel, weak conversion on site, or underpriced entry tier.

## 3. Founder & Team Capacity Math (80/20 Pareto)

Small studios, SaaS teams, and B2B services fail more often from **capacity starvation** than from lack of ideas.

Calculate explicitly:
1. **Available production hours / month** (team headcount × realistic billable hours, accounting for family/recovery limits and non-billable sales/admin overhead: typically 100–130 billable hrs per person, NOT 168).
2. **Revenue per production hour** for every product line (`Net Margin ₽ / Actual Hours Spent`).
3. **80/20 Split Decision:**
   - **Cash Cow / Fast Cash (e.g., 60–70 % capacity):** shortest sales cycle, proven conversion, highest ₽/hour today.
   - **Long-Term Asset / SaaS / Retainer (e.g., 30–40 % capacity):** recurring MRR compounding over 12–24 months.
4. **Explicit Stop-Doing List:** Name the services, cheap custom requests, or weak industries the team will STOP selling or demote to self-serve / referral.

## 4. RF Tax, Billing & Procurement Reality (Mandatory for RF Projects)

Check and document every item below in `01` and mirror its wording in `04-tov-compliance-guardrails.md`:
- **Legal entity & tax regime:** ИП УСН (без НДС по п. 1 ст. 145 НК РФ vs НДС 5 % / 7 % при превышении порога) vs ООО ОСНО (НДС 22 %).
  - **Pricing implication for B2B buyers on ОСНО:** Show the real math! If your price is without VAT, an ОСНО buyer cannot deduct input VAT, so explain why your total price stays lower or transparently state "без НДС" on every price page so procurement is never blindsided at contract signing.
- **Payment rails:** Безнал по счёту (ЭДО: Диадок/СБИС или бумага), онлайн-эквайринг РФ (карты, СБП, T-Pay, SberPay) + автоматический чек 54-ФЗ.
- **State / Enterprise barriers:** 44-ФЗ, 223-ФЗ, Единый реестр российского ПО (Минцифры). If the product is NOT in the Registry, never promise госзакупки compliance; focus commercial sales on private sector / SMB / direct-contract segments without that barrier.

## 5. Pricing Ladder & Packaging Architecture

Restructure scattered services into a clear 4-step monetization ladder:

| Ступень | Роль в экономике | Формат и цена | Цель перехода |
|---|---|---|---|
| **1. Tripwire / Audit / Live Demo** | Снятие риска до договора | Бесплатно или фикс-чек (быстрый аудит / живой прототип / пилот) | Квалификация лида и показ компетенции за 24–72 ч |
| **2. Entry / Core Product** | Входной чек без демпинга | Чёткий скоуп, сроки, прозрачный "от X ₽", без скрытых работ | Окупаемость CAC с первой сделки |
| **3. Flagship / Custom Package** | Главная маржа (якорь прайса) | Пакет под ключ бизнеса (интеграции, защита, миграция, SLA) | Поднятие среднего чека в 1.5–3 раза |
| **4. Recurring MRR (Retainer / SaaS)** | Предсказуемый cash flow и LTV | Ежемесячная подписка: SEO, поддержка, мониторинг, SLA, лицензия | Рост LTV и защита от кассовых разрывов |

Rules for pricing presentation:
- Anchor with 3 visible tiers (Base / Recommended Core / Flagship) where the middle tier has the best value-to-margin ratio.
- Decouple expensive custom integrations (1С, ERP, legacy migration, 24/7 SLA) as explicit paid add-ons instead of burying them inside a flat base price.

## 6. 3-Year TCO Battlecards vs Competitors

Do not write vague "мы лучше конкурентов" bullets. Build a concrete **36-month Total Cost of Ownership (TCO)** comparison against the 3–4 real alternatives the buyer actually considers (e.g., DIY/constructors, cheap discounters, big agencies, in-house hire):

| Критерий (горизонт 36 мес) | Наш проект | Конкурент А (дискаунтер / конструктор) | Конкурент Б (крупное агентство / коробка) | Свой сотрудник in-house |
|---|---|---|---|---|
| Старт / внедрение (Год 1) | ... | ... | ... | ... |
| Лицензии / подписки / ФОТ (3 года) | ... | ... | ... | ... |
| Скрытые расходы (доработки, простои, комиссии, налоги) | ... | ... | ... | ... |
| **Итого TCO за 36 мес** | **...** | **...** | **...** | **...** |
| Где мы реально проигрываем (честно) | ... | ... | ... | ... |
| Контр-аргумент для продаж | ... | ... | ... | ... |

Always include the row **"Где мы реально проигрываем"**: honest boundaries build executive trust and prevent sales from taking toxic unprofitable clients.

## 7. Portfolio Prioritization: 3 Echelons (Kill / Fix / Scale)

Classify every product, vertical, or landing cluster into 3 echelons:
- **Echelon 1 (Scale: 70 %+ focus):** High margin, fast decision cycle, strong proof/cases, clear search demand. Gets priority rewrite in Wave 1B, prime navigation placement, and paid/SEO investment.
- **Echelon 2 (Fix / Selective Upsell):** Viable check, needs sharper offer/packaging or better proof before scaling. Rewritten in Wave 2.
- **Echelon 3 (Freeze / Demote / Kill):** Low margin, long dead cycles, high regulatory barrier (e.g. 44-ФЗ without Registry), or zero demand. Remove from hero/top nav, stop spending hours, keep only low-maintenance SEO capture if already ranking or redirect/decommission.
