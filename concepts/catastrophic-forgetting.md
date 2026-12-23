# Catastrophic forgetting

**Also called:** catastrophic interference.
**Status:** pilot entry, 23 Dec 2026. The format is open to change.
**Reference keys** such as [Kirkpatrick2017] are listed in [references.md](../references.md). Page numbers are the pages of the file that was read.

## Summary

Catastrophic forgetting is the abrupt loss of what a neural network learned earlier when it is trained on something new [Wikipedia-CI, lead; Kirkpatrick2017, p. 3521]. It appears when tasks are trained one after another: the weights that matter for task A are changed to meet the objectives of task B [Kirkpatrick2017, p. 3521]. It does not appear when data from all tasks are interleaved during training, because the weights can then be optimised jointly for all tasks [Kirkpatrick2017, p. 3521].

## Explanation

### Where the term comes from

- McCloskey and Cohen (1989) coined the term "catastrophic interference". Ratcliff (1990) also brought the problem to attention [Wikipedia-CI, "Discovery"].
- Their first experiment, as Wikipedia reports it: a standard backpropagation network learned 17 single-digit "ones" addition problems, then 17 "twos" problems. After one learning trial on the twos, it could no longer answer the ones problems properly [Wikipedia-CI, "The Sequential Learning Problem: McCloskey and Cohen (1989)"].
- Wikipedia files the problem under the 'sensitivity-stability' or 'stability-plasticity' dilemma: building a network that is sensitive to new information but not disrupted by it [Wikipedia-CI, lead].
- Kirkpatrick et al. write that, until their work, it had been widely thought that "catastrophic forgetting is an inevitable feature of connectionist models" [Kirkpatrick2017, p. 3521, abstract].

### Why it happens

- Learning a task means adjusting the weights and biases θ. Gradient steps taken for task B alone minimise the loss of task B and destroy what was learned for task A [Kirkpatrick2017, p. 3522, Fig. 1].
- In fine-tuning, the shared parameters change while nothing in the training signal speaks for the old task's own output parameters, so performance on previously learned tasks degrades [LiHoiem2018, p. 1].

### How it shows up in experiments

- Plain stochastic gradient descent (SGD) on a sequence of permuted-MNIST tasks shows catastrophic forgetting (Fig. 3A). The forgetting of task A grows with more training time and with further tasks [Kirkpatrick2017, p. 3523].
- A fixed quadratic constraint on every weight (L2 regularisation) protects task A, but then task B cannot be learned properly, because all weights are protected equally [Kirkpatrick2017, p. 3523].
- In the post-training of large language models, Piskorz et al. measure it as the decrease in the mean score across seven out-of-distribution benchmarks from before to after training [Piskorz2026, p. 4].

### Why not simply retrain on everything

- Joint training on the data of all tasks is the reference point. Li and Hoiem treat its performance as an upper bound for their method, but it needs the old data [LiHoiem2018, p. 1].
- Old data may be "unrecorded, proprietary, or simply too cumbersome to use" [LiHoiem2018, p. 1].
- Replaying stored data from every task needs an amount of stored memories proportional to the number of tasks [Kirkpatrick2017, p. 3521].

### What the sources use against it

| Approach | Idea | Source |
|---|---|---|
| Joint training, multitask learning | Interleave data from all tasks during training. | [Kirkpatrick2017, p. 3521]; [LiHoiem2018, p. 1] |
| Rehearsal, pseudo-rehearsal, generative replay | Retrain on some of the earlier information (Robins 1995), or on generated stand-ins for it when the earlier data are not available. | [Wikipedia-CI, "Rehearsal"] |
| Elastic weight consolidation (EWC) | A quadratic penalty keeps each weight near its task-A value, weighted by the diagonal of the Fisher information matrix F: `L(θ) = L_B(θ) + Σ_i (λ/2) F_i (θ_i − θ*_A,i)²`. λ sets how important the old task is compared with the new one. | [Kirkpatrick2017, p. 3522, Eq. 3] |
| Learning without Forgetting (LwF) | Uses only new-task data. Record the original network's responses on the new-task images, then train so that the old-task outputs stay close to those records, with the Knowledge Distillation loss. | [LiHoiem2018, p. 1 and p. 4] |
| Lower learning rate | Mean out-of-distribution performance changed by at most 1.3 percentage points at the lower learning rate and dropped by 11.2 to 14.0 points at the higher one. | [Piskorz2026, p. 5] |

### Open point in the sources

- Off-policy methods learn from a fixed dataset or data-generating policy. On-policy methods train repeatedly on outputs sampled from the model being optimised [Piskorz2026, p. 1].
- On-policy learning has been argued to reduce or prevent catastrophic forgetting. Piskorz et al. cite Shenfeld et al. (2025), Chen et al. (2025) and Shenfeld et al. (2026) for this claim [Piskorz2026, p. 1].
- In their controlled distillation comparison, on-policy rollouts gave no consistent advantage in forgetting, and "learning rate largely governs forgetting and sparsity" [Piskorz2026, p. 6].

### Biology

- Humans and other animals appear able to learn continually. Kirkpatrick et al. report evidence that the mammalian brain may avoid catastrophic forgetting by protecting previously acquired knowledge in neocortical circuits, and they model EWC on this task-specific synaptic consolidation [Kirkpatrick2017, p. 3521].

## Links

Planned entries, not written yet: continual learning, stability-plasticity dilemma, elastic weight consolidation, Learning without Forgetting, rehearsal and replay, joint training, knowledge distillation, on-policy and off-policy learning, machine unlearning.

## References

[Wikipedia-CI], [Kirkpatrick2017], [LiHoiem2018], [Piskorz2026]. Full details are in [references.md](../references.md).

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Weight:** one adjustable number inside the network.
- **Task:** one job with its own data, for example one game or one set of classes.
- **Fine-tuning:** continuing the training of an already trained network on new data.
- **Out-of-distribution:** data unlike what the model was just trained on.
- The account of McCloskey and Cohen (1989) above is second-hand, taken from Wikipedia. The chapter itself has not been read: there is no file for it in the Zotero storage folder.
- The link to machine unlearning is a suggestion: there, forgetting is the aim, and here it is the failure.
- Ibrahim et al. (2024) is not used here yet, because there is no file for it in the Zotero storage folder.
