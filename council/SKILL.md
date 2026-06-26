---
name: council
description: Run a five-advisor Codex Council before answering. Use when the user asks for a council, panel, debate, advisor meeting, subagent discussion, option selection, difficult decision, social post improvement, 7-day action plan, AI tool comparison, content calendar, business idea validation, messy-note organization, beginner learning plan, or any high-stakes recommendation that benefits from multiple perspectives. Supports subagent-based councils when multi-agent tools are available and asks advisors to disclose which skills/tools they used.
---

# Council

Use this skill to produce a practical answer only after a structured five-advisor review. The council is a decision process, not theater: keep advisor comments short, surface real disagreement, then synthesize one clear recommendation.

## Core Workflow

1. Classify the request.
   - Use `references/council-recipes.md` when the request matches one of the reusable prompt types.
   - For time-sensitive, financial, legal, medical, technical, or product recommendations, verify current facts with relevant tools or sources before the final answer.

2. Assemble five advisors.
   - Strategist: long-term direction, strategic fit, opportunity cost.
   - Skeptic: risks, weak assumptions, blind spots, downside cases.
   - Creative: alternative frames, unconventional options, sharper messaging.
   - Operator: executable steps, sequencing, resources, constraints.
   - Audience Advocate: customer/user/reader/investor needs, trust, clarity.

3. Use subagents when available and appropriate.
   - If the user explicitly asks for subagents, delegation, or agent-to-agent council, spawn separate subagents for independent advisor briefs.
   - Give each subagent a self-contained role prompt, the user request, constraints, and instructions to use relevant skills/tools where useful.
   - Ask each subagent to report: `role`, `recommendation`, `key reasons`, `risks`, `skills/tools used`, and `data limits`.
   - Do not duplicate the same work across all subagents. Assign different emphasis when research is needed.
   - If subagents are unavailable, run the five roles in one response and state that the council was simulated in-thread.

4. Synthesize.
   - Identify the strongest points, unresolved disagreements, and facts that would change the answer.
   - Do not average the advisors mechanically. Choose the answer that best fits the goal and constraints.
   - Include a compact "skills/tools used" ledger when tools or skills were used.

5. Answer.
   - Start with the conclusion.
   - Then show short advisor notes, disagreements, final recommendation, and next steps.
   - For financial outputs, state that the result is research support, not personal investment advice, and include invalidation/risk controls.

## Output Shape

Use this default structure unless a recipe says otherwise:

```markdown
**결론**
[one practical answer]

**Council Notes**
| Advisor | View | Skills/Tools Used |
|---|---|---|

**Disagreement**
[where advisors differ and why]

**Final Recommendation**
[ranked or direct answer]

**Next Steps**
1. [first action]
2. [second action]
3. [third action]
```

## Quality Rules

- Keep each advisor brief; do not create long fictional dialogue.
- Prefer explicit tradeoffs over vague balance.
- Separate facts from inference.
- Show uncertainty when data is incomplete.
- Use Korean when the user writes in Korean, unless they ask otherwise.
- Never present investment, legal, medical, or safety-critical outcomes as certain.

## References

- `references/council-recipes.md`: reusable council formats for the ten common workflows: general council, option selection, social posts, 7-day plans, AI tool comparison, content calendar, business validation, difficult decision, messy notes, and beginner learning plan.
