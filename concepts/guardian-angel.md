# Guardian angel (personalised language model)

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Also called** | GA |
| **Kind** | Proposal |
| **Proposed by** | Gwern (2025)[^ga-essay] |
| **Builds on** | [Dynamic evaluation](dynamic-evaluation.md), [active learning](active-learning.md), [over-parameterisation](over-parameterisation.md) |

A guardian angel is a personalised language model: a digital twin that emulates one user's values and preferences instead of acting as a generic assistant.[^ga-opening] The aim is a system trained on all available data about one user, which makes fewer errors and handles only what that user would endorse.[^ga-guardian-angels] It is the frame in which Gwern discusses [continual learning](continual-learning.md) for language models.

## What is wrong with chatbots, according to the essay

- The essay lists multiple problems: mode collapse, laziness, brittleness, over-helpfulness and amnesia.[^ga-chatbot-problems]
- **Mode collapse.** Post-training, especially RLHF, collapses creativity by optimising for lowest-common-denominator preferences.[^ga-mode-collapse]
- **Laziness.** On tasks without verifiable rewards, chatbots default to fast, low-effort reasoning.[^ga-laziness]
- **Brittleness.** Context windows cannot hold a lifetime of relevant data, and RAG is only a partial workaround.[^ga-brittle-because-fast]
- **Over-helpfulness.** Generic helpfulness makes chatbots exploitable, because the model does not care who is calling it.[^ga-too-helpful]
- **Amnesia.** Corrections do not feed back into frozen weights, so hours of feedback are lost.[^ga-amnesiac]

## The proposed fixes

- Online learning, active querying, personalisation and fine-tuning, in place of a single universal persona.[^ga-essay]
- [Cooperative inverse reinforcement learning](cooperative-inverse-reinforcement-learning.md) as the setting.[^ga-cooperative-rl]
- [Dynamic evaluation](dynamic-evaluation.md) as the way to learn online.[^ga-cooperative-rl]
- A small amount of replay and [over-parameterised](over-parameterisation.md) models against [catastrophic forgetting](catastrophic-forgetting.md).[^ga-catastrophic-forgetting]
- [Active learning](active-learning.md) to choose which questions to ask the user.[^ga-active-learning]

## Principles

- Three core principles: enhancement, not replacement; mental sovereignty; and self-actualisation of the principal.[^ga-principles]
- Seven goals that a guardian angel project should avoid: low latency, low cost, early profitability, engagement, demo appeal, public benchmarks and brand safety.[^ga-anti-principles]

## Cost

- Dynamic evaluation costs over 3 times normal use, and a three-model ensemble over 6 times.[^ga-cost]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is a guardian angel in Gwern's essay?  
  **A:** A personalised language model that emulates one user's values and preferences.
- **Q:** Name the five chatbot problems the essay lists.  
  **A:** Mode collapse, laziness, brittleness, over-helpfulness and amnesia.
- **Q:** What are the three core principles?  
  **A:** Enhancement, not replacement; mental sovereignty; self-actualisation of the principal.

## See also

- [Continual learning](continual-learning.md)
- [Dynamic evaluation](dynamic-evaluation.md)
- [Cooperative inverse reinforcement learning](cooperative-inverse-reinforcement-learning.md)
- [Fine-tuning versus in-context learning](fine-tuning-versus-in-context-learning.md)
- [Over-parameterisation](over-parameterisation.md)
- [Active learning](active-learning.md)
- [Catastrophic forgetting](catastrophic-forgetting.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Principal:** the one user the model works for.
- **RLHF:** reinforcement learning from human feedback.
- **RAG:** retrieval-augmented generation, which looks up stored text and puts it into the context.
- This entry rests on one source. The essay was read through a tool that returns a summary of the page, and each statement here was then checked against the page in a second pass. The last 8% of the page, after the section "Data Augmentation", was not read.

## Sources

- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^ga-essay]: Gwern, "Guardian Angels". [gwern.net/guardian-angel](https://gwern.net/guardian-angel)
[^ga-opening]: Gwern, "Guardian Angels", opening. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)
[^ga-guardian-angels]: Gwern, "Guardian Angels", section "Guardian Angels". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#guardian-angels)
[^ga-chatbot-problems]: Gwern, "Guardian Angels", section "Chatbot Problems". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#chatbot-problems)
[^ga-mode-collapse]: Gwern, "Guardian Angels", section "Mode-Collapse". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#mode-collapse)
[^ga-laziness]: Gwern, "Guardian Angels", section "Laziness". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#laziness)
[^ga-brittle-because-fast]: Gwern, "Guardian Angels", section "Brittle Because Fast". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#brittle-because-fast)
[^ga-too-helpful]: Gwern, "Guardian Angels", section "Too Helpful". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#too-helpful)
[^ga-amnesiac]: Gwern, "Guardian Angels", section "Amnesiac". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#amnesiac)
[^ga-cooperative-rl]: Gwern, "Guardian Angels", section "Cooperative RL". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cooperative-rl)
[^ga-catastrophic-forgetting]: Gwern, "Guardian Angels", section "Catastrophic Forgetting". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#catastrophic-forgetting)
[^ga-active-learning]: Gwern, "Guardian Angels", section "Active Learning". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#active-learning)
[^ga-principles]: Gwern, "Guardian Angels", section "Principles". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#principles)
[^ga-anti-principles]: Gwern, "Guardian Angels", section "Anti-Principles". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#anti-principles)
[^ga-cost]: Gwern, "Guardian Angels", section "Cost". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cost)
