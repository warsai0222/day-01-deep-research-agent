# q3-security

**Question:** What are the most significant AI security risks that have emerged recently, such as prompt injection, agent hijacking and data leaks, and how are organizations responding?

---

# Research Report: AI Security Risks and Organizational Responses

## Summary

Security risks from AI systems have moved from theoretical to documented. The most significant concerns involve prompt injection, where attacker-controlled text overrides an AI system's instructions, and agent hijacking, where that manipulation extends to autonomous tools that send emails, modify files, or call APIs. Sources describe zero-click exploits in widely used enterprise AI assistants that silently exfiltrated data, and a high-severity remote code execution flaw in a coding assistant. The emerging industry response centers on treating external content as untrusted data, enforcing permissions outside the model rather than relying on the model to behave, and adopting risk frameworks such as the OWASP Top 10 for Agentic Applications (2026). The sources reviewed are mostly vendor and consultancy blogs, so the specific statistics should be verified against primary research before being relied on.

## Key Findings

**Prompt injection is the central threat**
- Indirect prompt injection hides malicious instructions in content an AI system retrieves, such as a website, document, email, or knowledge-base entry (Amatas).
- Risk rises sharply when the assistant can call tools or access private data (Amatas).
- Cycode reports that CVE-2025-53773 allowed hidden prompt injection in pull request descriptions to enable remote code execution in GitHub Copilot, with a CVSS score of 9.6.

**Data leaks through AI assistants are already demonstrated**
- The EchoLeak vulnerability in Microsoft 365 Copilot showed that a zero-click prompt injection could access and silently exfiltrate enterprise data, requiring no action from the user (Cycode).

**Agent hijacking expands the impact**
- Autonomous agents can be manipulated into unauthorized actions such as sending emails, deleting files, or making API calls (VoxBooster).
- A VoxBooster statistic claims 74% of multi-tool LLM agents can be hijacked via indirect injection, attributed to ETH Zurich and Carnegie Mellon. This figure could not be verified from the source and should be checked against the original research before citing.
- Exfiltration of sensitive data such as API keys and customer PII during injection tests is also reported, though the specific volume data was not visible in the excerpt.

**Agentic AI introduces a broader risk taxonomy**
- The OWASP Top 10 for Agentic Applications (2026) lists ten risk categories: agent goal hijacking, tool misuse and unintended execution, identity and privilege abuse, missing or weak guardrails, sensitive data disclosure, data poisoning, resource exhaustion, supply chain vulnerabilities, and advanced prompt injection (Elevate Consult).
- Many of these risks compound one another. An agent that is hijacked and holds excessive privileges can cause far more damage than a chatbot that is merely manipulated.

**Organizational responses**
- **Treat external content as data, not authority.** Models should not be trusted to distinguish legitimate instructions from injected ones (Amatas).
- **Enforce permissions outside the model.** Access controls, tool restrictions, and approval gates should be implemented in infrastructure, not in prompts (Amatas).
- **Apply least privilege to agents.** Limiting identity and privilege scope addresses the identity and privilege abuse category in the OWASP framework (Elevate Consult).
- **Adopt structured frameworks.** The OWASP agentic taxonomy is being used to map risks and select security controls (Elevate Consult).
- **Vendor patching and disclosure.** Vulnerabilities such as CVE-2025-53773 and EchoLeak indicate that AI platform vendors are issuing security fixes, though the sources provide limited detail on the speed or scope of these responses.

**Gaps in the available evidence**
- Most sources are vendor or consultancy content with commercial interests in the topic.
- Few sources describe measured adoption rates of defensive controls among organizations, so the extent of real-world response is unclear.
- Statistics such as the 74% hijacking figure need primary-source verification.

## Sources

1. VoxBooster, "Prompt Injection Statistics (2026): 48 Data Points on Indirect Attacks, Data Leaks, and OWASP." https://www.voxbooster.com/blog/prompt-injection-statistics-2026
2. Cycode, "Top AI Security Vulnerabilities in 2026." https://cycode.com/blog/ai-security-vulnerabilities
3. Elevate Consult, "Agentic AI Security Solutions: OWASP 2026 Guide." https://elevateconsult.com/insights/agentic-ai-security-solutions-owasp-2026-guide
4. Amatas, "AI Security in 2026: Key Threats, Risks, and Best Practices." https://amatas.com/blog/ai-security-key-threats-risks-and-best-practices
