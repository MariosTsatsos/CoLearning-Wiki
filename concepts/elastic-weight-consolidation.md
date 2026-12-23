# Elastic weight consolidation (EWC)

[Main page](../README.md) | [References](../references.md)

<!-- infobox -->
| | |
|---|---|
| **Kind** | Method |
| **Proposed by** | Kirkpatrick et al. (2017)[^k17-3521] |
| **Addresses** | [Catastrophic forgetting](catastrophic-forgetting.md) |

Elastic weight consolidation (EWC) is an algorithm that slows down learning on certain weights according to how important they are to previously seen tasks.[^k17-3521] It is implemented as a quadratic penalty, which can be pictured as a spring anchoring the parameters to the previous solution, hence the name elastic.[^k17-3522] It addresses [catastrophic forgetting](catastrophic-forgetting.md).

## The idea

- Many configurations of the parameters θ give the same performance. This overparameterisation makes it likely that a solution for task B lies close to the solution already found for task A.[^k17-3522]
- The stiffness of the spring is not the same for all parameters. It is greater for the parameters that most affect performance on task A.[^k17-3522]

## The loss

`L(θ) = L_B(θ) + Σ_i (λ/2) F_i (θ_i − θ*_A,i)²`[^k17-3522-eq3]

- `L_B(θ)` is the loss for task B only, λ sets how important the old task is compared with the new one, and i labels each parameter.[^k17-3522]
- **Where F comes from.** The posterior over the parameters given task A's data is approximated as a Gaussian with mean θ*_A and a diagonal precision given by the diagonal of the Fisher information matrix F (a Laplace approximation, following Mackay).[^k17-3522]
- **Properties of F.** It is equivalent to the second derivative of the loss near a minimum, it can be computed from first-order derivatives alone, and it is positive semidefinite.[^k17-3522]
- **A third task.** EWC keeps the parameters close to those learned for both A and B, with two separate penalties or with one, because the sum of two quadratic penalties is itself a quadratic penalty.[^k17-3522]

## Results reported

- **Permuted MNIST.** With EWC the network learns task B well without forgetting task A (Fig. 3A).[^k17-3523]
- **Atari 2600, sets of 10 games.** With plain gradient descent the agent never learns to play more than one game, and the total human-normalised score stays below one. With EWC the agents learn to play multiple games.[^k17-3524]

## Limits stated by the authors

- The EWC agent does not reach the score that 10 separate DQNs would have obtained.[^k17-3524]
- The chief limitation of the implementation is likely that it underestimates parameter uncertainty.[^k17-3524]
- After network capacity is exceeded, EWC performs worse than gradient descent in the random-pattern experiment (Fig. 2).[^k17-3523]
- The algorithm needs to know which task is being performed, to decide which quadratic constraints are active.[^k17-3523]
- Three values are stored for each synapse: the weight itself, its variance and its mean.[^k17-3525]

## Other ways to estimate importance

- Wikipedia notes that the importance of the weights can be estimated in other ways than the Fisher information matrix.[^w-elastic-weight-consolidation]

## Quiz

Questions written by Claude from the statements above. On the website they work as flashcards.

- **Q:** What does EWC slow down?  
  **A:** Learning on the weights that are important to previously seen tasks.
- **Q:** What weights the penalty for each parameter?  
  **A:** The diagonal of the Fisher information matrix.
- **Q:** What does λ set?  
  **A:** How important the old task is compared with the new one.

## See also

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Stability-plasticity dilemma](stability-plasticity-dilemma.md)
- [Continual learning](continual-learning.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Fisher information (diagonal):** one number per weight that says how strongly the model's predictions on task A react when that weight is moved.
- **Quadratic penalty:** a cost that grows with the square of the distance from a reference value.
- **DQN:** Deep Q Network, the reinforcement learning agent used in the Atari experiments.

## Sources

- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)

Page numbers are those of the version that was read. Each numbered reference opens its source, at the cited page where the link allows it.

[^k17-3521]: Kirkpatrick et al. (2017), p. 3521. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3522]: Kirkpatrick et al. (2017), p. 3522. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3522-eq3]: Kirkpatrick et al. (2017), p. 3522, Eq. 3. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3523]: Kirkpatrick et al. (2017), p. 3523. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3524]: Kirkpatrick et al. (2017), p. 3524. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^k17-3525]: Kirkpatrick et al. (2017), p. 3525. [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
[^w-elastic-weight-consolidation]: Wikipedia, "Catastrophic interference", section "Elastic weight consolidation". [Version read](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Elastic_weight_consolidation)
