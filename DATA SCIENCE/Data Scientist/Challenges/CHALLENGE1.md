# DS101 V2.0 — Level 1 Gateway Challenge

## Mnandi Foods Profit Intelligence System (MFPIS)

**Pathway:** Data Scientist  
**Level:** 1 — Data Science Foundations  
**Challenge type:** Independent level advancement assessment  
**Next level:** DS201 — Statistics & Exploratory Data Analysis  
**Status:** Approved scenario specification; dataset generation, protected examination delivery and progression enforcement are separate implementation work.

## 1. Business background

Mnandi Foods is a fictional local food e-commerce store selling groceries, fresh produce, beverages and other food products. Customers order online and receive deliveries at home.

Sales are growing, but management has noticed that profitability is declining. The company wants to maximise profit and minimise avoidable losses without sacrificing customer service or food safety.

The following fictional figures illustrate the problem; they are not the assessment dataset.

| Month | Revenue (R) | Total expenses (R) | Profit (R) |
|---|---:|---:|---:|
| January | 80,000 | 60,000 | 20,000 |
| February | 95,000 | 77,000 | 18,000 |
| March | 110,000 | 95,000 | 15,000 |
| April | 125,000 | 116,000 | 9,000 |
| May | 140,000 | 135,000 | 5,000 |
| June | 160,000 | 158,000 | 2,000 |

Revenue doubles while profit falls by 90%. Management suspects five challenges: food spoilage, stock shortages, expensive deliveries, ineffective pricing and uncertain demand. These are hypotheses to investigate, not established causes.

## 2. Your appointment

You are a junior Data Scientist at Mnandi Foods. Build a reproducible analytical system to discover which products, decisions and operating conditions are associated with avoidable losses. Recommend feasible improvements and quantify their trade-offs.

Management has not identified the main driver of declining profit. You must discover what the evidence supports, state what cannot be established and avoid treating association as causation.

This is a foundations challenge. Advanced machine learning is not required and must not replace the scientific, SQL, algorithmic, mathematical and probability methods assessed here.

## 3. Proposed synthetic data contract

The future protected dataset generator will provide personalised synthetic records with equivalent difficulty. No real customers or business records are used. The following proposed schemas describe the required data, not files that already exist.

| File | Grain and essential fields |
|---|---|
| customers.csv | One customer; customer_id (PK), synthetic region |
| products.csv | One product; product_id (PK), category, list_price, standard_unit_cost, shelf_life_days |
| orders.csv | One order; order_id (PK), customer_id (FK), order_timestamp, status, delivery_fee |
| order_items.csv | One order line; order_item_id (PK), order_id (FK), product_id (FK), quantity, actual_unit_price, unit_cost_at_sale, discount_amount |
| inventory.csv | One stock-batch snapshot; snapshot_id (PK), product_id (FK), batch_id, snapshot_date, available_quantity, expiry_date |
| suppliers.csv | One supplier; supplier_id (PK), supplier_name (synthetic) |
| stock_receipts.csv | One received batch; receipt_id (PK), supplier_id (FK), product_id (FK), batch_id, quantity, unit_cost, ordered_at, promised_at, received_at, expiry_date |
| deliveries.csv | One delivery attempt; delivery_id (PK), order_id (FK), distance_km, delivery_cost, promised_at, completed_at, status |
| wastage.csv | One wastage event; waste_id (PK), product_id (FK), batch_id, waste_timestamp, quantity, unit_cost, reason |
| promotions.csv | One product promotion; promotion_id (PK), product_id (FK), starts_at, ends_at, discount_rate |

PK means primary key; FK means foreign key. Batch identifiers link stock, receipts and waste at the correct grain. Define a canonical batch key if batch IDs repeat by product. Preserve distinct delivery attempts; aggregate them before joining to order lines.

Expect intentional missing values, duplicates, inconsistent categories, invalid timestamps and conflicting observations. Keep raw data unchanged, log transformations and reconcile raw, accepted and rejected records. Do not assume every apparent duplicate is a duplicate business event.

## 4. Accounting and analytical conventions

Use rand (R), explicit reporting periods and consistent units.

- Net product revenue = quantity × actual unit price, less any discount not already included in the actual price. Define the discount amount as a line-level amount and avoid double subtraction. Count only eligible completed sales and document cancelled/refunded-order treatment.
- Cost of goods sold (COGS) = cost of units sold, using the recorded cost at sale or a justified inventory valuation method. Unsold inventory is not automatically an expense.
- Waste loss = discarded quantity × recorded unit cost, net of any explicitly provided recovery. Never deduct the same units as both sold and wasted.
- Delivery contribution = eligible delivery fees minus delivery costs, counting each fee once and each genuine attempt cost once.
- Operating contribution = net product revenue + delivery fees − COGS − waste loss − delivery costs. Net profit additionally subtracts overheads and other expenses. If overheads are not supplied, report contribution and sensitivity to stated hypothetical overheads, not measured net profit.
- Observed sales are not necessarily total demand when stock is unavailable. Missed sales and lost profit must be explicitly labelled estimates or scenarios, not observed facts. Expiry and stock movements require reconciliation.
- Pricing, demand and supplier assumptions must be justified. Respect storage, shelf-life, supplier capacity, budget and service constraints. Never recommend selling expired or unsafe products.

### Illustrative inventory decision

Suppose fresh produce costs R25 per unit, sells for R40 and has no salvage value after expiry. Buy 120 units; demand is 90 units; fixed costs are R300. Sold units = 90; waste = 30; revenue = R3,600; purchase cost = R3,000; model profit = R300. This single-period example assumes all unsold units expire, so purchase cost equals sold-unit cost plus waste cost. Do not subtract waste again. Demand is held fixed for illustration; investigate the limitations of that assumption.

## 5. Assessment structure

| Section | Assessment | Marks | Suggested time |
|---|---|---:|---|
| A | Theory | 15 | 60 minutes |
| B | Practical laboratory assessment | 20 | 2 hours |
| C | Independent industry project | 40 | Within the proposed 7-day project window |
| D | Technical defence | 15 | 20 minutes |
| E | Live coding | 10 | 30 minutes |
| | Total | 100 | |

The following is the public assessment blueprint and illustrative question set, not a secret live examination or official answer key. Use protected, independently generated variants for actual assessed attempts.

### Section A — Theory (15 marks)

1. Scientific problem framing (3): Mnandi Foods observes higher waste among discounted products. Classify the investigation, explain why the association is not causal proof, and name one plausible confounding variable.
2. SQL (2): an order has six item lines and four delivery attempts. Calculate the number of matching rows from a direct join on order_id and explain how to prevent duplicated totals.
3. Algorithms (2): compare linear search and repeated set membership for a large collection of product IDs, including construction cost and memory.
4. Linear algebra (3): three baskets contain quantities [[2,1],[1,3],[4,2]] of two food products. Unit prices are [40,25]. Calculate the matrix-vector product and interpret its units.
5. Calculus (2): for hypothetical processing cost C(x)=500+20x+0.1x², find the marginal cost at 50 orders and interpret it.
6. Probability (3): of 100 eligible supplier batches, 60 arrived late; 15 of those late batches contained spoiled products. Calculate P(spoilage | late) and give two limitations of using it to predict future outcomes.

### Section B — Practical laboratories (20 marks)

Each task is worth 5 marks. Use independently supplied synthetic inputs and reviewer cases. Public examples are not secret tests.

1. **SQL extraction and reconciliation:** return one row per completed order, with net item revenue, COGS, delivery fees, total attempt costs and contribution before waste/overheads. Pre-aggregate child tables with CTEs; reconcile counts and totals; handle missing values without silently treating unknown costs as zero.
2. **Algorithms:** implement order-item ID deduplication preserving first-seen order; flag conflicting repeated IDs for review. Benchmark against repeated list scanning, measure construction and lookup costs, verify outputs and explain memory trade-offs.
3. **Linear algebra:** construct a product feature matrix from comparable numerical observations (e.g. margin, waste and sales frequency). Centre columns; justify scaling; perform PCA with NumPy; interpret retained variance and reconstruction loss without claiming principal components establish causal drivers.
4. **Probability:** estimate the chance that demand exceeds stock under a declared binomial demand scenario. Implement a seeded Monte Carlo simulation, compare its estimate with the exact tail probability and explain the assumptions.

Per task: correctness (2), independent validation and edge cases (2), interpretation (1).

### Section C — Independent project (40 marks)

Develop the Mnandi Foods Profit Intelligence System. Work with all ten supplied tables where relevant and justify any exclusions.

| Component | Required evidence | Marks |
|---|---|---:|
| C1 Scientific investigation | At least three answerable questions, population, unit of analysis, definitions, baselines, success criteria and limitations | 5 |
| C2 SQL and data quality | Relational schema, validation and reconciliation, SELECT, WHERE, GROUP BY, CASE WHEN, joins, CTEs and window functions; preserve raw records | 8 |
| C3 Python and algorithms | Reusable functions using Pandas, NumPy and suitable data structures; compare loop and vectorised calculation; benchmark and test independently | 5 |
| C4 Applied linear algebra | Product/basket vectors, dot products and matrix operations for revenue or contribution; scaling and PCA with meaningful interpretation | 6 |
| C5 Applied calculus | Derive and optimise a stated price-demand or resource-allocation model; check boundaries, feasibility and integer stock choices; distinguish assumptions from evidence | 6 |
| C6 Applied probability | Simple and conditional probabilities, independence, expected profit and downside risk, theoretical versus empirical distributions and seeded Monte Carlo comparisons | 6 |
| C7 Scientific communication | Five evidence-supported findings, useful plots, prioritised recommendations, limitations and three future research questions | 4 |

The investigation should evaluate product-level contribution, spoilage, stockout risk, supplier reliability, delivery economics and promotions. Compare alternative inventory and pricing decisions under realistic constraints. Do not assume a single product, department or cost category is the main cause before investigation.

### Section D — Technical defence (15 marks)

| Criterion | Marks |
|---|---:|
| Scientific reasoning and causal limitations | 3 |
| SQL grain, accounting reconciliation and integrity | 3 |
| Algorithm selection and computational trade-offs | 2 |
| Mathematical reasoning, derivations and optimisation | 3 |
| Probability, uncertainty and assumptions | 2 |
| Interpretation and recommendations | 2 |

The assessor selects questions about the submitted work, requests reproduction of calculations and verifies independent understanding. Record the evidence for each score.

### Section E — Live coding (10 marks)

The assessor selects an unseen modification of the learner's own implementation. Illustrative examples: add a new food category without hard-coding, handle a missing expiry date, reduce warehouse capacity, change demand probability, reconcile a newly introduced one-to-many delivery relationship.

| Criterion | Marks |
|---|---:|
| Understanding the change | 2 |
| Correct implementation | 4 |
| Testing and validation | 2 |
| Explanation | 2 |

## 6. Submission

Submit one GitHub repository, with synthetic data only and enough instructions for an independent reviewer to reproduce the results.

```text
Mnandi-Foods-Profit-Intelligence/
├── README.md
├── data/
│   ├── raw/
│   └── processed/
├── sql/
│   ├── schema.sql
│   └── analysis.sql
├── src/
│   ├── validation.py
│   ├── algorithms.py
│   ├── mathematics.py
│   └── probability.py
├── notebooks/
│   └── investigation.ipynb
├── tests/
├── report/
│   └── findings.md
└── requirements.txt
```

Include dataset version and provenance, seeds, raw-to-processed audit trail, exact execution commands, dependency versions, outputs, plots, assumptions and limitations. The assessor must be able to reproduce the results and verify a novel input. Browser tests are advisory, not official grades.

## 7. Qualification rules

Complete Common Data Foundations, all six DS101 module assessments and all 36 independently verified laboratories before qualifying for the final gateway.

To pass, achieve at least 75/100 overall AND at least 60% in each section: A >=9/15; B >=12/20; C >=24/40; D >=9/15; E >=6/10. All official marks require independent assessment. Failure requires targeted corrective learning and a new verified attempt; retain previous submissions and grades.

Only a verified gateway pass and verified prerequisites qualify the learner for DS201. This document does not itself implement or unlock DS201.

## 8. Implementation boundary

The scenario replaces the previous BIH Technical Project Data Investigation. The assessment weights, pass threshold and independent competency requirements are retained. This commit records the challenge and proposed data contract, not a generated dataset, protected exam interface, grader dashboard or production release. Subsequent V2.0 implementation must generate synthetic variants, protect assessment snapshots and official marks, preserve existing learner records, and verify progression and security before deployment.
