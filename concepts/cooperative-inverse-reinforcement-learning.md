# Cooperative inverse reinforcement learning

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Learning setting |
| **Named work** | Hadfield-Menell et al. (2016)[^ga-cooperative-rl] |

Cooperative inverse reinforcement learning is a setting in which the human principal supplies the reward function and the agent can always query the principal.[^ga-cooperative-rl] Gwern uses it as the setting for a [guardian angel (personalised language model)](guardian-angel.md).

## Details

- **Why querying helps.** Asking the principal yields corrections in a way that is like supervised learning, which gives faster learning with DAgger-style regret bounds.[^ga-cooperative-rl]
- **Why it is an easier problem.** Learning to imitate one specific human's distribution, with frequent check-ins, does not involve nearly so many conceptual challenges as alignment in general.[^ga-cooperative-rl]
- **Works named in the essay.** Hadfield-Menell et al., "Cooperative Inverse Reinforcement Learning" (2016), and Ross et al. (2010) for DAgger.[^ga-cooperative-rl]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** Who supplies the reward function?  
  **A:** The human principal.
- **Q:** What can the agent always do?  
  **A:** Query the principal.

## See also

- [Guardian angel (personalised language model)](guardian-angel.md)
- [Active learning](active-learning.md)
- [On-policy and off-policy learning](on-policy-and-off-policy-learning.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Principal:** the person whose goals the agent serves.
- **Reward function:** the rule that says how good an outcome is.
- **Regret bound:** a limit on how much worse the learner does than the best it could have done.
- This entry rests on the Gwern essay only. The two papers it names have not been read, so DAgger has no entry of its own yet.

## Sources

- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^ga-cooperative-rl]: Gwern, "Guardian Angels", section "Cooperative RL". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#cooperative-rl)
