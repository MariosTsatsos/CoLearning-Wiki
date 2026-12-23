# Joint training

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Also called** | multitask learning |
| **Kind** | Training regime |
| **Needs old data** | Yes[^lh-2] |

In joint training, all parameters are optimised together on the data of all tasks, for example by interleaving samples from each task.[^lh-1] Forgetting does not occur, because the weights can be jointly optimised for performance on all tasks.[^k17-3521]

## Details

- **Reference point.** Li and Hoiem treat its performance as an upper bound on what their method, [Learning without Forgetting (LwF)](learning-without-forgetting.md), can achieve.[^lh-1]
- **Their comparison table (Fig. 1).** Joint training: new task performance best, original task performance good, training efficiency slow, testing efficiency fast, storage requirement large, requires previous task data yes.[^lh-2]
- **Drawbacks.** It becomes increasingly cumbersome as more tasks are learned, and it is not possible if the training data of previously learned tasks are unavailable.[^lh-1]
- **Tasks that arrive in sequence.** Multitask learning can then be used only if the data are recorded by an episodic memory system and replayed to the network during training.[^k17-3521] See [rehearsal and replay](rehearsal-and-replay.md).
- **Large language models.** Full re-training from scratch on all available data is the baseline that the continual pre-training of Ibrahim et al. is measured against.[^i24]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is joint training?  
  **A:** Optimising all parameters together on the data of all tasks, for example by interleaving samples.
- **Q:** Why is it not always possible?  
  **A:** It needs the training data of the earlier tasks, which may be unavailable.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Continual learning](continual-learning.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Kirkpatrick et al. use the name "multitask learning paradigm" and Li and Hoiem use "joint training". Treating the two as one entry is Claude's choice.
- Ibrahim et al. (2024) is cited from its abstract only.

## Sources

- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem (2018), "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^lh-2]: Li and Hoiem (2018), p. 2. [arXiv:1606.09282v3, page 2](https://arxiv.org/pdf/1606.09282v3#page=2)
[^lh-1]: Li and Hoiem (2018), p. 1. [arXiv:1606.09282v3, page 1](https://arxiv.org/pdf/1606.09282v3#page=1)
[^k17-3521]: Kirkpatrick et al. (2017), p. 3521. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^i24]: Ibrahim et al. (2024), abstract. [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
