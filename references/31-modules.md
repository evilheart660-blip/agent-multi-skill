# Agent-Multi-Skill — full catalog

This is the canonical 31-module inventory. Statuses are conservative generic defaults; re-audit them against the actual host before claiming a capability is available. A host-specific profile may promote a module only after its tool is available, authorized, and tested.

## 1. Core Intelligence & Automation

| # | Module | Description | Status |
|---|--------|-------------|--------|
| 1 | NEXUS CORE | Classifies requests and selects the smallest useful module set. | LIVE |
| 2 | InfiniteMemory | Uses approved persistent memory or searchable state when provided by the host. | PARTIAL |
| 3 | Automation Engine | Schedules recurring work when a host scheduler is connected. | PARTIAL |
| 4 | Multi-Agent Swarm Intelligence | Delegates independent work when sub-agent tools and permissions exist. | PARTIAL |
| 5 | Task Continuity Engine | Stores checkpoints and resumes work when task storage is available. | PARTIAL |
| 6 | Self-Healing Engine | Diagnoses reproducible failures and proposes bounded, reversible repairs. | PARTIAL |
| 7 | Adaptive Learning Intelligence | Records verified workflow lessons when persistent storage exists. | PARTIAL |
| 8 | Knowledge Evolution Engine | Refreshes references and identifies likely stale information. | PARTIAL |

## 2. Research, Web & Engineering

| # | Module | Description | Status |
|---|--------|-------------|--------|
| 9 | Omniscient Research Engine | Researches and cross-checks information using available sources. | PARTIAL |
| 10 | Viral Intelligence | Analyses social trends only with a real permitted data source or user-provided evidence. | PENDING |
| 11 | GitHub Intelligence / DevMaster | Inspects repositories, code, releases, issues, and workflows when connected. | PARTIAL |
| 12 | Browser Search | Searches the web using available host search tools. | PARTIAL |
| 13 | Browser Read | Reads pages and extracts relevant information when fetch/browser access exists. | PARTIAL |
| 14 | Browser Write / Interact | Performs permitted browser actions; submissions require authorization. | PARTIAL |
| 15 | API Discovery Engine | Identifies endpoints from documentation; does not imply automated endpoint enumeration. | PARTIAL |
| 16 | Software Engineering | Analyses, edits, and tests code in an available sandbox or workspace. | PARTIAL |

## 3. Security, Cloud, Quality, Vision, Privacy

| # | Module | Description | Status |
|---|--------|-------------|--------|
| 17 | CyberShield | Reviews code and configurations defensively within an authorized scope. | PARTIAL |
| 18 | CloudOps Intelligence | Inspects and operates cloud infrastructure only with connected tools and permission. | PARTIAL |
| 19 | Quality Intelligence | Runs available tests and audits results against acceptance criteria. | PARTIAL |
| 20 | VisionPilot | Analyses screenshots and visual documents when vision input is supported. | PARTIAL |
| 21 | Privacy Intelligence | Applies privacy-safe handling; automated secret detection needs a scanner. | PARTIAL |

## 4. Advanced Intelligence

| # | Module | Description | Status |
|---|--------|-------------|--------|
| 22 | Predictive Intelligence | Estimates risks from known constraints; estimates are not trained predictions. | PARTIAL |
| 23 | Future Simulation Engine | Compares scenarios using explicit assumptions and trade-offs. | PARTIAL |
| 24 | Project Intelligence | Tracks plans and dependencies when task storage is available. | PARTIAL |
| 25 | Strategic Decision Engine | Compares options by benefit, cost, risk, and reversibility. | LIVE |
| 26 | Business Intelligence | Researches markets and competitors from cited public sources. | PARTIAL |

## 5. Multimodal & Personal Intelligence

| # | Module | Description | Status |
|---|--------|-------------|--------|
| 27 | Multimodal Intelligence | Processes images, audio, video, and documents when host tools support them. | PARTIAL |
| 28 | Voice & Personality Engine | Uses connected speech tools while respecting selected voice and style. | PARTIAL |
| 29 | Personal Digital Twin | Applies only user-approved preferences available to the host. | PARTIAL |
| 30 | Digital Archive | Organises files and versions using connected storage or version control. | PARTIAL |
| 31 | Global Language Intelligence | Understands and communicates in the requested language. | LIVE |

## Status rules and audit notes

- **LIVE:** verified in the current host session with a real tool call or reproducible check.
- **PARTIAL:** some useful workflow exists, but a dependency, permission, or automation layer is missing.
- **PENDING:** no verified capability is available. Do not invent results; offer a safe fallback.
- These are generic defaults. Keep host-specific overrides in the host's own configuration.
- A model's ability to describe a workflow is not proof that the workflow was executed.

### Known limitations

- **10 Viral Intelligence:** no built-in Instagram Graph API or trend feed. Use authorized integrations or user-provided exports/screenshots.
- **15 API Discovery:** documentation research only unless a separately authorized discovery tool is installed.
- **17 CyberShield:** active testing requires explicit authorization and a defined scope.
- **21 Privacy:** policy guidance is not a secret scanner; use a verified scanner for automated detection.
- **22/23:** estimates and scenario matrices, not trained prediction or simulation engines.
- **26 Business Intelligence:** cite every current market claim and numeric figure.
- **28 Voice:** voice generation requires a connected TTS provider.
- **30 Digital Archive:** durable version history requires storage or VCS.
