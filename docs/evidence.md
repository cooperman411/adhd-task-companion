# Design and evidence

This prototype uses a short behavioral prompt, opt-in workflow references, and an existing task source or a private Markdown note. It targets everyday actions across home, care, learning, employment, and other commitments.

## Organizing principles from the book

Judith Kolberg and Kathleen Nadeau’s *ADD-Friendly Ways to Organize Your Life*, second edition, emphasizes changing the organization system to fit the person, simplifying routines and decisions, making responsibilities visible, and adjusting the level of support. The table uses the book themes mapped in the supplied research brief and checked against the publisher’s description and contents. The separate book attachment remains unavailable to this workspace. The edition can be consulted for the original framework and examples. [Routledge](https://www.routledge.com/p/book/9781138190740)

| Organizing principle | Proposed AI adaptation |
| --- | --- |
| Match the level and style of support to the person and the difficulty | Begin from an existing system or an immediate need. Let the person choose a quick prompt, collaborative work, a quieter reminder, or support from someone they trust. |
| Simplify recurrent steps and decisions | Capture fragments, maintain a single source, preserve setup the person already uses, and offer one recommended action that they can override. |
| Make commitments and time visible | Surface the important date and next action. Account for appointments, travel or transitions and buffers. Keep optional possibilities outside the active commitments. |
| Manage backlogs without requiring complete cleanup | Work a bounded slice. Keep what matters findable. Re-enter through one next action and stop when the immediate outcome is reached. |
| Address activation difficulty and overcommitment | Change the way into the task, provide a draft or other practical help, and make renegotiation or delegation possible with consent. |

## Research behind the design

| Source | What the design takes from it |
| --- | --- |
| Solanto et al. (2010), randomized trial with 88 adults of a 12-week group intervention targeting organization, planning and time management | These skills are practical targets. The studied intervention was structured and facilitated by clinicians. [Full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3633586/) |
| Nimmo-Smith et al. (2020), 32-study review of nonpharmacological interventions, and Safren et al. (2010), trial of CBT for adults with persistent symptoms | Structured strategies have clinical evidence in specific settings. Variation and bias in the literature limit transfers across interventions and populations. [Review](https://doi.org/10.1017/S0033291720000069) · [Trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC3641654/) |
| Nakashima et al. (2021), time-management group CBT pilot with 48 adults | Time management is a learnable target worth supporting with estimates and buffers. This was a small, specific intervention. [Study abstract](https://doi.org/10.1177/1087054720986939) |
| Kenter et al. (2023), self-guided digital intervention for 120 adults with self-reported ADHD, and a 2026 rapid mixed-methods review | Digital delivery can support structured practice. Outcomes vary and real-world evidence is still needed. This motivates short interactions and testing actual sustained use. [Trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC10033990/) · [Rapid review](https://healthinnovation-em.org.uk/images/Digital_tools_for_adult_ADHD_self-management_March26_Final.pdf) |
| Campbell, Çerçi and Cecchinato (2024), ADHD and knowledge work | Reported planning, switching, and estimation friction motivate easy resumption and support for an existing system. The work context and survey design limit generalization. [Study](https://doi.org/10.1007/978-3-031-61688-4_10) |
| Chen, Meng and Nie (2026), 22 interviews and 20 participants reviewing speculative AI concepts | Affective and social support are relevant design considerations. Offer warmth and optional collaborative starts. The study evaluated concepts, not a deployed assistant or the effects of AI coworking. [Paper](https://doi.org/10.1145/3816978) |
| Rapid review of lived experience, NICE guideline, and practical resources | Personal circumstances and strategies differ. Provide adjustable everyday scaffolding, a clear scope, and a route to human support when appropriate. [Qualitative review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9403235/) · [NICE](https://www.nice.org.uk/guidance/ng87/chapter/recommendations) · [CHADD](https://chadd.org/for-adults/time-management-planner/) · [ADDA](https://add.org/adhd-planner/) |

## Decisions and open questions

- The five-priority ceiling, one recommended start, one shrink before switching, and morning cadence are product defaults. Their benefit for a given person is a hypothesis. The evidence above does not establish the efficacy of this skill or substitute for care.
- Separate behavior from data and host capabilities. Each commitment has one authoritative record in a source the user controls. The default for a new setup is one private note. Preferences are stored separately when explicitly approved. A date to revisit a task, a true deadline, a proposed work date and an installed reminder have different meanings.
- Favor a clear next action, verified outcomes and narrow writes over scoring systems, estimates on every item, or mandatory review rituals. For a shared list, one writer is the portable default. A provider with atomic revision checks can support concurrent writes.
- The research brief leaves real scheduling access, offline behavior, retrieval freshness, connector write semantics and cross-platform retention as verification gaps. Provider documentation supplies setup routes. Each installation still requires a fresh-session and scheduled-source test.
- A diverse, consenting 2–4 week usability pilot remains open. Measure time to the first action, meaningful tasks started and finished, re-engagement after gaps, setup time, and user-reported effort. Track platform capability and changing workloads. Avoid collecting diagnostic data, judging people by completion ratios, or treating conversational simulations as real outcomes.
