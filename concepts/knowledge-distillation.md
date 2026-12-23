# Knowledge distillation

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Method |
| **Attributed to** | Hinton et al. (2015)[^p26-3] |

Knowledge distillation transfers capabilities from a teacher model to a student model by matching their output distributions (Hinton et al., 2015; Kim and Rush, 2016).[^p26-3]

## As a tool against forgetting

- Li and Hoiem use the Knowledge Distillation loss to keep a network's old-task outputs close to the outputs recorded from the original network. They describe it as a modified cross-entropy loss that increases the weight for smaller probabilities, and they use a temperature of T = 2.[^lh-4] See [Learning without Forgetting (LwF)](learning-without-forgetting.md).

## Strong-to-weak distillation of language models

- There are two autoregressive language models: a student with parameters θ and a teacher that provides the supervision signal. A rollout policy ρ generates the output sequences on which distillation is performed.[^p26-3]
- The objective averages a token-level discrepancy D between the next-token distributions of student and teacher, over the prefixes visited under ρ.[^p26-3-eq1]
- **Off-policy distillation (OffPD):** ρ is the teacher. The student trains on fixed teacher-generated responses.[^p26-3]
- **On-policy distillation (OnPD):** ρ is the student. The student generates trajectories and queries the teacher for token-level supervision along them.[^p26-3]
- **KL direction.** The KL divergence is not symmetric, so forward KL and reverse KL are distinguished.[^p26-4] Piskorz et al. find forward KL robust to the rollout policy, and reverse KL more sensitive to it and favouring student-generated rollouts.[^p26-1]

## Self-distillation

- Self-Distillation Policy Optimization (SDPO) treats the current model, conditioned on feedback, as a self-teacher and distils its feedback-informed next-token predictions back into the policy, without any external teacher.[^h26-1]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What does knowledge distillation do?  
  **A:** It transfers capabilities from a teacher to a student by matching their output distributions.
- **Q:** Who generates the rollouts in on-policy distillation?  
  **A:** The student.
- **Q:** What does SDPO use as its teacher?  
  **A:** The current model conditioned on feedback, a self-teacher.

## See also

- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [On-policy and off-policy learning](on-policy-and-off-policy-learning.md)
- [Catastrophic forgetting](catastrophic-forgetting.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Teacher and student:** the model whose outputs are copied, and the model being trained to copy them.
- **Rollout:** an output sequence generated token by token by a model.
- **KL divergence:** a measure of how much one probability distribution differs from another. It gives a different number when the two are swapped.
- Hinton et al. (2015) is the original paper named by both sources. It has not been read.

## Sources

- [Piskorz2026](../references.md#piskorz2026): Piskorz et al. (2026), "On-Policy or Off-Policy Learning? A Systematic Study of Distillation Dynamics". [arXiv:2609.35259v1](https://arxiv.org/abs/2609.35259v1)
- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem (2018), "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)
- [Hubotter2026](../references.md#hubotter2026): Hübotter et al. (2026), "Reinforcement Learning via Self-Distillation". [arXiv:2601.20802v2](https://arxiv.org/abs/2601.20802v2)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^p26-3]: Piskorz et al. (2026), p. 3. [arXiv:2609.35259v1, page 3](https://arxiv.org/pdf/2609.35259v1#page=3)
[^lh-4]: Li and Hoiem (2018), p. 4. [arXiv:1606.09282v3, page 4](https://arxiv.org/pdf/1606.09282v3#page=4)
[^p26-3-eq1]: Piskorz et al. (2026), p. 3, Eq. 1. [arXiv:2609.35259v1, page 3](https://arxiv.org/pdf/2609.35259v1#page=3)
[^p26-4]: Piskorz et al. (2026), p. 4. [arXiv:2609.35259v1, page 4](https://arxiv.org/pdf/2609.35259v1#page=4)
[^p26-1]: Piskorz et al. (2026), p. 1. [arXiv:2609.35259v1, page 1](https://arxiv.org/pdf/2609.35259v1#page=1)
[^h26-1]: Hübotter et al. (2026), p. 1. [arXiv:2601.20802v2, page 1](https://arxiv.org/pdf/2601.20802v2#page=1)
