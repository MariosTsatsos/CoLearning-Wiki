# Learning without Forgetting (LwF)

[Index](../README.md) | [References](../references.md)

## Summary

Learning without Forgetting (LwF) adds new capabilities to a convolutional neural network using only the data of the new task, while preserving the original capabilities ([LiHoiem2018, p. 1][lh-p1]). It keeps the network's outputs for the old tasks close to what they were, measured on the new task's images ([LiHoiem2018, p. 4][lh-p4]). It addresses [Catastrophic forgetting](catastrophic-forgetting.md) when the old training data are unavailable.

## Explanation

### Setting

- The network has shared parameters θs, task-specific parameters for the old tasks θo, and randomly initialised task-specific parameters for the new task θn ([LiHoiem2018, p. 1][lh-p1]).

### The common alternatives and their drawbacks

| Method | What changes | Drawback | Source |
|---|---|---|---|
| Feature extraction | θs and θo unchanged; layer outputs used as features to train θn | Typically underperforms on the new task | ([LiHoiem2018, p. 1][lh-p1]) |
| Fine-tuning | θs and θn optimised for the new task, θo fixed | Degrades performance on previously learned tasks | ([LiHoiem2018, p. 1][lh-p1]) |
| [Joint training](joint-training.md) | θs, θo and θn optimised together | Needs the old data; increasingly cumbersome as tasks are added | ([LiHoiem2018, p. 1][lh-p1]) |

### Procedure

1. Record the responses y_o of the original network on each new-task image, for the old-task outputs ([LiHoiem2018, p. 4][lh-p4]).
2. Add output nodes for each new class, with randomly initialised weights θn ([LiHoiem2018, p. 4][lh-p4]).
3. Warm-up step: freeze θs and θo and train θn to convergence ([LiHoiem2018, p. 4][lh-p4]).
4. Joint-optimise step: train all of θs, θo and θn until convergence ([LiHoiem2018, p. 4][lh-p4]).

### Losses

- **New task:** the multinomial logistic loss ([LiHoiem2018, p. 4][lh-p4]).
- **Old tasks:** the [Knowledge Distillation](knowledge-distillation.md) loss, a modified cross-entropy loss that increases the weight for smaller probabilities. The temperature is T = 2, chosen by grid search on a held-out set ([LiHoiem2018, p. 4][lh-p4]).
- **Regularisation:** a weight decay of 0.0005 ([LiHoiem2018, p. 4][lh-p4]).

### What the authors claim

- LwF outperforms feature extraction and fine-tuning on the new task, and greatly outperforms the fine-tuned shared parameters on the old task ([LiHoiem2018, p. 2][lh-p2]).
- Training is faster than joint training and only slightly slower than fine-tuning ([LiHoiem2018, p. 2][lh-p2]).
- Once a task is learned, its training data do not need to be retained ([LiHoiem2018, p. 2][lh-p2]).
- The method can be seen as a combination of Distillation Networks and fine-tuning ([LiHoiem2018, p. 2][lh-p2]).

### Caveat stated by the authors

- The images of the new task may be a poor sampling of the original task's domain ([LiHoiem2018, p. 2][lh-p2]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Knowledge distillation](knowledge-distillation.md)
- [Joint training](joint-training.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Continual learning](continual-learning.md)

## References

- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem, "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Convolutional neural network (CNN):** a network type used for images.
- **Temperature T:** a number that flattens the output probabilities before they are compared, so that small probabilities count for more.
- The page numbers refer to the arXiv version of 14 Feb 2017, which is the file in the Zotero storage folder.

[lh-p1]: https://arxiv.org/pdf/1606.09282v3#page=1
[lh-p2]: https://arxiv.org/pdf/1606.09282v3#page=2
[lh-p4]: https://arxiv.org/pdf/1606.09282v3#page=4
