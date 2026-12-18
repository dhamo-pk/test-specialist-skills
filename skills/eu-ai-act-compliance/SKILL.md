---
name: eu-ai-act-compliance
description: "Check a system against the EU AI Act: role (provider, deployer, importer, distributor), risk class (prohibited, high-risk, transparency, minimal), GPAI duties, AI literacy, current application dates after the 2026 omnibus, and testable high-risk requirements. Use when building, buying or deploying AI for the EU market."
---

# EU AI Act compliance

Classify an AI system, find the obligations that apply on which date, and turn high-risk requirements into checks and evidence. This is engineering support, not legal advice; a qualified person must confirm classification and conclusions. Status checked 2026-12-18; the dates below must be re-verified at the official source before advising.

## When to use

- A team ships or buys a system with AI features for EU users; an enterprise customer asks for AI Act status; a model or agent changes what it decides.
- Not for: behavioural safety testing (use `ai-safety-testing`); evaluation design (use `llm-evaluation-design`); tool-using agents (use `agent-testing`); choosing frameworks (use `compliance-scoping`).

## Inputs to gather

- What the system does, who it affects, which decisions it makes or supports, data it uses, models (own or third-party), where users are, the company's role. Missing: `Assumption:` and continue; never invent a use case or classification.

## Workflow

1. Is it an "AI system" under Art. 3? Infers outputs from input and operates with varying levels of autonomy. If a plain rules engine, record why not.
2. Role per system: provider (develops or places on market under own name), deployer (uses under its authority), importer, distributor. One company can hold more than one role; a deployer that modifies purpose or puts its name on it can become a provider.
3. Screen prohibited practices (Art. 5): manipulation, exploitation of vulnerabilities, social scoring, untargeted face scraping, emotion inference at work or school, biometric categorisation of sensitive traits, predictive policing based solely on profiling and real-time remote biometric identification; plus the added prohibition on generating non-consensual intimate content or child abuse material (applies from 2 Dec 2026). Any match = stop and escalate.
4. High-risk? Annex I (AI as a safety component of regulated products) or Annex III (biometrics, critical infrastructure, education, employment, essential services such as credit, law enforcement, migration, justice). Check the Art. 6(3) exception reasoning and record it.
5. Transparency (Art. 50): chatbots disclose AI; synthetic content marked in machine-readable form; deepfakes labelled; emotion recognition and biometric categorisation users informed.
6. GPAI (Art. 53-55): if you provide a general-purpose model, you need technical documentation, copyright policy, training-content summary, and extra duties for systemic-risk models.
7. AI literacy (Art. 4): record measures to support staff competence.
8. For high-risk systems, test and evidence each requirement in [references/ai-act-requirements-and-dates.md](references/ai-act-requirements-and-dates.md): risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy, robustness, cybersecurity; then conformity assessment, CE marking, registration, post-market monitoring and serious incident reporting.
9. Date check: pull the current dates from the official source, state "Status checked", and list anything pending.

Dates (status checked 2026-12-18; verify): prohibitions and AI literacy 2 Feb 2025; GPAI 2 Aug 2025; Art. 50 and general application 2 Aug 2026 (generative systems already on the market have until 2 Dec 2026 for the Art. 50(2) marking duty); Annex III high-risk 2 Dec 2027; Annex I high-risk 2 Aug 2028. The postponement was adopted as Regulation (EU) 2026/1744, in force 27 Jul 2026.

## Output

```markdown
## System and role
## Classification
| Question | Answer | Basis | Confidence |
|---|---|---|---|
## Obligation and date map
| Obligation | Applies | Date | Status checked | Source |
|---|---|---|---|---|
## Gap table
| Requirement | Current state | Evidence | Gap | Severity | Owner | Fix |
|---|---|---|---|---|---|---|
## Test cases
| Id | Requirement | Test | Expected | Evidence |
|---|---|---|---|---|
```

## Quality checks

- [ ] Role and classification each have a reason, not just a label.
- [ ] Dates cite regulation numbers and a "Status checked" date.
- [ ] Prohibited-practice screen is recorded even when negative.
- [ ] Each high-risk requirement has a test or evidence artefact.
- [ ] "Not legal advice" is stated.

## Pitfalls

- Using the original 2 Aug 2026 high-risk date from older articles: it was postponed.
- Treating a third-party model API as removing your duties: you are still provider or deployer of the system.
- Skipping Art. 50 because the system is "minimal risk".

## References

- [references/ai-act-requirements-and-dates.md](references/ai-act-requirements-and-dates.md): open for requirement-to-test table, dates, and sources.
- Related: `ai-safety-testing`, `llm-evaluation-design`, `agent-testing`, `gdpr-compliance-review`, `release-readiness`, `compliance-scoping`.
