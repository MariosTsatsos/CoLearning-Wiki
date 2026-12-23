# Joint training

[Index](../README.md) | [References](../references.md)

**Also called:** multitask learning.

## Summary

In joint training, all parameters are optimised together on the data of all tasks, for example by interleaving samples from each task ([LiHoiem2018, p. 1][lh-p1]). Forgetting does not occur, because the weights can be jointly optimised for performance on all tasks ([Kirkpatrick2017, p. 3521][k17]).

## Explanation

- **Reference point.** Li and Hoiem treat its performance as an upper bound on what their method, [Learning without Forgetting (LwF)](learning-without-forgetting.md), can achieve ([LiHoiem2018, p. 1][lh-p1]).
- **Their comparison table (Fig. 1).** Joint training: new task performance best, original task performance good, training efficiency slow, testing efficiency fast, storage requirement large, requires previous task data yes ([LiHoiem2018, p. 2][lh-p2]).
- **Drawbacks.** It becomes increasingly cumbersome as more tasks are learned, and it is not possible if the training data of previously learned tasks are unavailable ([LiHoiem2018, p. 1][lh-p1]).
- **Tasks that arrive in sequence.** Multitask learning can then be used only if the data are recorded by an episodic memory system and replayed to the network during training ([Kirkpatrick2017, p. 3521][k17]). See [Rehearsal and replay](rehearsal-and-replay.md).
- **Large language models.** Full re-training from scratch on all available data is the baseline that the continual pre-training of Ibrahim et al. is measured against ([Ibrahim2024, abstract][i24]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Continual learning](continual-learning.md)

## References

- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem, "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Kirkpatrick et al. use the name "multitask learning paradigm" and Li and Hoiem use "joint training". Treating the two as one entry is Claude's choice.
- Ibrahim et al. (2024) is cited from its abstract only.

[i24]: https://arxiv.org/abs/2403.08763
[k17]: https://doi.org/10.1073/pnas.1611835114
[lh-p1]: https://arxiv.org/pdf/1606.09282v3#page=1
[lh-p2]: https://arxiv.org/pdf/1606.09282v3#page=2
