# FAQ placement preview (23 questions, 12 pages)

Source lines and research numbers removed. Wording otherwise as supplied.

## /data-governance (add to the existing 6 questions)

**What is the difference between data governance and data management?**
Data governance decides; data management does. Governance sets who makes decisions about data, what "good enough" quality means for each purpose, and how ownership is shared across domains. Management is the hands-on work that carries those decisions out, from integration and quality to cataloging in tools such as Informatica Cloud Data Governance and Catalog. Programs go off track when they start with the tools before the decisions are made.

**How do we start a governance program from scratch?**
Start with decisions, not tools. Most organizations already have governance scattered across risk, privacy, finance and IT, so first map those efforts and the business problems they need to solve. Then name who decides what, record those decisions in a charter and decision log, and hold a first working session with real issues on the agenda. Our five-day Discovery produces that first plan, and we configure Informatica Cloud Data Governance and Catalog once the decisions are clear.

**Won't a governance framework just add bureaucracy and slow teams down?**
Only if it becomes a separate layer of meetings and documents. Effective governance is embedded in the councils you already run, such as risk, privacy and architecture, and asks leaders to make a small number of real decisions. Automation keeps the load light: Informatica's data and AI governance capabilities add AI-assisted stewardship and automated policy enforcement, so teams keep their speed inside agreed guardrails.

## /data-quality (new FAQ section)

**Which data quality tool should we use?**
Choose the tool after you know what your data consumers need and what is causing your quality issues. Data quality management is becoming a standard feature of data platforms, and enterprise suites such as Informatica Cloud Data Quality now use AI agents to automate profiling, cleansing and monitoring. Pick based on where your data lives, how many sources you have and who will maintain the rules. As an Informatica Platinum partner, we implement Informatica and also work with platform-native options.

**How do you measure data quality?**
Measure quality as fitness for purpose, not as a single pass-or-fail score. Start from what each data consumer expects, then set thresholds on standard dimensions such as accuracy, completeness, consistency, timeliness, uniqueness and validity for your critical data elements. Track results on scorecards, for example in Informatica Cloud Data Quality, and assign an owner to fix the root cause when a check fails.

**How do you monitor data quality in a lakehouse?**
Combine rule-based checks with data observability, which tracks five signals: freshness, distribution, volume, schema and lineage. On Databricks, Unity Catalog data quality monitoring adds anomaly detection that evaluates each table's freshness and completeness, plus data profiling. Informatica Data Quality and Observability adds continuous profiling across sources beyond the lakehouse, and alerts route to the data owner, not just the engineering team.

## /metadata-management (new FAQ section)

**What is the difference between a semantic layer and an ontology?**
A semantic layer defines business terms and metrics once, with their joins, access rules and owners, so dashboards and AI assistants return the same answer. An ontology goes further: it models concepts, their hierarchies, relationships and constraints, which AI agents need for more complex reasoning. Most organizations should build the semantic layer first in one key domain, then extend it. A governed catalog such as Informatica Cloud Data Governance and Catalog supplies the machine-readable metadata both depend on.

**Can data lineage and the data catalog live in one tool?**
Yes. Lineage is often part of a data catalog, or comes from the metadata of your integration and ETL tools. Informatica Cloud Data Governance and Catalog brings the two together, automating end-to-end lineage across sources, transformations and reports alongside the catalog. Decide the scope and depth of lineage you need before choosing the tool.

**Do mid-sized companies need an enterprise catalog like Collibra or Alation?**
Not always. Start with the governance decisions and a small set of critical data, then size the tool to fit. Lower-cost routes include the catalog built into your data platform, such as Unity Catalog, which is now open source and free, or a consumption-priced catalog such as Informatica Cloud Data Governance and Catalog, where you pay only for what you use. We help you choose based on scale, regulation and the skills you have in-house.

**How is Microsoft Purview data governance priced?**
Purview Unified Catalog is pay-as-you-go with two meters: unique governed assets per day, such as a table linked to a data product or critical data element, and data governance processing units used by data health management runs. Scanning assets into the Purview Data Map can be free when certain billing conditions are met. If you are comparing options, Informatica Cloud Data Governance and Catalog also uses consumption-based pricing. Check each vendor's current price list before budgeting.

## /data-architecture-integration (new FAQ section)

**Can we version-control datasets with Git?**
Git is not built for large data files. Teams use Git-style tools made for data instead: lakeFS adds branches and commits over object storage, and DVC and Git LFS track large files. Table formats such as Delta Lake and Apache Iceberg also keep a version history, so you can audit changes, roll back or query a past state. Databricks recommends only 7 days of time travel unless retention is raised.

**Are "data products" real or just hype?**
They are real when they are built around a customer need, not just a dataset. A data product applies product management to data: a named owner, known consumers, documentation, quality targets and access rules, with examples ranging from analytics dashboards to fraud detection models. It is not plug-and-play, because it depends on solid data quality and management. Informatica Cloud Data Marketplace lets teams share data products through a governed marketplace with policy-based access.

**Do we need a data mesh?**
Rarely the whole thing. Data mesh rests on four principles: domain ownership, data as a product, a self-serve data platform and federated computational governance. Most organizations gain the most from adopting the first two, clear domain ownership and product thinking, without a full reorganization.

**Who owns cross-domain data in a medallion architecture?**
In a medallion architecture, bronze holds raw data, silver holds validated data and gold holds enriched, business-ready data. Source domains or the platform team usually own bronze and silver. Gold tables that combine domains need a named business owner, typically the team that defines the metric, with shared definitions governed centrally.

**Should business users build their own data models?**
Yes, within guardrails. A central team maintains certified core models and shared definitions, and a conceptual model gives business and IT a quick, common picture of the data. Business users build on top of that governed semantic foundation, so self-service does not create competing numbers or untrustworthy AI answers.

**Which datasets should have data contracts?**
Start with datasets that cross team boundaries or feed critical reports, regulatory filings or AI models. A data contract is the agreement between a data producer and its consumers, covering schema, quality rules, service levels and ownership, and the Open Data Contract Standard, a Linux Foundation project, gives a common format. The contract's quality rules can then be monitored automatically with a tool such as Informatica Cloud Data Quality.

## /ai-governance (new FAQ section)

**Does AI governance replace data governance?**
No, it builds on it. AI governance has to cover every stage of the AI lifecycle, including data collection and processing, and that stage depends on the ownership, quality and lineage your data governance already provides. Informatica's data and AI governance capabilities manage AI use cases, agents, risk assessments and mitigation plans in the same governed catalog as your data, so the two stay connected.

**Can we trust AI-built pipelines and reports?**
Only as far as the guardrails around them. AI writes code fast but does not understand business context, so treat AI-generated SQL and pipelines like any other code: governance standards, tests, lineage and a named person accountable before production. Tools such as Informatica's CLAIRE Copilot can generate integration pipelines from plain language, and they work best when grounded in governed definitions from your catalog.

**Would our AI governance hold up if a regulator asked for evidence?**
Only if you can show it, not just describe it. Start with an inventory of every AI system, assess each against the regulations that apply using a risk-based approach aligned to global standards, and keep the evidence: owners, risk assessments, mitigation plans and lineage for training data. Informatica's AI governance capabilities hold AI use cases, agents, risk assessments and mitigation plans in one governed catalog, with end-to-end lineage from Cloud Data Governance and Catalog.

## /master-data-management-mdm (new FAQ section)

**How should we organize master data management?**
Start from the business problems master data causes, such as duplicate customers or products, not from the software. MDM needs data governance, architecture and strategy behind it, then a platform matched to your implementation style: registry, consolidation, coexistence or centralized, with most organizations starting at registry or consolidation. Informatica Master Data Management & 360 Applications use AI agents for matching, flagging and enrichment, so your teams spend less time on manual stewardship.

## /data-privacy-and-compliance (new FAQ section)

**Can we meet data residency rules without duplicating our data platform?**
Often, yes. Treat residency as one part of a risk-based privacy program, alongside data access and control, rather than a reason to build a second platform. Keep storage regional where rules require it, but govern it centrally with one catalog and policy layer. Informatica's data access and privacy capabilities track which policies protect which assets across cloud platforms and push de-identification down to Databricks and Snowflake, protecting data where it lives.

## /training-and-enablement (new FAQ section)

**Which certifications should our data and AI governance team consider?**
Start with role-based learning: data literacy works best when data management ideas are broken down by persona, with clear outcomes for owners, stewards and consumers. For formal credentials, DAMA International's Certified Data Management Professional (CDMP) is widely recognized for data management, and the IAPP's Artificial Intelligence Governance Professional (AIGP) covers AI governance. Info-Tech Academy's Data & BI Certificate is another structured option, while hands-on program work builds the real skill.

## /managed-services (new FAQ section)

**Why do governance programs stall after go-live?**
Governance stalls when it runs as a project instead of part of how the organization operates. It lasts when it is embedded in existing councils, with a recurring meeting rhythm, a decision log and real decisions for leaders to make. A managed service keeps that rhythm going, along with stewardship, quality monitoring and catalog curation, using Informatica's AI-assisted stewardship to cut manual effort.

## /partners/databricks (new FAQ section)

**Should we use Unity Catalog or AWS Lake Formation?**
It depends on where your data is processed. Lake Formation governs AWS-native services, while Unity Catalog governs data and AI assets across Databricks on AWS, Azure and Google Cloud, and is now open source and interoperable with engines such as Spark and catalogs such as Apache Polaris. Because switching costs sit mainly in your access policies, anchor on the catalog that matches your main compute. Informatica works with Unity Catalog, including tag extraction and pushing de-identification down to Databricks, so enterprise governance extends into the lakehouse.

## /financial-services (add to the existing 5 questions)

**What does BCBS 239 require from our data?**
BCBS 239 is the Basel Committee's "Principles for effective risk data aggregation and risk reporting", published in January 2013 and applied to global systemically important banks since 1 January 2016, with supervisors encouraged to extend it to domestic ones. It expects strong governance, data architecture, accurate aggregation and timely reporting of risk data, and a January 2026 Committee newsletter noted banks still face implementation challenges. Lineage and quality evidence from Informatica Cloud Data Governance and Catalog and Cloud Data Quality helps show supervisors how each risk figure was produced.

## /government/data-management (add to the existing 7 questions)

**What does federal law require for agency data governance?**
The Foundations for Evidence-Based Policymaking Act of 2018 requires agencies to designate a Chief Data Officer. Agencies also run a Data Governance Body, which brings together officials such as the Chief Data Officer, Evaluation Officer and Statistical Official. We help agencies set up these roles and give them working processes, using Informatica's federal government data management capabilities to meet these mandates.
