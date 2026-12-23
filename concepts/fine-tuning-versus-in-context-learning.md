# Fine-tuning versus in-context learning

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Comparison |

Gwern reports that fine-tuning on data underperforms the same data placed in the context, even though fine-tuning on plausible synthetic documents does work.[^ga-generalizing]

## Details

- **How pretraining stores facts.** The essay says pretraining can best be seen as soft memorisation of "engrams".[^ga-generalizing]
- **Closing the gap.** Cloze deletions, paraphrasing and self-generated question-and-answer pairs help close the gap.[^ga-generalizing]
- **Odd weaknesses.** Pretraining has gaps such as the reversal curse and negation neglect.[^ga-generalizing]
- **A possible direction.** More meta-cognition during fine-tuning might help models connect facts.[^ga-generalizing]
- **Works named in the essay.** Yang et al., "Synthetic continued pretraining" (2024); Berglund et al., "The Reversal Curse" (2023); Mayne et al., "Negation Neglect" (2026).[^ga-generalizing]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** According to Gwern, which does better: fine-tuning on data, or the same data in the context?  
  **A:** The same data in the context.
- **Q:** Name two odd weaknesses of pretraining mentioned in the essay.  
  **A:** The reversal curse and negation neglect.

## See also

- [Dynamic evaluation](dynamic-evaluation.md)
- [Continual learning](continual-learning.md)
- [Guardian angel (personalised language model)](guardian-angel.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Fine-tuning:** new information goes into the weights by further training.
- **In-context learning:** new information is placed in the prompt and the weights stay as they are.
- **Cloze deletion:** a sentence with a word removed, to be filled in.
- This entry rests on the Gwern essay only. The papers it names have not been read.

## Sources

- [Gwern-GA](../references.md#gwern-ga): Gwern, "Guardian Angels: LLM Personalization for Productivity and Security", published 2025-12-01, modified 2026-06-10. [gwern.net/guardian-angel](https://gwern.net/guardian-angel)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^ga-generalizing]: Gwern, "Guardian Angels", section "Generalizing". [gwern.net/guardian-angel](https://gwern.net/guardian-angel#generalizing)
