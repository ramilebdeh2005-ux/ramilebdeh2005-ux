<picture><source media="(max-width: 700px)" srcset="assets/hero-m.svg"><img src="assets/hero.svg" width="100%" alt="Rami Abu Lebdeh. Data Science and Artificial Intelligence, Amman, Jordan. I build agentic AI and multi-agent systems, Arabic language models, retrieval with verified answers, and data intelligence."></picture>

<p align="center">
<a href="#projects"><img src="assets/b-projects.svg" width="155" alt="Projects"></a>
<a href="#tools"><img src="assets/b-tools.svg" width="155" alt="Tools"></a>
<a href="#background"><img src="assets/b-background.svg" width="155" alt="Experience"></a>
<a href="#contact"><img src="assets/b-contact.svg" width="155" alt="Contact"></a>
</p>

I design and build complete AI systems: the agents and models, the retrieval, and the backend, database, automation and interface around them. They share one rule: **an answer comes with its evidence, and important decisions stay with people.**

<a id="projects"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-map-m.svg"><img src="assets/s-map.svg" width="100%" alt="Project map. Eight systems. Pick one to jump to it."></picture></h2>

<p align="center">
<a href="#linguaforge"><picture><source media="(max-width: 700px)" srcset="assets/go-linguaforge-m.svg"><img src="assets/go-linguaforge.svg" width="49%" alt="LINGUAFORGE X: Arabic NLP, MLOps, document AI"></picture></a>
<a href="#apex"><picture><source media="(max-width: 700px)" srcset="assets/go-apex-m.svg"><img src="assets/go-apex.svg" width="49%" alt="APEX: multi-agent decision intelligence"></picture></a>
<a href="#darb"><picture><source media="(max-width: 700px)" srcset="assets/go-darb-m.svg"><img src="assets/go-darb.svg" width="49%" alt="DARB: AI data investigation"></picture></a>
<a href="#shifaa"><picture><source media="(max-width: 700px)" srcset="assets/go-shifaa-m.svg"><img src="assets/go-shifaa.svg" width="49%" alt="SHIFAA: WhatsApp agent for clinics"></picture></a>
<a href="#enterpriseflow"><picture><source media="(max-width: 700px)" srcset="assets/go-enterpriseflow-m.svg"><img src="assets/go-enterpriseflow.svg" width="49%" alt="EnterpriseFlow AI: sales, stock and finance platform"></picture></a>
<a href="#talentflow"><picture><source media="(max-width: 700px)" srcset="assets/go-talentflow-m.svg"><img src="assets/go-talentflow.svg" width="49%" alt="TalentFlow AI: hiring and HR automation"></picture></a>
<a href="#assistant"><picture><source media="(max-width: 700px)" srcset="assets/go-assistant-m.svg"><img src="assets/go-assistant.svg" width="49%" alt="Knowledge Assistant: RAG with cited sources"></picture></a>
<a href="#bellabeat"><picture><source media="(max-width: 700px)" srcset="assets/go-bellabeat-m.svg"><img src="assets/go-bellabeat.svg" width="49%" alt="Bellabeat: data analysis and BI"></picture></a>
</p>

<br>

<a id="flagship"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-flagship-m.svg"><img src="assets/s-flagship.svg" width="100%" alt="Flagship AI systems. The deepest engineering: agents, language models, retrieval and verification."></picture></h2>

<a id="linguaforge"></a>

<picture><source media="(max-width: 700px)" srcset="assets/linguaforge-m.svg"><img src="assets/linguaforge.svg" width="100%" alt="LINGUAFORGE X: Arabic AI, from dataset to cited answer. 331 automated tests, 50 model versions, 5 Arabic NLP tools."></picture>

**The problem.** Arabic NLP work is usually scattered: a notebook for training, a script for evaluation, and a demo that cannot say which model or data produced its answer.

**What I built.** One local platform for the whole path. Datasets are versioned, training runs through a queue, every model is registered with checksums, and documents are answered by quoting them, page included.

<details>
<summary><b>What is inside</b></summary>
<br>

| Area | What it does |
|---|---|
| **Arabic NLP** | Sentiment, named entities, dialects, semantic search and a tokenizer explorer |
| **Models from scratch** | An Arabic Transformer encoder and a 3.3-million-parameter language model, trained on Arabic Wikipedia |
| **Document intelligence** | Reads PDF, DOCX, TXT and Markdown; retrieves by characters, by meaning, or both; quotes the source sentence and opens its page |
| **MLOps** | Checksummed model registry, promotion gates, dataset versions, monitoring, and backup with a tested restore |
| **Benchmarks** | Models compared with 95% confidence intervals, on test data the training code cannot read |
| **Interface** | Arabic (RTL) and English, light and dark, accessibility-checked on desktop and mobile |

</details>

<details>
<summary><b>How an answer is made</b></summary>
<br>

```mermaid
flowchart LR
  A[Your files] --> B[(Rebuilt text, exact positions)]
  Q[Question] --> C[Search by characters and meaning]
  B --> C --> D{Enough evidence?}
  D -- yes --> E[Copy the sentence, check it against the page]
  E --> F[Answer, quote, page]
  D -- no --> G[Not found]
```

**Two problems worth the effort.** PDF libraries return Arabic in the wrong order, so the extractor rebuilds every line from character positions. And generated text can invent facts, so an answer here is a copied sentence, compared with the stored page before it is shown.

</details>

<details>
<summary><b>See it running</b></summary>
<br>

<img src="assets/linguaforge-ask.webp" width="100%" alt="An Arabic question answered with a sentence quoted from page 3 of a PDF.">

<sub>A question in Arabic, answered with a quote and its page.</sub>

<img src="assets/linguaforge-viewer.webp" width="100%" alt="The document viewer with the quoted sentence highlighted.">

<sub>Every citation opens the document at the exact sentence.</sub>

<img src="assets/linguaforge-names.webp" width="49%" alt="A person, a place and an organization marked in Arabic text."> <img src="assets/linguaforge-benchmarks.webp" width="49%" alt="Model benchmarks with confidence intervals.">

<sub>Named entities in Arabic text, and model benchmarks with confidence intervals.</sub>

</details>

<br>

<a id="apex"></a>

<picture><source media="(max-width: 700px)" srcset="assets/apex-m.svg"><img src="assets/apex.svg" width="100%" alt="APEX, Autonomous Process and Enterprise X-Framework: ten specialized AI units study one decision, verify the claims, and hand a person a traceable result. 4,327 backend tests, 20 of 20 requirements met."></picture>

**The problem.** Cross-functional decisions crawl through departments one at a time, while a general assistant offers a single unchecked story and cannot notice that its financial assumption contradicts its legal one.

**What we built.** A LangGraph state graph runs ten specialized units, retrieves precedent from organizational memory, verifies the claims, and escalates to a person whenever a governance threshold is crossed. Completed graduation project, built in a team of four.

<details>
<summary><b>The ten units</b></summary>
<br>

| Unit | Responsibility |
|---|---|
| **CEO** | Breaks the decision down and coordinates the council |
| **CFO** | Financial implications |
| **CMO** | Market and marketing |
| **CRO** | Revenue |
| **CLO** | Legal and compliance, with a veto |
| **CHRO** | Workforce and organization |
| **CTO** | Technical feasibility |
| **CDO** | Organizational memory: finds precedents before the analysis begins |
| **QA** | Checks claims and consistency |
| **BRD** | Board governance: rules decide when a person must approve |

</details>

<details>
<summary><b>Architecture and engineering</b></summary>
<br>

```mermaid
flowchart LR
  A[Decision request] --> B[CDO finds precedent]
  B --> C[Executive units analyse in parallel and negotiate]
  C --> D[QA verifies the claims]
  D --> E{Veto or threshold?}
  E -- no --> F[Decision dossier with a replayable trace]
  E -- yes --> G[Human approval] --> F
```

| Layer | Implementation |
|---|---|
| **Orchestration** | Deterministic state graph with parallel analysis and negotiation |
| **Memory** | Precedent retrieval on PostgreSQL and pgvector |
| **Verification** | Claims, evidence and consistency are checked before a decision is assembled |
| **Governance** | Escalation rules, human approval, role-based authority |
| **Auditability** | Every step is recorded and can be replayed |
| **Platform** | FastAPI, Next.js, and one interface over several model providers |

</details>

<br>

<a id="darb"></a>

<picture><source media="(max-width: 700px)" srcset="assets/darb-m.svg"><img src="assets/darb.svg" width="100%" alt="DARB: autonomous business intelligence. It plans, queries the data read-only, tests the causes and attaches the evidence."></picture>

**The problem.** Dashboards show *what* changed. Finding out *why* still takes an analyst, a query editor and hours of back-and-forth, and the answer rarely shows its evidence.

**What I built.** An investigation workflow that plans, queries the data read-only, tests candidate causes, and answers with the query and result behind every figure. It extends the open-source DB-GPT engine.

<details>
<summary><b>Architecture and engineering</b></summary>
<br>

```mermaid
flowchart LR
  A[Question or alert] --> B[Plan]
  B --> C[Read-only SQL]
  B --> D[Python statistics]
  B --> E[Document retrieval]
  C --> F[Test each cause]
  D --> F
  E --> F
  F --> G{Figure found in a result?}
  G -- yes --> H[Answer with its queries]
  G -- no --> I[Flagged as unverified]
```

| Layer | What it does |
|---|---|
| **Investigation** | Compares periods, drills into contributors, checks supply-side causes, reconciles totals |
| **Monitoring** | Scheduled detectors (threshold, change, z-score) can open an investigation on their own |
| **Trust** | A verifier flags any figure that no query result supports |
| **Access** | Organization-scoped, read-only, with an audit trail |
| **Interface** | Arabic and English, Arabic-first |

</details>

<br>

<a id="shifaa"></a>

<picture><source media="(max-width: 700px)" srcset="assets/shifaa-m.svg"><img src="assets/shifaa.svg" width="100%" alt="SHIFAA: AI assistant for clinics on WhatsApp. Patients book in Arabic or English and every slot is checked against the real calendar. 942 automated tests."></picture>

**The problem.** Clinic teams lose their day to routine WhatsApp messages, calendar changes and reminders, while freed appointments sit empty.

**What I built.** A WhatsApp agent that books against real availability, answers from the clinic's own documents, sends reminders, offers freed slots to a waitlist, and passes clinical questions to staff. A staff dashboard and copilot come with it.

<details>
<summary><b>Architecture and engineering</b></summary>
<br>

```mermaid
flowchart LR
  A[WhatsApp message] --> B[Agent picks a tool]
  B --> C[Clinic documents]
  B --> D[Booking]
  B --> E[Staff handoff]
  D --> F{Free in the live calendar?}
  F -- yes --> G[Confirm, then remind]
  F -- no --> H[Offer another slot]
```

| Layer | What it does |
|---|---|
| **Booking** | The model asks, code decides: double bookings cannot be created through chat |
| **Knowledge** | Prices, hours and policies come from the clinic's own files, through retrieval on pgvector |
| **Automation** | Reminders, no-show follow-up, and a waitlist with one live offer per patient |
| **Staff copilot** | Works with exactly the permissions of each role; important actions wait for a person |
| **Security** | Patient messages are treated as data, never as instructions; every action is recorded |
| **Platform** | Multi-clinic isolation, durable outbox and worker, Claude and the WhatsApp Cloud API |

</details>

<br>

<a id="platforms"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-platforms-m.svg"><img src="assets/s-platforms.svg" width="100%" alt="Business platforms. Complete products where AI works inside real operations."></picture></h2>

<a id="enterpriseflow"></a>

<picture><source media="(max-width: 700px)" srcset="assets/enterpriseflow-m.svg"><img src="assets/enterpriseflow.svg" width="100%" alt="EnterpriseFlow AI: sales, stock, purchasing and finance in one Arabic-first workspace, with four governed agents and five n8n workflows behind one audited API."></picture>

**The problem.** Small teams run sales, stock, purchasing and finance in separate tools. Approvals get lost, numbers disagree, and automation often means a script with direct database access.

**What I built.** A multi-tenant operations platform: CRM and sales, inventory and purchasing, a double-entry ledger, approvals, people and tasks. Four AI agents read or propose, and five n8n workflows use the same permissioned API as people.

<details>
<summary><b>Architecture and engineering</b></summary>
<br>

| Layer | What it does |
|---|---|
| **Business modules** | Leads, quotes, approvals and orders; stock and suppliers; invoices, payments, expenses, P&L and trial balance |
| **Governed AI** | Sales, supply chain, finance and executive agents, with tools in risk tiers and a safety evaluation gate |
| **Automation** | Lead intake, SLA monitor, daily briefing, inventory threshold and error intake, all idempotent |
| **Trust** | Tenant isolation, role permissions, audit log, and a ledger the database itself keeps balanced |
| **Interface** | Arabic-first and English, light and dark, command palette, approvals inbox, copilot |

</details>

<details>
<summary><b>See it running</b></summary>
<br>

<img src="assets/enterpriseflow-app.png" width="100%" alt="EnterpriseFlow AI sales screen with quotes in draft, pending and accepted states.">

<sub>Sales and CRM, with synthetic demo data.</sub>

<img src="assets/enterpriseflow-n8n.png" width="100%" alt="An n8n canvas that lays out the five production workflows.">

<sub>A showcase canvas in n8n that lays out the five workflows side by side.</sub>

</details>

<br>

<a id="talentflow"></a>

<picture><source media="(max-width: 700px)" srcset="assets/talentflow-m.svg"><img src="assets/talentflow.svg" width="100%" alt="TalentFlow AI: hiring and the whole employee lifecycle on one platform, with quoted evidence for every candidate. 20 n8n workflows and 22 pages."></picture>

**The problem.** HR teams juggle hiring, onboarding, leave and policy questions across disconnected tools, and an AI that ranks people by a number cannot explain itself.

**What I built.** Recruitment from requisition to accepted offer, the full employee lifecycle, a policy assistant that answers with citations, and 20 n8n workflows that react to platform events. An authorized person makes every consequential decision.

<details>
<summary><b>Architecture and engineering</b></summary>
<br>

| Layer | What it does |
|---|---|
| **Recruitment** | Approved requisitions, CV intake, an evidence matrix with quoted spans, interviews with blind feedback, approved offers |
| **Employee lifecycle** | Onboarding, leave ledger, attendance, training, performance, payroll drafts and offboarding |
| **Knowledge** | Policy answers with citations in English and Arabic, with access levels and versions |
| **AI layer** | Schema-checked outputs, bounded retries and prompt-injection tests behind a provider adapter |
| **Automation** | A transactional outbox feeds the workflows, so events survive downtime and can be reprocessed |
| **Platform** | Tenant isolation, role permissions, append-only audit log, Arabic-first interface |

</details>

<br>

<a id="foundations"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-foundations-m.svg"><img src="assets/s-foundations.svg" width="100%" alt="Foundations. Public repositories: retrieval and data analysis."></picture></h2>

<a id="assistant"></a>

<picture><source media="(max-width: 700px)" srcset="assets/assistant-m.svg"><img src="assets/assistant.svg" width="100%" alt="Knowledge Assistant: ask your own files a question and get an answer with its sources. Built during my AI internship."></picture>

**The problem.** A general chatbot answers from memory, so a team cannot tell which answers come from its own documents.

**What I built.** A command-line assistant that retrieves the closest passages, answers only from them, and lists the source of every answer. Files are hashed, so only new or changed documents are processed again.

**[Open the repository](https://github.com/ramilebdeh2005-ux/AI-Agent)**


<br>

<a id="bellabeat"></a>

<picture><source media="(max-width: 700px)" srcset="assets/bellabeat-m.svg"><img src="assets/bellabeat.svg" width="100%" alt="Bellabeat fitness data analysis: from raw Fitbit records to marketing recommendations. The chart shows calories burned by daily steps."></picture>

**The problem.** Bellabeat, a wellness brand, wants to know how people really use fitness trackers, and what its marketing should do about it.

**What I built.** Cleaned and joined activity and sleep records, engineered an *awake-in-bed* measure, studied behaviour user by user, and turned the patterns into recommendations and a dashboard.

**[Open the repository](https://github.com/ramilebdeh2005-ux/Bellabelt)**


<br>

<picture><source media="(max-width: 700px)" srcset="assets/journey-m.svg"><img src="assets/journey.svg" width="100%" alt="From data, to decisions, to language: Bellabeat, DARB, APEX, SHIFAA, EnterpriseFlow AI, TalentFlow AI, LINGUAFORGE X."></picture>

<br>

<a id="approach"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-approach-m.svg"><img src="assets/s-approach.svg" width="100%" alt="How I engineer. Eight principles, each one visible in a project."></picture></h2>

| Principle | Where you can see it |
|---|---|
| **Ground answers in evidence** | LINGUAFORGE X quotes the page. DARB attaches the query behind every figure. |
| **Let the model ask and code decide** | In SHIFAA the model picks a tool, and deterministic code decides what is allowed. |
| **Give every agent one job** | Each APEX unit owns one perspective on the decision. |
| **Orchestrate, do not improvise** | Explicit state graphs define who runs, when, and with which inputs. |
| **Design governance in** | Approval and escalation thresholds are part of the system from the start. |
| **Automate through the front door** | EnterpriseFlow AI workflows use the same audited API as people, never the database. |
| **Build systems, not demos** | Sign-in, audit trails, tests and failure handling belong to the first design. |
| **Start from a real workflow** | First the work someone actually does, then where AI belongs in it. |

<br>

<a id="tools"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-tools-m.svg"><img src="assets/s-tools.svg" width="100%" alt="Tools, and where I used them. Every dot is a project that runs on it."></picture></h2>

<picture><source media="(max-width: 700px)" srcset="assets/matrix-m.svg"><img src="assets/matrix.svg" width="100%" alt="Tools by project. Python: all eight. FastAPI, PostgreSQL, Next.js and TypeScript: LINGUAFORGE X, APEX, DARB, SHIFAA, EnterpriseFlow AI and TalentFlow AI. Retrieval: LINGUAFORGE X, APEX, DARB, SHIFAA, TalentFlow AI and Knowledge Assistant. LangGraph and pgvector: APEX and SHIFAA. n8n: EnterpriseFlow AI and TalentFlow AI. PyTorch and Transformers: LINGUAFORGE X. Pandas and NumPy: Bellabeat."></picture>

<details>
<summary><b>The full tool list</b></summary>
<br>

| Area | Technologies |
|---|---|
| **AI and agents** | LangGraph, RAG, multi-agent systems, tool calling, Claude, OpenAI, Gemini |
| **Machine learning** | PyTorch, Transformers, scikit-learn, ONNX Runtime, NLP, feature engineering, model evaluation |
| **Data** | Python, SQL, Pandas, NumPy, DuckDB, Power BI, Tableau, Excel |
| **Backend** | FastAPI, REST APIs, PostgreSQL, pgvector, Docker |
| **Automation** | n8n, webhooks, transactional outbox |
| **Frontend** | TypeScript, Next.js, React, Tailwind CSS |
| **Workflow** | Git, GitHub, Jira, Jupyter, VS Code |

</details>

<br>

<a id="background"></a>

<h2><picture><source media="(max-width: 700px)" srcset="assets/s-background-m.svg"><img src="assets/s-background.svg" width="100%" alt="Experience and education. Internship, degree and certifications."></picture></h2>

**AI Intern, Shamsieh Technology Services**<br>
Amman, Jordan. July to August 2026, 240 hours.

1. Contributed to **Luma Architect (LUMA)**, an internal platform where 11 AI agents, each named after a computing pioneer, turn plain-language software ideas into engineering blueprints exportable to PDF and Markdown.
   - The council: Turing plans and arbitrates; Grove (business analysis) and Lovelace (requirements) feed Brooks, Codd, Fielding, and Norman (architecture, database, API, and UI/UX) in parallel, followed by Diffie (security), Hopper (QA), Torvalds (DevOps), and Knuth (assembly).
   - Worked with the orchestration engine: queue-based worker, Turing-arbitrated cross-agent debate, per-agent validators with corrective re-prompts, a three-layer context manager, OpenAI/Gemini failover, and live streaming to a council-room UI.

2. Built a grounded RAG assistant with source citations and explicit "not found" handling: [AI-Agent](https://github.com/ramilebdeh2005-ux/AI-Agent).

**B.Sc. in Data Science and Artificial Intelligence, Amman Arab University**<br>
Expected 2027.

| Issuer | Certification |
|---|---|
| **IBM** | Building AI Agents and Agentic Workflows |
| **Microsoft** | Power BI Data Analyst Professional Certificate |
| **Google** | Data Analytics Professional Certificate |
| **Microsoft Certified** | Azure Data Fundamentals (DP-900) |
| **Shamsieh Technology Services** | Certificate of AI Practical Training (240 hours) |

<br>

<a id="contact"></a>

<p align="center">
<a href="https://www.linkedin.com/in/rami-abu-lebdeh-2888a240b"><img src="assets/b-linkedin.svg" height="48" alt="LinkedIn"></a>
<a href="mailto:rami.lebdeh2005@gmail.com"><img src="assets/b-email.svg" height="48" alt="Email rami.lebdeh2005@gmail.com"></a>
<a href="https://github.com/ramilebdeh2005-ux?tab=repositories"><img src="assets/b-github.svg" height="48" alt="GitHub repositories"></a>
</p>

<picture><img src="assets/footer.svg" width="100%" alt="Systems people can check, and rely on. Rami Abu Lebdeh, Amman, Jordan"></picture>
