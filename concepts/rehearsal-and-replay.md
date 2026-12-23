# Rehearsal and replay

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Also called** | pseudo-rehearsal, generative replay, experience replay (related forms) |
| **Kind** | Family of methods |
| **Described by** | Robins (1995)[^w-rehearsal] |
| **Addresses** | [Catastrophic forgetting](catastrophic-forgetting.md) |

Rehearsal means that, when new information is added, the network is also retrained on some of the previously learned information. Robins (1995) described it as a way to prevent [catastrophic forgetting](catastrophic-forgetting.md).[^w-rehearsal]

## Details

- **Pseudo-rehearsal.** Previously learned information may not be available for retraining. The network is then retrained on representations of the earlier data instead of the data themselves.[^w-rehearsal]
- **Generative replay.** When deep generative models produce the pseudo-data to be rehearsed, the method is called generative replay. Wikipedia reports that it is especially effective when the replay is performed in the hidden layers and not at the input level.[^w-rehearsal]
- **Biological background.** McClelland et al. (1995) suggested that the hippocampus and the neocortex act as complementary memory systems, with information moved from the first to the second by reactivation or replay.[^w-rehearsal]
- **Cost.** Recording the data of every task in an episodic memory and replaying them needs an amount of stored memories proportional to the number of tasks. Kirkpatrick et al. call this impractical for large numbers of tasks.[^k17-3521]
- **Experience replay in reinforcement learning.** It lets learning in the DQN be based on interleaved and uncorrelated experiences. The EWC agent of Kirkpatrick et al. has memory on two timescales: experience replay over short timescales and [EWC](elastic-weight-consolidation.md) over longer ones.[^k17-3524]
- **Large language models.** Ibrahim et al. report that replay of previous data, combined with learning rate re-warming and re-decaying, is sufficient to match full re-training from scratch.[^i24]
- **With large models.** Gwern argues that a small amount of replay, together with overparameterised models, largely solves catastrophic forgetting.[^ga-catastrophic-forgetting]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is rehearsal?  
  **A:** Retraining the network on some previously learned information when new information is added.
- **Q:** What is generative replay?  
  **A:** Rehearsal in which deep generative models produce the pseudo-data.
- **Q:** Why do Kirkpatrick et al. call replay impractical for many tasks?  
  **A:** The stored memories grow in proportion to the number of tasks.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Joint training](joint-training.md)
- [Continual learning](continual-learning.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Over-parameterisation](over-parameterisation.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Rehearsal with all of the earlier data is the same as [joint training](joint-training.md).
- Robins (1995) and McClelland et al. (1995) are reported here from Wikipedia. Neither has been read.
- Ibrahim et al. (2024) is cited from its abstract only.

## Sources

- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^w-rehearsal]: Wikipedia, "Catastrophic interference", section "Rehearsal". [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Rehearsal)
[^k17-3521]: Kirkpatrick et al. (2017), p. 3521. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3524]: Kirkpatrick et al. (2017), p. 3524. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^i24]: Ibrahim et al. (2024), abstract. [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
[^ga-catastrophic-forgetting]: Gwern, "Guardian Angels", section "Catastrophic Forgetting". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#catastrophic-forgetting)
