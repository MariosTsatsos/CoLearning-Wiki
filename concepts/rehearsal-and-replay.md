# Rehearsal and replay

[Index](../README.md) | [References](../references.md)

**Also called:** pseudo-rehearsal, generative replay, experience replay (related forms).

## Summary

Rehearsal means that, when new information is added, the network is also retrained on some of the previously learned information. Robins (1995) described it as a way to prevent [Catastrophic forgetting](catastrophic-forgetting.md) ([Wikipedia-CI, "Rehearsal"][w-rehearsal]).

## Explanation

- **Pseudo-rehearsal.** Previously learned information may not be available for retraining. The network is then retrained on representations of the earlier data instead of the data themselves ([Wikipedia-CI, "Rehearsal"][w-rehearsal]).
- **Generative replay.** When deep generative models produce the pseudo-data to be rehearsed, the method is called generative replay. Wikipedia reports that it is especially effective when the replay is performed in the hidden layers and not at the input level ([Wikipedia-CI, "Rehearsal"][w-rehearsal]).
- **Biological background.** McClelland et al. (1995) suggested that the hippocampus and the neocortex act as complementary memory systems, with information moved from the first to the second by reactivation or replay ([Wikipedia-CI, "Rehearsal"][w-rehearsal]).
- **Cost.** Recording the data of every task in an episodic memory and replaying them needs an amount of stored memories proportional to the number of tasks. Kirkpatrick et al. call this impractical for large numbers of tasks ([Kirkpatrick2017, p. 3521][k17]).
- **Experience replay in reinforcement learning.** It lets learning in the DQN be based on interleaved and uncorrelated experiences. The EWC agent of Kirkpatrick et al. has memory on two timescales: experience replay over short timescales and [EWC](elastic-weight-consolidation.md) over longer ones ([Kirkpatrick2017, p. 3524][k17]).
- **Large language models.** Ibrahim et al. report that replay of previous data, combined with learning rate re-warming and re-decaying, is sufficient to match full re-training from scratch ([Ibrahim2024, abstract][i24]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Joint training](joint-training.md)
- [Continual learning](continual-learning.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)

## References

- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [permanent link](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Rehearsal with all of the earlier data is the same as [Joint training](joint-training.md).
- Robins (1995) and McClelland et al. (1995) are reported here from Wikipedia. Neither has been read.
- Ibrahim et al. (2024) is cited from its abstract only.

[i24]: https://arxiv.org/abs/2403.08763
[k17]: https://doi.org/10.1073/pnas.1611835114
[w-rehearsal]: https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Rehearsal
