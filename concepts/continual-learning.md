# Continual learning

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Learning setting |
| **Main obstacle** | [Catastrophic forgetting](catastrophic-forgetting.md) |

Continual learning is the ability to learn consecutive tasks without forgetting how to perform previously trained tasks.[^k17-3521] For artificial neural networks the main obstacle is [catastrophic forgetting](catastrophic-forgetting.md).[^k17-3521]

## Why it is hard

- In real-world settings the sequence of tasks may not be explicitly labelled, tasks may switch unpredictably, and a task may not recur for long time intervals.[^k17-3521]
- Beyond protecting old knowledge, a continual learner has to infer which task is currently being performed, detect and incorporate novel tasks, and switch between tasks rapidly and flexibly.[^k17-3523]
- Humans and other animals appear able to learn in a continual fashion.[^k17-3521]

## Continual pre-training of large language models

- Large language models are pre-trained on billions of tokens, and the process starts over when new data become available. Continuing to pre-train saves significant compute compared with re-training.[^i24]
- The distribution shift brought by new data typically degrades performance on previous data, or gives poor adaptation to the new data.[^i24]
- Ibrahim et al. report that learning rate re-warming, learning rate re-decaying and replay of previous data together are sufficient to match full re-training from scratch on all available data, measured by final loss and language model evaluation benchmarks.[^i24]

## Approaches in this wiki

- [Joint training](joint-training.md): train on the data of all tasks at once.
- [Rehearsal and replay](rehearsal-and-replay.md): retrain on earlier data, or on stand-ins for them.
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md): slow down learning on the weights that matter for earlier tasks.
- [Learning without Forgetting (LwF)](learning-without-forgetting.md): keep the old outputs fixed on the new data.
- [Dynamic evaluation](dynamic-evaluation.md): keep training on new data while the model is in use.[^ga-cooperative-rl]

## Neighbouring fields

- Li and Hoiem describe their problem as similar in spirit to transfer, multitask and lifelong learning.[^lh-1]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** How do Kirkpatrick et al. define continual learning?  
  **A:** The ability to learn consecutive tasks without forgetting how to perform previously trained tasks.
- **Q:** Name three things that make it hard in real-world settings.  
  **A:** The sequence of tasks may not be labelled, tasks may switch unpredictably, and a task may not recur for a long time.
- **Q:** Which three ingredients do Ibrahim et al. combine to match full re-training?  
  **A:** Learning rate re-warming, learning rate re-decaying and replay of previous data.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Stability-plasticity dilemma](stability-plasticity-dilemma.md)
- [Joint training](joint-training.md)
- [Rehearsal and replay](rehearsal-and-replay.md)
- [Elastic weight consolidation (EWC)](elastic-weight-consolidation.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Dynamic evaluation](dynamic-evaluation.md)
- [Guardian angel (personalised language model)](guardian-angel.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- Ibrahim et al. (2024) is cited from its abstract only. The paper itself has not been read: no copy of it was available.

## Sources

- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Ibrahim2024](../references.md#ibrahim2024): Ibrahim et al. (2024), "Simple and Scalable Strategies to Continually Pre-train Large Language Models" (abstract only). [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)
- [LiHoiem2018](../references.md#lihoiem2018): Li and Hoiem (2018), "Learning without Forgetting". [arXiv:1606.09282v3](https://arxiv.org/abs/1606.09282v3)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^k17-3521]: Kirkpatrick et al. (2017), p. 3521. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3523]: Kirkpatrick et al. (2017), p. 3523. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^i24]: Ibrahim et al. (2024), abstract. [arXiv:2403.08763](https://arxiv.org/abs/2403.08763)
[^ga-cooperative-rl]: Gwern, "Guardian Angels", section "Cooperative RL". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cooperative-rl)
[^lh-1]: Li and Hoiem (2018), p. 1. [arXiv:1606.09282v3, page 1](https://arxiv.org/pdf/1606.09282v3#page=1)
