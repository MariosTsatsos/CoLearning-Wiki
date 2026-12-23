# Continual learning

[Index](../README.md) | [References](../references.md)

## Summary

Continual learning is the ability to learn consecutive tasks without forgetting how to perform previously trained tasks ([Kirkpatrick2017, p. 3521][k17]). For artificial neural networks the main obstacle is [Catastrophic forgetting](catastrophic-forgetting.md) ([Kirkpatrick2017, p. 3521][k17]).

## Explanation

### Why it is hard

- In real-world settings the sequence of tasks may not be explicitly labelled, tasks may switch unpredictably, and a task may not recur for long time intervals ([Kirkpatrick2017, p. 3521][k17]).
- Beyond protecting old knowledge, a continual learner has to infer which task is currently being performed, detect and incorporate novel tasks, and switch between tasks rapidly and flexibly ([Kirkpatrick2017, p. 3523][k17]).
- Humans and other animals appear able to learn in a continual fashion ([Kirkpatrick2017, p. 3521][k17]).

### Continual pre-training of large language models

- Large language models are pre-trained on billions of tokens, and the process starts over when new data become available. Continuing to pre-train saves significant compute compared with re-training ([Ibrahim2024, abstract][i24]).
- The distribution shift brought by new data typically degrades performance on previous data, or gives poor adaptation to the new data ([Ibrahim2024, abstract][i24]).
- Ibrahim et al. report that learning rate re-warming, learning rate re-decaying and replay of previous data together are sufficient to match full re-training from scratch on all available data, measured by final loss and language model evaluation benchmarks ([Ibrahim2024, abstract][i24]).

### Approaches in this wiki

- [Joint training](joint-training.md): train on the data of all tasks at once.
- [Rehearsal and replay](rehearsal-and-replay.md): retrain on earlier data, or on stand-ins for them.
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md): slow down learning on the weights that matter for earlier tasks.
- [Learning without Forgetting (LwF)](learning-without-forgetting.md): keep the old outputs fixed on the new data.

### Neighbouring fields

- Li and Hoiem describe their problem as similar in spirit to transfer, multitask and lifelong learning ([LiHoiem2018, p. 1][lh-p1]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Stability-plasticity dilemma](stability-plasticity-dilemma.md)
- [Joint training](joint-training.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)

## References

- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem, "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Ibrahim et al. (2024) is cited from its abstract only. The paper itself has not been read: there is no file for it in the Zotero storage folder.
- The Gwern essay has a section called "Continual Learning". It is not used here yet, because only a partial fetch of the page was available.

[i24]: https://arxiv.org/abs/2403.08763
[k17]: https://doi.org/10.1073/pnas.1611835114
[lh-p1]: https://arxiv.org/pdf/1606.09282v3#page=1
