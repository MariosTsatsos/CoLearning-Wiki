# Over-parameterisation

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Property of a model |

Gwern argues that sample efficiency can be an order of magnitude higher than under compute-optimal scaling, through overparameterisation and heavy regularisation.[^ga-over-parameterizing]

## Details

- **How.** The essay calls adding parameters the simplest and easiest way.[^ga-over-parameterizing]
- **Extremely large language models.** Extremely overparameterised, heavily regularised language models could achieve far greater sample efficiency and adversarial robustness.[^ga-extremely-large-lms]
- **Against forgetting.** The essay says [catastrophic forgetting](catastrophic-forgetting.md) is largely solved by a small amount of replay together with overparameterised models.[^ga-catastrophic-forgetting]
- **The same idea in EWC.** Many configurations of the parameters give the same performance, so a solution for task B is likely to lie close to the solution found for task A.[^k17-3522] See [elastic weight consolidation (EWC)](elastic-weight-consolidation.md).

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What does the essay call the simplest and easiest way to gain sample efficiency?  
  **A:** Adding parameters.
- **Q:** Which two things together does Gwern say largely solve catastrophic forgetting?  
  **A:** A small amount of replay and overparameterised models.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Dynamic evaluation](dynamic-evaluation.md)
- [Guardian angel (personalised language model)](guardian-angel.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Over-parameterised:** a model with more adjustable numbers than the data strictly need.
- **Sample efficiency:** how much a model learns from each example.
- **Regularisation:** any pressure in training that keeps the weights from fitting noise.
- Placing the EWC argument next to Gwern's is Claude's link. The two sources do not cite each other here.

## Sources

- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^ga-over-parameterizing]: Gwern, "Guardian Angels", section "Over-Parameterizing". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#over-parameterizing)
[^ga-extremely-large-lms]: Gwern, "Guardian Angels", section "Extremely Large LMs". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#extremely-large-lms)
[^ga-catastrophic-forgetting]: Gwern, "Guardian Angels", section "Catastrophic Forgetting". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#catastrophic-forgetting)
[^k17-3522]: Kirkpatrick et al. (2017), p. 3522. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
