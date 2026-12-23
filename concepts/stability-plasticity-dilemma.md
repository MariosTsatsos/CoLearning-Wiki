# Stability-plasticity dilemma

[Index](../README.md) | [References](../references.md)

**Also called:** sensitivity-stability dilemma.

## Summary

The stability-plasticity dilemma is the challenge of making an artificial neural network that is sensitive to new information but not disrupted by it. Wikipedia describes catastrophic interference as a radical manifestation of it ([Wikipedia-CI, lead][w]). See [Catastrophic forgetting](catastrophic-forgetting.md).

## Explanation

- **Two ends of the spectrum.** Lookup tables stay completely stable in the presence of new information but cannot generalise. Connectionist networks such as the standard backpropagation network can generalise to unseen inputs but are sensitive to new information ([Wikipedia-CI, lead][w]).
- **In the brain.** Kirkpatrick et al. describe knowledge as durably encoded by making a proportion of synapses less plastic, and therefore stable over long timescales ([Kirkpatrick2017, p. 3521][k17]).
- **Plain SGD.** Trained on tasks in sequence, it forgets task A, and the forgetting grows with more training time and further tasks ([Kirkpatrick2017, p. 3523][k17]).
- **Equal protection of all weights (L2).** Task A degrades much less, but task B cannot be learned properly ([Kirkpatrick2017, p. 3523][k17]).
- **Selective protection.** [EWC](elastic-weight-consolidation.md) selectively decreases the plasticity of weights. It allows fast learning rates on parameters that are poorly constrained by previous tasks and slow learning rates for those that are crucial ([Kirkpatrick2017, p. 3524][k17]).
- **Learning rate in fine-tuning.** In the distillation experiments of Piskorz et al., mean out-of-distribution performance changed by at most 1.3 percentage points at the lower learning rate and dropped by 11.2 to 14.0 points at the higher one ([Piskorz2026, p. 5][p26-p5]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Continual learning](continual-learning.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)

## References

- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [permanent link](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)
- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Piskorz2026](../references.md#piskorz2026): Piskorz et al. (2026), "On-Policy or Off-Policy Learning? A Systematic Study of Distillation Dynamics". [arXiv:2609.35259v1](https://arxiv.org/abs/2609.35259v1)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Plasticity:** how easily the weights change when new data arrive.
- **Stability:** how well what was learned earlier is kept.
- Reading the results above as "plain SGD is too plastic, L2 is too stable, EWC sits between" is Claude's summary, not a sentence from the sources.

[k17]: https://doi.org/10.1073/pnas.1611835114
[p26-p5]: https://arxiv.org/pdf/2609.35259v1#page=5
[w]: https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478
