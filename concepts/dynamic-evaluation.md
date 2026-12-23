# Dynamic evaluation

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Method |
| **Cost** | Over 3 times normal use[^ga-cost] |

Dynamic evaluation is next-token training on new data on the fly, while the model is in use. Gwern proposes it as the way to give a language model online learning.[^ga-cooperative-rl]

## Details

- **Trade-off.** The essay describes a three-way trade-off between model size, context size and neuroplasticity.[^ga-cooperative-rl]
- **Where it helps most.** The more the user's distribution diverges from the training distribution, the more beneficial it is.[^ga-cooperative-rl]
- **Forgetting.** Larger models have spare capacity, so dynamic evaluation will not necessarily degrade the original model's capabilities, such as instruction-following or coding.[^ga-catastrophic-forgetting] See [catastrophic forgetting](catastrophic-forgetting.md).
- **Cost.** Dynamic evaluation costs over 3 times normal use.[^ga-cost]
- **Works named in the essay.** Krause et al., "Dynamic Evaluation of Transformer Language Models" (2019), and Rannen-Triki et al., "Revisiting Dynamic Evaluation" (2024).[^ga-cooperative-rl]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is dynamic evaluation?  
  **A:** Next-token training on new data on the fly, while the model is in use.
- **Q:** When is it most beneficial?  
  **A:** When the user's distribution diverges most from the training distribution.
- **Q:** What does it cost, according to the essay?  
  **A:** Over 3 times normal use.

## See also

- [Continual learning](continual-learning.md)
- [Guardian angel (personalised language model)](guardian-angel.md)
- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Fine-tuning versus in-context learning](fine-tuning-versus-in-context-learning.md)
- [Over-parameterisation](over-parameterisation.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Next-token training:** adjusting the weights so that the model predicts the next piece of text better.
- **Neuroplasticity:** used here for how readily the weights change.
- This entry rests on the Gwern essay only. The two papers it names have not been read.

## Sources

- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^ga-cost]: Gwern, "Guardian Angels", section "Cost". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cost)
[^ga-cooperative-rl]: Gwern, "Guardian Angels", section "Cooperative RL". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cooperative-rl)
[^ga-catastrophic-forgetting]: Gwern, "Guardian Angels", section "Catastrophic Forgetting". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#catastrophic-forgetting)
