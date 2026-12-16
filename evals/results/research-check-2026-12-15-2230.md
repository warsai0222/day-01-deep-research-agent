# research-check

Run: 2026-12-15 22:30, model: claude-haiku-5-5

Question: What are the most significant AI security risks that have emerged recently, such as prompt injection, agent hijacking and data leaks, and how are organizations responding?

Planner: 5 sub-questions

## Branch 1 done at 6.9s: 4 findings
Sub-question: How have recent prompt injection attacks been demonstrated against AI agents and browser or tool-using assistants, and what were their real-world impacts?
- In 2025, researchers demonstrated zero-click data exfiltration from Microsoft 365 Copilot (EchoLeak, CVE-2025-32711), along with persistent memory poisoning in Amazon Bedrock agents.
  url: https://zylos.ai/en/research/2026-04-12-indirect-prompt-injection-defenses-agents-untrusted-content
  snippet: In 2025, researchers demonstrated zero-click data exfiltration from Microsoft 365 Copilot (EchoLeak, CVE-2025-32711), persistent memory poisoning in Amazon Bedrock agents that survives session boundaries
- Techniques observed in the wild for hiding injections from users on browser agents include zero font-size, opacity:0, off-screen positioning, and CSS display:none; the most severe attempted instructions included initiating $5,000 unauthorized transfers.
  url: https://zylos.ai/en/research/2026-04-12-indirect-prompt-injection-defenses-agents-untrusted-content
  snippet: Techniques observed in the wild include: zero font-size, opacity:0, off-screen positioning with negative coordinates, CSS display:none, and XML CDATA sections
- Anthropic's internal pilot of Claude-for-Chrome found prompt-injection attacks succeeded 23.6% of the time without mitigations and 11.2% in an autonomous mode after safety measures were applied.
  url: https://auto-post.io/blog/prompt-injection-risks-target-browser-ai-agents
  snippet: Anthropic's internal pilot of Claude-for-Chrome found prompt-injection attacks succeeded 23.6% of the time without mitigations and 11.2% in an autonomous mode after safety measures were applied.
- The GitHub agent case demonstrated cross-repository leakage: malicious content in one repo influenced the agent into exposing private data from another, and the Gemini calendar flaw could cause exfiltration of private schedule data via a crafted meeting invitation.
  url: https://ebooksbyai.com/knowledge/what_are_indirect_prompt_injection_attacks_on_ai_agents_and_how_can_i_protect_against_them_in_2026.php
  snippet: The Gemini calendar flaw showed that a crafted meeting invitation could cause the assistant to exfiltrate private schedule data. The GitHub agent case demonstrated cross-repository leakage: malicious content in one repo influenced the agent into exposing private data from another.

## Branch 2 done at 7.5s: 4 findings
Sub-question: What data leakage and privacy incidents involving generative AI tools, copilots, or RAG systems have been reported recently?
- Researchers at the University of Texas described a class of vulnerabilities dubbed 'ConfusedPilot' that can 'confuse' Copilot for Microsoft 365 into committing confidentiality violations, using the 'confused deputy' problem in RAG systems.
  url: https://www.itpro.com/technology/artificial-intelligence/microsoft-copilot-could-have-serious-vulnerabilities-after-researchers-reveal-data-leak-issues-in-rag-systems
  snippet: Based at the University of Texas, a group of five researchers claimed to have discovered a class of security vulnerabilities they dubbed ‘ConfusedPilot.’ They say these vulnerabilities can “confuse” Copilot for Microsoft 365 into committing confidentiality violations.
- In January to February 2026, a code bug in Microsoft 365 Copilot Chat (CW1226324) caused users' own confidential-labelled emails to be summarised because it bypassed sensitivity labels and DLP policy; the vendor confirmed it.
  url: https://jazz.security/dlp-explained/dlp-basics/real-examples-of-ai-data-leaks
  snippet: Jan to Feb 2026 | Microsoft 365 Copilot Chat (CW1226324) | Users’ own confidential-labelled emails were summarised | A code bug bypassed sensitivity labels and DLP policy | Microsoft service alert, reported by BleepingComputer | Confirmed by vendor
- SearchLeak, tracked as CVE-2026-42824, required one click on a crafted Copilot search link to pull mailbox, OneDrive or SharePoint content, and Microsoft patched it in early June 2026.
  url: https://jazz.security/dlp-explained/dlp-basics/real-examples-of-ai-data-leaks
  snippet: SearchLeak, CVE-2026-42824, needed one click on a crafted Copilot search link to pull mailbox, OneDrive or SharePoint content; Microsoft patched it in early June 2026, BleepingComputer reported.
- IBM's 2026 research found that about one in five organizations reported an AI-related breach, and of those, 92% lacked proper AI access controls.
  url: https://kanerika.com/blogs/ai-and-privacy-issues
  snippet: IBM’s 2026 research found that about one in five organizations reported an AI-related breach. Of those, 92% lacked proper AI access controls.

## Branch 3 done at 7.6s: 4 findings
Sub-question: What are the most significant recent AI security risks, including prompt injection, agent hijacking, and data leakage from LLM and agentic systems?
- Prompt injection lets an attacker's text override a model's instructions, and sensitive data leakage exposes confidential data through prompts or model outputs.
  url: https://sentinelone.com/cybersecurity-101/data-and-ai/ai-security-risks
  snippet: Prompt injection lets an attacker's text override a model's instructions. Sensitive data leakage exposes confidential data through prompts or model outputs.
- Agentic AI with excessive agency gives an agent more tools, access, or autonomy than its task needs.
  url: https://sentinelone.com/cybersecurity-101/data-and-ai/ai-security-risks
  snippet: Agentic AI with excessive agency gives an agent more tools, access, or autonomy than its task needs.
- OWASP's Top 10 for Agentic Applications 2026 lists agent goal hijacking (ASI01), tool misuse and exploitation (ASI02), identity and privilege abuse (ASI03), memory and context poisoning (ASI06), and insecure inter-agent communication (ASI07).
  url: https://webellian.com/blog/ai-security-owasp-2026-prompt-injection-data-leakage-model-threats
  snippet: These include agent goal hijacking (ASI01), tool misuse and exploitation (ASI02), identity and privilege abuse (ASI03), memory and context poisoning (ASI06), and insecure inter-agent communication (ASI07).
- The most urgent generative AI security risks for 2026 include direct and indirect prompt injection, sensitive data leakage through prompts, shadow AI on personal accounts, data and model poisoning, and agentic AI misuse across multi-step workflows.
  url: https://www.cyberhaven.com/infosec-essentials/what-is-generative-ai-security
  snippet: The most urgent risks for 2026 include:
- Direct and indirect prompt injection
- Sensitive data leakage through prompts
- Shadow AI on personal accounts
- Data and model poisoning
- Supply chain compromise in model dependencies
- Agentic AI misuse across multi-step workflows

## Branch 4 done at 7.7s: 4 findings
Sub-question: How are organizations responding to AI security risks recently, including security frameworks, guardrails, red teaming, and governance policies such as OWASP LLM Top 10 and NIST AI RMF?
- Security teams map AI controls to multiple frameworks: NIST AI RMF for governance, ISO/IEC 42001 for auditable process, and the OWASP Top 10 for LLMs for engineering test cases, with MITRE ATLAS providing the adversary view.
  url: https://mindgard.ai/blog/what-is-ai-security
  snippet: Security teams map controls to all three: NIST AI RMF for governance, ISO/IEC 42001 for auditable process and the OWASP Top 10 for LLMs for engineering test cases. MITRE ATLAS adds the adversary view, cataloguing the tactics and techniques observed against AI systems
- A common recommended approach is to use NIST AI RMF for governance and OWASP for engineering validation, then add internal controls, since neither framework alone covers access control, logging, privacy, and change management.
  url: https://www.ituonline.com/blogs/comparing-ai-model-security-frameworks-best-practices-for-protecting-large-language-models
  snippet: Recommended approach | Use NIST for governance and OWASP for engineering validation, then add internal controls as of August 2026
- OWASP gave AI agents their own Top 10 (ASI01 to ASI10), and MITRE ATLAS added agent techniques, reflecting a 2026 shift in framework releases toward agent-specific risks.
  url: https://www.pillar.security/blog/best-ai-security-frameworks-for-ai-agents-2026
  snippet: OWASP gave agents their own Top 10 (ASI01 to ASI10) and now hands agent risks over to it from the LLM list. MITRE ATLAS added agent techniques such as discovering an agent's runtime capabilities.
- AI red teaming vendors in 2026 map findings to OWASP, MITRE ATLAS and NIST AI RMF, and buyers are advised to check whether a finding can become a runtime guardrail policy.
  url: https://www.pillar.security/blog/best-ai-red-teaming-providers-for-enterprise-ai-agents-and-genai-apps-2026-a-buyers-comparison
  snippet: Compliance teams need OWASP, MITRE ATLAS and NIST AI RMF mapping, and the OWASP LLM Top 10 renumbered in August 2026. | 7 | Does it close into runtime enforcement? | A finding that becomes a guardrail policy is fixed

## Branch 5 done at 11.6s: 4 findings
Sub-question: What criticisms, limitations, or counter-evidence exist about current AI security defenses against prompt injection and agent hijacking, such as claims that guardrails are easily bypassed or that risks are overstated?
- Published research shows adaptive attackers bypassing prompt injection detectors at success rates above 90 percent, and OWASP's 2026 prompt injection entry states no reliable prevention mechanism exists today.
  url: https://hamming.ai/blog/are-guardrails-enough-llm-agent-security
  snippet: OWASP's 2026 prompt injection entry states that no reliable prevention mechanism exists today and that defense is architectural rather than interceptive, and published research shows adaptive attackers bypassing prompt injection detectors at success rates above 90 percent.
- Twelve defenses tested with adaptive adversaries tuned per-defense were all bypassed at over 90% attack success rate, so static test results overstate protection.
  url: https://rubinlake.com/en/technology-radar/ai-security-and-governance/prompt-injection-defenses
  snippet: Static test results overstate protection. Twelve defenses tested with adaptive adversaries tuned per-defense were all bypassed at over 90% attack success rate
- NIST research found a novel agent attack achieved an 81% task-hijacking success rate versus 11% for known baselines, and NIST notes many mitigations are empirical and lack theoretical guarantees.
  url: https://www.prompthalo.ai/feeds/blog/nist-guidance-generative-ai-security-prompt-injection-2024-2025
  snippet: NIST research clocked novel agent attacks at an 81% task-hijacking success rate versus 11% for known baselines
- A guardrail vendor's '99% block rate' claim is statistically weak because the space of possible attack prompts is effectively infinite, so the tested sample is negligible.
  url: https://ai-coding.wiselychen.com/en/openai-dou-dang-bu-zhu-de-gong-ji-ai-an-quan-fang-tan
  snippet: When vendors claim 99% interception, their test sample is statistically negligible. The remaining 1% is still infinite.

Totals: 5/5 branches, 20 findings, 17 distinct urls, 11.6s
