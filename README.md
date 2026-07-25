<div align="center">
  <img src="docs/banner.png" width="820" alt="AI Brain India banner"/>
  <p><strong>Practice brain for India attorneys — local-first, offline-capable, built for sovereignty.</strong></p>
  <p><a href="https://wolfgangrush.github.io">Visit the live site</a></p>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"/>
  <img src="https://img.shields.io/badge/status-alpha-yellow" alt="Status: Alpha"/>
  <img src="https://img.shields.io/badge/local--first-true-forestgreen" alt="Local-first"/>
  <img src="https://img.shields.io/badge/AI-legal--grade-8A2BE2" alt="AI: Legal-grade"/>
</p>


<div align="center">
  <img src="docs/banner.png" width="820" alt="AI Brain India banner"/>
  <p><strong>Practice brain for India attorneys — local-first, offline-capable, built for sovereignty.</strong></p>
  <p><a href="https://wolfgangrush.github.io">Visit the live site</a></p>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"/>
  <img src="https://img.shields.io/badge/status-alpha-yellow" alt="Status: Alpha"/>
  <img src="https://img.shields.io/badge/local--first-true-forestgreen" alt="Local-first"/>
  <img src="https://img.shields.io/badge/AI-legal--grade-8A2BE2" alt="AI: Legal-grade"/>
</p>


# 🇮🇳 AI Brain for India Lawyers

> **Free practice OS for every Indian solo advocate. Terminal-native. Local-first by default (Ollama + Qwen3 — nothing leaves your laptop). Cloud-LLM optional with the [Pseudonymisation Gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) sanitising PII before any prompt leaves the machine. Built by an Indian advocate, for Indian advocates.**

**Version:** 2.0.0 · **License:** MIT · **Publisher:** [Wolfgang_rush](https://github.com/Wolfgangrush) · **Engine:** Built on [MemPalace](https://github.com/MemPalace/mempalace) (MIT)

## 🆕 New in v2.0 — the terminal brain now works end-to-end

Earlier the brain (classify → route → specialists) was not wired to the terminal and several agents were placeholders. **Now it is a working second brain you talk to:**

| Command | What it does |
|---|---|
| `reception` | **"turn it on"** — greets you, checks every specialist is online, loads your retrospective memory |
| `ask "<question>"` | one-shot — routes your question to the right specialist and answers |
| `chat` | interactive session — keep asking; every line is routed for you (no commands to memorise) |
| `recap` | what you did in past sessions (memory persists across runs) |

Every specialist is **AI-backed** by whatever host you launch it under (Claude · GLM · Codex — it reads your `ANTHROPIC_*` environment), grounded on a deterministic engine so answers stay anchored to it. It runs under **any** host CLI — a `UserPromptSubmit` hook + `AGENTS.md` route every query through the brain instead of the model free-answering. Free public edition — no enterprise features.


## Recent fixes

A routine maintenance pass, since 2.0.0:

- Unified the ChromaDB collection name across the MCP server and the CLI / search paths — drawers saved via the MCP server are now found by search.
- Removed dead code left over from earlier iterations.
- Consolidated duplicate stop-word lists into one shared module (`ailawfirm_india/stopwords.py`); a regression test (`tests/test_collection_consistency.py`) pins collection-name consistency so this can't silently regress.


> ⚠️ **AI can make mistakes. Always verify the output.**
>
> This software generates assistive drafts and suggestions only. Every legal claim, citation, statute reference, procedural step, deadline calculation, and ground of relief must be independently verified by a qualified human practitioner before filing, advising a client, or relying on the output. The publisher accepts no liability for outputs used without verification.

> 🛡️ **Privacy primitive: PII pseudonymisation** via [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) (Wolfgang Rush · MIT). This firm uses the `india` jurisdiction module + Indian-diaspora overlay for cross-jurisdiction PII coverage. Open-source · zero runtime deps · session-scoped · in-memory only · never writes PII to disk.


> **🧠 AI Brain that LEARNS.** Every session makes the next one smarter. Two built-in Claude Code skills power this: `/retrospective` saves what the firm learned at session end — every jurisdiction, statute, argument pattern, and procedural rule you touched is logged so the firm's knowledge compounds. `/wake` loads that accumulated context the next time you start, so you never begin from zero. The firm is your second brain, and it gets sharper with every case.

---

## 🌐 अपनी भाषा चुनिए · तुमची भाषा निवडा · Choose your language

| Script | Language | Region | Guide |
|---|---|---|---|
| 🇬🇧 | **English** | India · Global | [GETTING_STARTED.md](GETTING_STARTED.md) |
| 🇮🇳 | **हिन्दी (Hindi)** | UP · MP · Bihar · Rajasthan · Haryana · etc. | [GETTING_STARTED_HINDI.md](GETTING_STARTED_HINDI.md) |
| 🇮🇳 | **मराठी (Marathi)** | Maharashtra | [GETTING_STARTED_MARATHI.md](GETTING_STARTED_MARATHI.md) |
| 🇮🇳 | **বাংলা (Bengali)** | West Bengal · Tripura | [GETTING_STARTED_BENGALI.md](GETTING_STARTED_BENGALI.md) |
| 🇮🇳 | **தமிழ் (Tamil)** | Tamil Nadu · Puducherry | [GETTING_STARTED_TAMIL.md](GETTING_STARTED_TAMIL.md) |
| 🇮🇳 | **తెలుగు (Telugu)** | Andhra Pradesh · Telangana | [GETTING_STARTED_TELUGU.md](GETTING_STARTED_TELUGU.md) |
| 🇮🇳 | **ગુજરાતી (Gujarati)** | Gujarat | [GETTING_STARTED_GUJARATI.md](GETTING_STARTED_GUJARATI.md) |
| 🇮🇳 | **ಕನ್ನಡ (Kannada)** | Karnataka | [GETTING_STARTED_KANNADA.md](GETTING_STARTED_KANNADA.md) |
| 🇮🇳 | **മലയാളം (Malayalam)** | Kerala · Lakshadweep | [GETTING_STARTED_MALAYALAM.md](GETTING_STARTED_MALAYALAM.md) |
| 🇮🇳 | **ਪੰਜਾਬੀ (Punjabi)** | Punjab · Chandigarh | [GETTING_STARTED_PUNJABI.md](GETTING_STARTED_PUNJABI.md) |
| 🇮🇳 | **ଓଡ଼ିଆ (Odia)** | Odisha | [GETTING_STARTED_ODIA.md](GETTING_STARTED_ODIA.md) |

> 🙏 **Honest note:** Eight of these guides were AI-assisted. **Native-speaker PRs are warmly welcome** — see [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md). Your dialect is your dignity; help us get it right.

---

## 💛 Why this exists

Two independent 2023 surveys tell the same story:

> **Vidhi Centre for Legal Policy** (survey across 8 High Courts — Delhi · Bombay · Allahabad · Gujarat · Calcutta · Kerala · Madras · Patna):
> - **79%** of Indian lawyers with less than 2 years of practice earn **under ₹10,000 a month**

> **Bar Council of India 2023 survey** (young advocates within first 5 years of practice):
> - **~45%** report **chronic stress**
> - **~38%** report symptoms of severe anxiety
> - **~28%** show signs of depression
> - **~36%** have seriously **contemplated quitting the profession** due to mental exhaustion

The big firms have armies of associates to check citations, manage matters, draft replies. Solo advocates don't. We built this so a solo advocate anywhere in India can have a second brain that costs **₹0 forever**.

---

## 🧠 What's inside — 7 specialists who live in your terminal

| # | Specialist | What they do for you |
|---|---|---|
| 🧠 | **The Receptionist (brain)** | Listens to what you say. Figures out who you need. Calls the right specialist. You never memorize commands. |
| 📂 | **The Matter Manager** | Holds every active case file — parties, prayers, hearings, orders, draft state. Walk into court · context comes back instantly. |
| 📜 | **The Citation Clerk** | Parses Indian citations (AIR · SCC · SCC OnLine). No more eyeballing whether `AIR 1973 SC 1461` is well-formed at 11:48 PM. |
| 🏛️ | **The Court Registrar** | Knows the courts. Say "your High Court" / "DRT" / "Supreme Court" — gets back jurisdiction, procedural rules, subject-matter. |
| ✍️ | **The Drafting Assistant** | Connects to the Wolfgang_rush drafting plugins (separate, MIT, optional). v0.1 = connection · v0.2+ = real templates. |
| 🛡️ | **The Compliance Officer** | Watches your LinkedIn drafts, brochures, website copy for BCI Rule 36 risks BEFORE you publish. Also flags DPDP gaps. |
| 📅 | **The Deadline Tracker** | Limitation periods · hearing dates · filing deadlines. v0.2+ adds the full Limitation Act 1963 schedule. |

---

## 🚀 Install in 30 minutes (any state · any laptop)

### Step 1 — Pick your operating system

| OS | Guide |
|---|---|
| 🪟 **Windows** | [WINDOWS_INSTALL.md](WINDOWS_INSTALL.md) — PowerShell, no jargon, screenshots-style |
| 🍎 **Mac** | [MAC_INSTALL.md](MAC_INSTALL.md) — Terminal, common gotchas |
| 🐧 **Linux** | Works the same as Mac — same commands |

### Step 2 — Install Python (one-time) + the tool

```bash
pip install git+https://github.com/Wolfgangrush/ai-law-firm-india.git
```

### Step 3 — Connect an AI brain

Three honest options — see [MODEL_SETUP.md](MODEL_SETUP.md) for the privacy table:

| Choice | Cost | Privacy | Best for |
|---|---|---|---|
| 🥇 **Local Ollama + Qwen3** | ₹0 forever | 🟢 Perfect — nothing leaves your laptop · DPDP Section 8 not triggered (no transmission) | **Client matters · attorney-client privilege (BSA 2023 Section 132 / IEA 1872 Section 126) · DPDP-sensitive work · use this tier when zero cross-border data flow is required** |
| 🥈 **DeepSeek API** | ~₹80-200/mo | ⚠️ Pseudonymisation Gateway sanitises Aadhaar/PAN/GSTIN/IFSC + names before transmission, but DeepSeek is China-based; opt-out of training mandatory; verify your matter doesn't touch DPDP "Children's Data" / "Disabled Persons' Data" categories before invoking | Non-client work · drafting templates · study |
| 🥉 **Claude / Gemini API** | ~₹1500-5000/mo | 🟢 Strong (enterprise privacy default-ON) — Gateway sanitises before transmission · supports DPDP Section 8(5) reasonable-security-safeguards posture | Heavy daily users with executed vendor data-processing terms. Gateway sanitisation supports your Section 8(5) safeguard duty but does NOT discharge your DPDP Section 5-7 consent + lawful-basis duties as Data Fiduciary. |

### Step 4 — Run

**▶ Quickstart — the commands that now work:**
```bash
python3 -m ailawfirm_india reception                 # turn it on: greeting + systems check + memory
python3 -m ailawfirm_india ask "validate a case citation"
python3 -m ailawfirm_india ask "which court has jurisdiction over my matter"
python3 -m ailawfirm_india chat                      # interactive — type anything, it routes for you
python3 -m ailawfirm_india recap                     # what you did last time
```
Inside a host CLI (Claude / GLM / Codex) opened in this folder, just say **"turn it on"** — the receptionist greets you, Advocate, and routes everything through the brain.


```bash
ailawfirm-india
```

You'll see a welcome banner. Type or ask anything:

```
> tell me about your High Court
> validate AIR 1973 SC 1461
> check this language: "Best advocate in Mumbai"
> what's the limitation period for a money suit?
```

---

## 🛡️ Privacy posture (the honest version)

**Architecture — three pieces decide your privacy posture:**

**(1) Local-only state.** Your matters, clients, drafts, notes, audit logs, calendar entries, and configuration live on your laptop in `~/.ailawfirm-india/`. Local SQLite + ChromaDB. The publisher operates zero infrastructure and cannot access this folder. MIT licensed source you can audit (`grep -ri "telemetry\|analytics\|requests.post\|urlopen" ailawfirm_india/`).

**(2) LLM backend — you choose.** The default `connect-local` command configures Ollama + Qwen3 to run the language model on your laptop (truly nothing leaves). If you opt into a cloud-LLM tier (DeepSeek / Claude / Gemini) for quality reasons, see the tier table above for cost + privacy trade-offs.

**(3) Pseudonymisation Gateway — always-on for cloud mode.** When you configure a cloud-LLM provider in `~/.ailawfirm-india/config.json`, the internalised `PseudonymisationGateway` (source: `ailawfirm_india/pseudonymisation.py`) automatically substitutes real names, government IDs (Aadhaar · PAN · GSTIN · IFSC · ration card · driving licence · voter ID), contact identifiers (phone · email), and case references (Supreme Court · High Court · District Court · NCLT · DRT formats) with deterministic placeholders BEFORE the prompt leaves your machine. The placeholder ↔ original map lives in memory only (never written to disk; destroyed when the gateway goes out of scope). Cloud vendors see only the abstract structure of the matter; the user sees real values restored in the response.

**For actual client matters under attorney-client privilege** (Bharatiya Sakshya Adhiniyam 2023 Section 132 / Indian Evidence Act 1872 Section 126) → **prefer the Local Ollama tier**. If cloud mode is unavoidable for quality reasons, the Gateway sanitisation is your structural privacy primitive — but execute your client engagement letter's AI-disclosure clause first, and document the basis in your audit log.

**DPDP Act 2023:**
- **Section 8(5)** (reasonable security safeguards) is supported by Gateway sanitisation in cloud mode (structural pseudonymisation = meaningful technical safeguard).
- **Section 5-7** (notice + consent + lawful basis) remain YOUR obligations as Data Fiduciary — Gateway sanitisation does NOT discharge them.
- **Section 8(5) + Section 17(2)(a)** (legal-proceeding exemption) substantially covers most everyday advocate processing; the Compliance Officer agent flags edge cases.

**BCI Rule 36:** the Compliance Officer specialist checks your published language for solicitation/advertising risk before you publish — independent of the dual-mode privacy architecture; YOU remain responsible for compliance with all bar conduct rules.

The wedge: every other cloud-AI legal tool sends raw client PII to the LLM by default. Wolfgang Rush AI Brain — India ships Ollama-first AND ships the Gateway as the privacy primitive that closes the gap when you choose cloud mode for quality reasons.

---

## 📁 Where your data lives

```
~/.ailawfirm-india/                  ← Mac/Linux
C:\Users\YourName\.ailawfirm-india\  ← Windows
├── palace/                          ← all matter/client/citation memory (ChromaDB)
├── config.json                      ← your settings
└── people_map.json                  ← optional client alias system
```

Copy this folder to a USB drive · Dropbox · OneDrive · iCloud Drive = complete backup of your practice in 5 seconds.

---

## 🔄 How to update your firm

When a new version of AI Brain — India is published, you pull it in with **one command**. Your matter data + your project-root `CLAUDE.md` are **never touched** — only the firm's installed code, skills, and prompts refresh.

### Path 1 — Plain terminal

```
ailawfirm-india update
```

Under the hood this runs `pip install --upgrade git+https://github.com/Wolfgangrush/ai-law-firm-india.git`. After it finishes, restart any open `ailawfirm-india` session so the new skills + prompts load.

### Path 2 — Inside Claude Code

Type:

```
/update
```

Claude runs the same command for you and reports the result.

### Path 3 — Inside Gemini CLI

Type:

```
/update
```

Same outcome — Gemini calls `ailawfirm-india update` for you.

### When to update

- **The publisher tells you** a new version is out → update.
- **Monthly hygiene** → update once a month so you stay current on skills + bug fixes.
- **After hitting a bug** → first thing to try is updating, in case it is already fixed upstream.

### What does NOT update (by design)

- Your matter folders (`~/Desktop/<your-firm>/<matter>/...`)
- Your project-root `CLAUDE.md` (your customisations always win)
- Your `~/.ailawfirm-india/` config + palace data
- Your chosen AI model setup (Ollama · DeepSeek · Claude · Gemini)

Only the firm's installed Python code, skills, and template files refresh. Your practice is unaffected.

### One catch — existing users + new template rules

If a new version updates the template `CLAUDE.md` (the firm's standing rules), your project-root `CLAUDE.md` is preserved because your customisations always win. To see what changed in the template after an update:

```
diff CLAUDE.md "$(python3 -c 'import ailawfirm_india, os; print(os.path.join(os.path.dirname(ailawfirm_india.__file__), "templates/CLAUDE.md"))')"
```

Review the diff and merge what you want into your own `CLAUDE.md`.

---

## 🔋 Thermal hygiene for low-RAM Macs

If you're on a fanless 8GB Mac (M1/M2 Air, base Mac mini) and notice the laptop getting hot, throttling, or shutting down during long drafting sessions, these three opt-in tools help:

| Command | What it does |
|---|---|
| `ailawfirm-india lite on` | Enables lite mode — defers per-draft `.docx` generation (pandoc is the biggest single CPU consumer per drafting turn) and skips MCP autostart. Drafts saved as `.md` during the session. |
| `ailawfirm-india finalize <matter>` | Batch-generates `.docx` for every `.md` file in a matter folder. Runs `nice`'d pandoc once per file. Skips files where `.docx` is already up-to-date. Use at end of session. |
| `ailawfirm-india doctor` | Reports charger state, lite mode, pandoc presence, Python version, and memory pressure. Use when the laptop feels hot or slow. |

Lite mode is **opt-in**. Default behaviour is unchanged — upgrading via `ailawfirm-india update` does not alter how the firm works unless you explicitly enable lite mode.

Quality is **unchanged**. `pandoc` is deterministic for the same input — the `.docx` produced by `finalize` at end of session is bit-identical to the `.docx` that would have been produced per-draft.

Cross-LLM parity: Gemini users get the same behaviour via `/lite`, `/doctor`, `/finalize` slash-commands.

Full walkthrough: [`docs/RUNNING_ON_LOW_RAM_MAC.md`](docs/RUNNING_ON_LOW_RAM_MAC.md).

---

## 🛤️ Roadmap (honest)

> 🙏 **Honest note on timelines:** Solo-author OSS · ships as time permits · v0.2 / v0.3 / v0.4+ targets are indicative, not committed dates. Open an issue if a specific feature on a specific timeline matters to your work.



- **v0.1.x** *(shipped)* — bootstrap: architecture, brain, 6 agents, 2 MCP tools, tri-language welcome banner, 10-language guides · thermal-hygiene helpers (lite mode · finalize · doctor) for fanless 8GB Macs
- **v2.0** *(now)* — terminal brain wired up end-to-end: `reception` greets and verifies the six specialists, `ask "<question>"` routes a one-shot query, `chat` runs interactive routing, `recap` loads past-session memory
- **v0.2** *(next milestone)* — real statute text (DPDP Act 2023 · IT Act 2000 · CPC · CrPC/BNSS · IPC/BNS · Evidence/BSA · Contract Act · Limitation Act) · agent NL preprocessing · matter dashboard · **firm mode** for multi-advocate chambers (role/permission · matter assignment · conflict-check · partner-billing)
- **v0.4+** — Manupatra / SCC Online / IndianKanoon database lookup (where APIs permit) · calendar sync · cause-list scraping

Six additional jurisdictions on the same architecture are now live: 🇸🇬 Singapore · 🇬🇧 UK · 🇦🇺 Australia · 🇦🇪 Dubai-DIFC · 🇪🇺 EU · 🇺🇸 USA — each as its own MIT-licensed repo.

---

## 📚 Documentation

| File | What it covers |
|---|---|
| [GETTING_STARTED.md](GETTING_STARTED.md) + 10 language variants | Layman-friendly 30-minute tour |
| [WINDOWS_INSTALL.md](WINDOWS_INSTALL.md) | Windows-specific install (PowerShell, gotchas) |
| [MAC_INSTALL.md](MAC_INSTALL.md) | Mac-specific install |
| [MODEL_SETUP.md](MODEL_SETUP.md) | Honest privacy table: Ollama · DeepSeek · Claude · Gemini |
| [SCOPE.md](SCOPE.md) | What's in v0.1, what's not |
| [KNOWLEDGE_PROVENANCE.md](KNOWLEDGE_PROVENANCE.md) | Every domain claim's source (TRAINED / CITED / STUB) |
| [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md) | Community call for native-speaker translation PRs |
| [LINKEDIN_POST_INDIA_LAUNCH.md](LINKEDIN_POST_INDIA_LAUNCH.md) | Launch post draft (scheduled May 23 2026) |
| [WELCOME_QUICK_START.md](WELCOME_QUICK_START.md) | 1-page hand-to-a-friend quickstart (also `.docx`) |

---

## 🙏 Credits

- **Engine — all architectural credit:** [MemPalace](https://github.com/MemPalace/mempalace) — the highest-scoring open-source AI memory system ever benchmarked (96.6% LongMemEval R@5), MIT-licensed. Downstream fork of MemPalace 3.0.0. All architectural credit to the MemPalace Contributors.
- **Publisher:** [Wolfgang_rush](https://github.com/Wolfgangrush) — MIT-licensed legal-tech plugin family
- **Inspired by:** every solo advocate in India who's worked late on a Friday checking a citation by hand.

---

## ⚖️ Compliance posture — Supreme Court e-Committee AI framework

This tool is **assistive legal-work infrastructure**, not autonomous decision-making software. Its operational posture is aligned with the Supreme Court of India e-Committee's stated position on AI in legal work.

> *"AI and digital tools must be used as supportive instruments and should not be allowed to override judicial reasoning."*
>
> — **Justice Rajesh Bindal**, Judge, Supreme Court of India
> [*Judicial Process Re-engineering and Digital Transformation*](https://www.sci.gov.in/press-release-dated-april-12-2026/) conference, 11–12 April 2026
> Organised by the Supreme Court e-Committee in collaboration with the Department of Justice, Government of India.
> ([Coverage — Law Trend](https://lawtrend.in/ai-must-not-replace-judicial-reasoning-warns-supreme-court-justice-rajesh-bindal/))

The same posture underpins the Supreme Court's own AI infrastructure for the judiciary:

- **[SUPACE](https://www.drishtiias.com/daily-news-analysis/ai-portal-supace)** — *Supreme Court Portal for Assistance in Court Efficiency.* AI-enabled assistive tool launched on 6 April 2021 by then-CJI S.A. Bobde. Provides legal research, fact extraction, document review, and drafting assistance to judges and legal researchers. **By design, SUPACE is not a decision-making system** — it processes facts and surfaces them to the human user. The Supreme Court has recommended adoption across all Indian High Courts.

- **[SUVAS](https://www.drishtijudiciary.com/current-affairs/supreme-court-vidhik-anuvaad-software-suvas)** — *Supreme Court Vidhik Anuvaad Software.* AI-powered translation tool launched in November 2019 by then-CJI S.A. Bobde. Translates judicial documents, orders, and judgments between English and ten Indian regional languages.

### What this tool does — and does not — do under that framework

**Does:**

- Run an 8-intent brain classifier + 7 specialist assistive agents (citation validation, court lookup, classifier, etc.) under user direction.
- Surface authoritative citations (AIR / SCC / SCC OnLine), court hierarchy data, and procedural anchors for human review.
- Operate as a research and reference assistant for solo-advocate workflows.

**Does NOT:**

- Generate final pleadings, advice, or filings autonomously.
- Substitute for advocate professional judgment.
- Replace human verification.
- Operate without an enrolled advocate retaining full professional responsibility for any work product.

**Every output from this tool must be advocate-owned and human-verified before any client use or filing.** The enrolled advocate using this tool retains full professional responsibility under the Advocates Act 1961 and the Bar Council of India Rules, including verification of facts, accuracy of citations, correctness of legal grounds, and signature on every pleading filed.

This is the same standard the Supreme Court itself applies to its own AI infrastructure (SUPACE / SUVAS): **AI as supportive instrument, never as decision-maker.**

---

## ⚠️ Disclaimer

This tool helps you organize your practice. It does **NOT** give legal advice. It does **NOT** replace your professional judgment. It does **NOT** solicit work on your behalf. Bar Council of India Rule 36 firewall is built in but **YOU** remain responsible for compliance with all BCI and DPDP obligations.

Ships AS-IS without warranty. MIT licensed.

---

## 📞 Support

- **Issues / bugs:** https://github.com/Wolfgangrush/ai-law-firm-india/issues
- **Translation help:** [TRANSLATION_HELP_WANTED.md](TRANSLATION_HELP_WANTED.md)
- **Want to add another jurisdiction?** Open an issue with `[country-request]` label.

---

`चलिए शुरू करें · चला सुरू करूया · চলুন শুরু করি · ஆரம்பிக்கலாம் · మొదలుపెడదాం · ચાલો શરૂ કરીએ · ಪ್ರಾರಂಭಿಸೋಣ · തുടങ്ങാം · ਆਓ ਸ਼ੁਰੂ ਕਰੀਏ · ଆରମ୍ଭ କରିବା · Let's begin.` 🙏
