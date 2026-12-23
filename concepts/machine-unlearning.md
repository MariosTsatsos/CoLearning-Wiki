# Machine unlearning

[Index](../README.md) | [References](../references.md)

**Also called:** LLM unlearning (for large language models).

## Summary

LLM unlearning removes the influence of undesirable data, such as sensitive or illegal information, from a large language model while preserving its overall utility, without full retraining ([Geng2025, p. 1][g25-p1]). Yao et al. describe unlearning as forgetting undesirable misbehaviours ([Yao2024, p. 1][y24-p1]).

## Explanation

### Objective

`min_θ L(θ) = min_θ { −L_f(θ) + λ L_r(θ) }` ([Geng2025, p. 2, Eq. 1][g25-p2])

- The forget loss `L_f` is the model's prediction error on the forget set D_f. The retain loss `L_r` preserves the model's utility on the retain set D_r. The parameter λ ≥ 0 sets the trade-off between the two ([Geng2025, p. 2][g25-p2]).

### Where it is used

- Yao et al. name three scenarios: removing harmful responses, erasing copyright-protected content and reducing hallucinations ([Yao2024, p. 1][y24-p1]).
- Retraining a large language model from scratch to remove such behaviour is prohibitively expensive ([Yao2024, p. 1][y24-p1]).

### Advantages claimed by Yao et al.

- It only requires negative examples, which are easier and cheaper to collect than the positive examples needed for reinforcement learning from human feedback (RLHF) ([Yao2024, p. 1][y24-p1]).
- Its cost is comparable to light supervised fine-tuning ([Yao2024, p. 1][y24-p1]).
- It is especially effective when the training samples that cause the misbehaviour are known ([Yao2024, p. 1][y24-p1]).
- In their ablation study, unlearning achieved better alignment performance than RLHF with 2% of its computational time ([Yao2024, p. 1][y24-p1]).

### What the survey covers

- The definition and paradigms of LLM unlearning, a taxonomy of existing studies, the approaches with their strengths and limitations, evaluation measures and benchmarks, and directions for future research ([Geng2025, p. 1][g25-p1]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Continual learning](continual-learning.md)

## References

- [Geng2025](../references.md#geng2025): Li, Geng et al. (2025), "A Survey of Machine Unlearning in Large Language Models: Methods, Challenges and Future Directions". [arXiv:2503.01854v2](https://arxiv.org/abs/2503.01854v2)
- [Yao2024](../references.md#yao2024): Yao et al. (2024), "Large Language Model Unlearning". [arXiv:2310.10683v2](https://arxiv.org/abs/2310.10683v2)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Forget set:** the data whose influence should be removed.
- **Retain set:** the data on which the model should keep working as before.
- The link to [Catastrophic forgetting](catastrophic-forgetting.md) is a suggestion: here forgetting is the aim, and there it is the failure.
- Only the first two pages of each paper were used for this entry. The methods and evaluations in the rest of both papers are not covered yet.
- The survey file is version 2 on arXiv. Its own title differs from the title in the Zotero list (see the reference register).

[g25-p1]: https://arxiv.org/pdf/2503.01854v2#page=1
[g25-p2]: https://arxiv.org/pdf/2503.01854v2#page=2
[y24-p1]: https://arxiv.org/pdf/2310.10683v2#page=1
