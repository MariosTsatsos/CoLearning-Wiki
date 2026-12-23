# Learning without Forgetting (LwF)

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Method |
| **Proposed by** | Li and Hoiem[^lh-1] |
| **Addresses** | [Catastrophic forgetting](catastrophic-forgetting.md) |
| **Needs old data** | No[^lh-2] |

Learning without Forgetting (LwF) adds new capabilities to a convolutional neural network using only the data of the new task, while preserving the original capabilities.[^lh-1] It keeps the network's outputs for the old tasks close to what they were, measured on the new task's images.[^lh-4] It addresses [catastrophic forgetting](catastrophic-forgetting.md) when the old training data are unavailable.

## Setting

- The network has shared parameters θs, task-specific parameters for the old tasks θo, and randomly initialised task-specific parameters for the new task θn.[^lh-1]

## The common alternatives and their drawbacks

| Method | What changes | Drawback | Source |
|---|---|---|---|
| Feature extraction | θs and θo unchanged; layer outputs used as features to train θn | Typically underperforms on the new task | [^lh-1] |
| Fine-tuning | θs and θn optimised for the new task, θo fixed | Degrades performance on previously learned tasks | [^lh-1] |
| [Joint training](joint-training.md) | θs, θo and θn optimised together | Needs the old data; increasingly cumbersome as tasks are added | [^lh-1] |

## Procedure

1. Record the responses y_o of the original network on each new-task image, for the old-task outputs.[^lh-4]
2. Add output nodes for each new class, with randomly initialised weights θn.[^lh-4]
3. Warm-up step: freeze θs and θo and train θn to convergence.[^lh-4]
4. Joint-optimise step: train all of θs, θo and θn until convergence.[^lh-4]

## Losses

- **New task:** the multinomial logistic loss.[^lh-4]
- **Old tasks:** the [Knowledge Distillation](knowledge-distillation.md) loss, a modified cross-entropy loss that increases the weight for smaller probabilities. The temperature is T = 2, chosen by grid search on a held-out set.[^lh-4]
- **Regularisation:** a weight decay of 0.0005.[^lh-4]

## What the authors claim

- LwF outperforms feature extraction and fine-tuning on the new task, and greatly outperforms the fine-tuned shared parameters on the old task.[^lh-2]
- Training is faster than joint training and only slightly slower than fine-tuning.[^lh-2]
- Once a task is learned, its training data do not need to be retained.[^lh-2]
- The method can be seen as a combination of Distillation Networks and fine-tuning.[^lh-2]

## Caveat stated by the authors

- The images of the new task may be a poor sampling of the original task's domain.[^lh-2]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** Which data does LwF need?  
  **A:** Only the data of the new task.
- **Q:** What is recorded before training starts?  
  **A:** The original network's responses on each new-task image.
- **Q:** Which loss keeps the old-task outputs in place?  
  **A:** The Knowledge Distillation loss, with temperature T = 2.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Knowledge distillation](knowledge-distillation.md)
- [Joint training](joint-training.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Continual learning](continual-learning.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Convolutional neural network (CNN):** a network type used for images.
- **Temperature T:** a number that flattens the output probabilities before they are compared, so that small probabilities count for more.
- The page numbers refer to the arXiv version of 14 Feb 2017, which is the version that was read.

## Sources

- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem (2018), "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^lh-1]: Li and Hoiem (2018), p. 1. [arXiv:1606.09282v3, page 1](https://arxiv.org/pdf/1606.09282v3#page=1)
[^lh-2]: Li and Hoiem (2018), p. 2. [arXiv:1606.09282v3, page 2](https://arxiv.org/pdf/1606.09282v3#page=2)
[^lh-4]: Li and Hoiem (2018), p. 4. [arXiv:1606.09282v3, page 4](https://arxiv.org/pdf/1606.09282v3#page=4)
