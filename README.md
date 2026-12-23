# CoLearning-Wiki
A wiki dedicated to continual learning literature

## Entries

In a suggested reading order (Claude's suggestion).

1. [Continual learning](concepts/continual-learning.md)
2. [Catastrophic forgetting](concepts/catastrophic-forgetting.md)
3. [Stability-plasticity dilemma](concepts/stability-plasticity-dilemma.md)
4. [Joint training](concepts/joint-training.md)
5. [Rehearsal and replay](concepts/rehearsal-and-replay.md)
6. [Elastic weight consolidation (EWC)](concepts/elastic-weight-consolidation.md)
7. [Learning without Forgetting (LwF)](concepts/learning-without-forgetting.md)
8. [Knowledge distillation](concepts/knowledge-distillation.md)
9. [On-policy and off-policy learning](concepts/on-policy-and-off-policy-learning.md)
10. [Dynamic evaluation](concepts/dynamic-evaluation.md)
11. [Fine-tuning versus in-context learning](concepts/fine-tuning-versus-in-context-learning.md)
12. [Over-parameterisation](concepts/over-parameterisation.md)
13. [Active learning](concepts/active-learning.md)
14. [Cooperative inverse reinforcement learning](concepts/cooperative-inverse-reinforcement-learning.md)
15. [Guardian angel (personalised language model)](concepts/guardian-angel.md)
16. [Machine unlearning](concepts/machine-unlearning.md)

## References

- [Source register](references.md)

## How entries are built

- One entry per concept: lead paragraph, facts box, sections, quiz, see also, references.
- Statements come from the sources. Each numbered reference opens its source. Anything else sits under "Added by Claude".
- The website is built from these files with `tools/build_site.py`. It adds a map view, reading progress and flashcards, saved in each reader's own browser.
