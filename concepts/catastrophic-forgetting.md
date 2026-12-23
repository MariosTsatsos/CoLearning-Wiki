# Catastrophic forgetting

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Also called** | catastrophic interference |
| **Kind** | Problem |
| **Term coined by** | McCloskey and Cohen (1989)[^w-discovery] |
| **Countered by** | [EWC](elastic-weight-consolidation.md), [LwF](learning-without-forgetting.md), [rehearsal](rehearsal-and-replay.md), [joint training](joint-training.md) |

Catastrophic forgetting is the abrupt loss of what a neural network learned earlier when it is trained on something new.[^w][^k17-3521] It appears when tasks are trained one after another: the weights that matter for task A are changed to meet the objectives of task B.[^k17-3521] It does not appear when data from all tasks are interleaved during training, because the weights can then be optimised jointly for all tasks.[^k17-3521] It is the main obstacle to [continual learning](continual-learning.md).

## Where the term comes from

- McCloskey and Cohen (1989) coined the term "catastrophic interference". Ratcliff (1990) also brought the problem to attention.[^w-discovery]
- Their first experiment, as Wikipedia reports it: a standard backpropagation network learned 17 single-digit "ones" addition problems, then 17 "twos" problems. After one learning trial on the twos, it could no longer answer the ones problems properly.[^w-discovery]
- Wikipedia files the problem under the [stability-plasticity dilemma](stability-plasticity-dilemma.md): building a network that is sensitive to new information but not disrupted by it.[^w]
- Kirkpatrick et al. write that, until their work, it had been widely thought that "catastrophic forgetting is an inevitable feature of connectionist models".[^k17-3521-abstract]

## Why it happens

- Learning a task means adjusting the weights and biases θ. Gradient steps taken for task B alone minimise the loss of task B and destroy what was learned for task A.[^k17-3522-fig1]
- In fine-tuning, the shared parameters change while nothing in the training signal speaks for the old task's own output parameters, so performance on previously learned tasks degrades.[^lh-1]

## How it shows up in experiments

- Plain stochastic gradient descent (SGD) on a sequence of permuted-MNIST tasks shows catastrophic forgetting (Fig. 3A). The forgetting of task A grows with more training time and with further tasks.[^k17-3523]
- A fixed quadratic constraint on every weight (L2 regularisation) protects task A, but then task B cannot be learned properly, because all weights are protected equally.[^k17-3523]
- In the post-training of large language models, Piskorz et al. measure it as the decrease in the mean score across seven out-of-distribution benchmarks from before to after training.[^p26-4]

## Why not simply retrain on everything

- [Joint training](joint-training.md) on the data of all tasks is the reference point. Li and Hoiem treat its performance as an upper bound for their method, but it needs the old data.[^lh-1]
- Old data may be "unrecorded, proprietary, or simply too cumbersome to use".[^lh-1]
- Replaying stored data from every task needs an amount of stored memories proportional to the number of tasks.[^k17-3521]

## What the sources use against it

| Approach | Idea | Source |
|---|---|---|
| [Joint training](joint-training.md), multitask learning | Interleave data from all tasks during training. | [^k17-3521][^lh-1] |
| [Rehearsal, pseudo-rehearsal, generative replay](rehearsal-and-replay.md) | Retrain on some of the earlier information (Robins 1995), or on generated stand-ins for it when the earlier data are not available. | [^w-rehearsal] |
| [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md) | A quadratic penalty keeps each weight near its task-A value, weighted by the diagonal of the Fisher information matrix F: `L(θ) = L_B(θ) + Σ_i (λ/2) F_i (θ_i − θ*_A,i)²`. | [^k17-3522-eq3] |
| [Learning without Forgetting (LwF)](learning-without-forgetting.md) | Uses only new-task data. Record the original network's responses on the new-task images, then train so that the old-task outputs stay close to those records, with the [Knowledge Distillation](knowledge-distillation.md) loss. | [^lh-1][^lh-4] |
| Lower learning rate | Mean out-of-distribution performance changed by at most 1.3 percentage points at the lower learning rate and dropped by 11.2 to 14.0 points at the higher one. | [^p26-5] |

## Open point in the sources

- [On-policy learning](on-policy-and-off-policy-learning.md) has been argued to reduce or prevent catastrophic forgetting. Piskorz et al. cite Shenfeld et al. (2025), Chen et al. (2025) and Shenfeld et al. (2026) for this claim.[^p26-1]
- In their controlled distillation comparison, on-policy rollouts gave no consistent advantage in forgetting, and "learning rate largely governs forgetting and sparsity".[^p26-6]
- Gwern argues that the problem is largely solved by a small amount of replay together with [overparameterised](over-parameterisation.md) models.[^ga-catastrophic-forgetting]

## Biology

- Humans and other animals appear able to learn continually. Kirkpatrick et al. report evidence that the mammalian brain may avoid catastrophic forgetting by protecting previously acquired knowledge in neocortical circuits, and they build EWC as an analogue of this task-specific synaptic consolidation.[^k17-3521]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is catastrophic forgetting?  
  **A:** The abrupt loss of what a network learned earlier when it is trained on something new.
- **Q:** Why does training on task B damage task A?  
  **A:** The weights that matter for task A are changed to meet the objectives of task B.
- **Q:** Who coined the term "catastrophic interference"?  
  **A:** McCloskey and Cohen (1989).

## See also

- [Continual learning](continual-learning.md)
- [Stability-plasticity dilemma](stability-plasticity-dilemma.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Joint training](joint-training.md)
- [Knowledge distillation](knowledge-distillation.md)
- [On-policy and off-policy learning](on-policy-and-off-policy-learning.md)
- [Machine unlearning](machine-unlearning.md)
- [Over-parameterisation](over-parameterisation.md)
- [Dynamic evaluation](dynamic-evaluation.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Weight:** one adjustable number inside the network.
- **Task:** one job with its own data, for example one game or one set of classes.
- **Fine-tuning:** continuing the training of an already trained network on new data.
- **Out-of-distribution:** data unlike what the model was just trained on.
- The account of McCloskey and Cohen (1989) above is second-hand, taken from Wikipedia. The chapter itself has not been read: no copy of it was available.
- The link to [machine unlearning](machine-unlearning.md) is a suggestion: there, forgetting is the aim, and here it is the failure.

## Sources

- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem (2018), "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)
- [Piskorz2026](../references.md#piskorz2026): Piskorz et al. (2026), "On-Policy or Off-Policy Learning? A Systematic Study of Distillation Dynamics". [arXiv:2609.35259v1](https://arxiv.org/abs/2609.35259v1)
- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^w-discovery]: Wikipedia, "Catastrophic interference", section "Discovery". [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Discovery)
[^w]: Wikipedia, "Catastrophic interference", lead section. [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)
[^k17-3521]: Kirkpatrick et al. (2017), p. 3521. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3521-abstract]: Kirkpatrick et al. (2017), p. 3521, abstract. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3522-fig1]: Kirkpatrick et al. (2017), p. 3522, Fig. 1. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^lh-1]: Li and Hoiem (2018), p. 1. [arXiv:1606.09282v3, page 1](https://arxiv.org/pdf/1606.09282v3#page=1)
[^k17-3523]: Kirkpatrick et al. (2017), p. 3523. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^p26-4]: Piskorz et al. (2026), p. 4. [arXiv:2609.35259v1, page 4](https://arxiv.org/pdf/2609.35259v1#page=4)
[^w-rehearsal]: Wikipedia, "Catastrophic interference", section "Rehearsal". [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Rehearsal)
[^k17-3522-eq3]: Kirkpatrick et al. (2017), p. 3522, Eq. 3. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^lh-4]: Li and Hoiem (2018), p. 4. [arXiv:1606.09282v3, page 4](https://arxiv.org/pdf/1606.09282v3#page=4)
[^p26-5]: Piskorz et al. (2026), p. 5. [arXiv:2609.35259v1, page 5](https://arxiv.org/pdf/2609.35259v1#page=5)
[^p26-1]: Piskorz et al. (2026), p. 1. [arXiv:2609.35259v1, page 1](https://arxiv.org/pdf/2609.35259v1#page=1)
[^p26-6]: Piskorz et al. (2026), p. 6. [arXiv:2609.35259v1, page 6](https://arxiv.org/pdf/2609.35259v1#page=6)
[^ga-catastrophic-forgetting]: Gwern, "Guardian Angels", section "Catastrophic Forgetting". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#catastrophic-forgetting)
