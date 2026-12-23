# Machine unlearning

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Also called** | LLM unlearning (for large language models) |
| **Kind** | Task |
| **Goal** | Remove the influence of chosen data[^g25-1] |

LLM unlearning removes the influence of undesirable data, such as sensitive or illegal information, from a large language model while preserving its overall utility, without full retraining.[^g25-1] Yao et al. describe unlearning as forgetting undesirable misbehaviours.[^y24-1]

## Objective

`min_θ L(θ) = min_θ { −L_f(θ) + λ L_r(θ) }`[^g25-2-eq1]

- The forget loss `L_f` is the model's prediction error on the forget set D_f. The retain loss `L_r` preserves the model's utility on the retain set D_r. The parameter λ ≥ 0 sets the trade-off between the two.[^g25-2]

## Where it is used

- Yao et al. name three scenarios: removing harmful responses, erasing copyright-protected content and reducing hallucinations.[^y24-1]
- Retraining a large language model from scratch to remove such behaviour is prohibitively expensive.[^y24-1]

## Advantages claimed by Yao et al.

- It only requires negative examples, which are easier and cheaper to collect than the positive examples needed for reinforcement learning from human feedback (RLHF).[^y24-1]
- Its cost is comparable to light supervised fine-tuning.[^y24-1]
- It is especially effective when the training samples that cause the misbehaviour are known.[^y24-1]
- In their ablation study, unlearning achieved better alignment performance than RLHF with 2% of its computational time.[^y24-1]

## What the survey covers

- The definition and paradigms of LLM unlearning, a taxonomy of existing studies, the approaches with their strengths and limitations, evaluation measures and benchmarks, and directions for future research.[^g25-1]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What is LLM unlearning?  
  **A:** Removing the influence of undesirable data from a model while preserving its overall utility, without full retraining.
- **Q:** What are the two data sets in the objective?  
  **A:** The forget set and the retain set.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Continual learning](continual-learning.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Forget set:** the data whose influence should be removed.
- **Retain set:** the data on which the model should keep working as before.
- The link to [catastrophic forgetting](catastrophic-forgetting.md) is a suggestion: here forgetting is the aim, and there it is the failure.
- Only the first two pages of each paper were used for this entry. The methods and evaluations in the rest of both papers are not covered yet.
- The survey file is version 2 on arXiv. Its own title differs from the title of version 1 (see the reference register).

## Sources

- [Geng2025](../references.md#geng2025): Li, Geng et al. (2025), "A Survey of Machine Unlearning in Large Language Models: Methods, Challenges and Future Directions". [arXiv:2503.01854v2](https://arxiv.org/abs/2503.01854v2)
- [Yao2024](../references.md#yao2024): Yao et al. (2024), "Large Language Model Unlearning". [arXiv:2310.10683v2](https://arxiv.org/abs/2310.10683v2)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^g25-1]: Li, Geng et al. (2025), p. 1. [arXiv:2503.01854v2, page 1](https://arxiv.org/pdf/2503.01854v2#page=1)
[^y24-1]: Yao et al. (2024), p. 1. [arXiv:2310.10683v2, page 1](https://arxiv.org/pdf/2310.10683v2#page=1)
[^g25-2-eq1]: Li, Geng et al. (2025), p. 2, Eq. 1. [arXiv:2503.01854v2, page 2](https://arxiv.org/pdf/2503.01854v2#page=2)
[^g25-2]: Li, Geng et al. (2025), p. 2. [arXiv:2503.01854v2, page 2](https://arxiv.org/pdf/2503.01854v2#page=2)
