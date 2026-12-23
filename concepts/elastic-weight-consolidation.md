# Elastic weight consolidation (EWC)

[Index](../README.md) | [References](../references.md)

## Summary

Elastic weight consolidation (EWC) is an algorithm that slows down learning on certain weights according to how important they are to previously seen tasks ([Kirkpatrick2017, p. 3521][k17]). It is implemented as a quadratic penalty, which can be pictured as a spring anchoring the parameters to the previous solution, hence the name elastic ([Kirkpatrick2017, p. 3522][k17]). It addresses [Catastrophic forgetting](catastrophic-forgetting.md).

## Explanation

### The idea

- Many configurations of the parameters θ give the same performance. This overparameterisation makes it likely that a solution for task B lies close to the solution already found for task A ([Kirkpatrick2017, p. 3522][k17]).
- The stiffness of the spring is not the same for all parameters. It is greater for the parameters that most affect performance on task A ([Kirkpatrick2017, p. 3522][k17]).

### The loss

`L(θ) = L_B(θ) + Σ_i (λ/2) F_i (θ_i − θ*_A,i)²` ([Kirkpatrick2017, p. 3522, Eq. 3][k17])

- `L_B(θ)` is the loss for task B only, λ sets how important the old task is compared with the new one, and i labels each parameter ([Kirkpatrick2017, p. 3522][k17]).
- **Where F comes from.** The posterior over the parameters given task A's data is approximated as a Gaussian with mean θ*_A and a diagonal precision given by the diagonal of the Fisher information matrix F (a Laplace approximation, following Mackay) ([Kirkpatrick2017, p. 3522][k17]).
- **Properties of F.** It is equivalent to the second derivative of the loss near a minimum, it can be computed from first-order derivatives alone, and it is positive semidefinite ([Kirkpatrick2017, p. 3522][k17]).
- **A third task.** EWC keeps the parameters close to those learned for both A and B, with two separate penalties or with one, because the sum of two quadratic penalties is itself a quadratic penalty ([Kirkpatrick2017, p. 3522][k17]).

### Results reported

- **Permuted MNIST.** With EWC the network learns task B well without forgetting task A (Fig. 3A) ([Kirkpatrick2017, p. 3523][k17]).
- **Atari 2600, sets of 10 games.** With plain gradient descent the agent never learns to play more than one game, and the total human-normalised score stays below one. With EWC the agents learn to play multiple games ([Kirkpatrick2017, p. 3524][k17]).

### Limits stated by the authors

- The EWC agent does not reach the score that 10 separate DQNs would have obtained ([Kirkpatrick2017, p. 3524][k17]).
- The chief limitation of the implementation is likely that it underestimates parameter uncertainty ([Kirkpatrick2017, p. 3524][k17]).
- After network capacity is exceeded, EWC performs worse than gradient descent in the random-pattern experiment (Fig. 2) ([Kirkpatrick2017, p. 3523][k17]).
- The algorithm needs to know which task is being performed, to decide which quadratic constraints are active ([Kirkpatrick2017, p. 3523][k17]).
- Three values are stored for each synapse: the weight itself, its variance and its mean ([Kirkpatrick2017, p. 3525][k17]).

### Other ways to estimate importance

- Wikipedia notes that the importance of the weights can be estimated in other ways than the Fisher information matrix ([Wikipedia-CI, "Elastic weight consolidation"][w-elastic_weight_consolidation]).

## Links

- [Catastrophic forgetting](catastrophic-forgetting.md)
- [Stability-plasticity dilemma](stability-plasticity-dilemma.md)
- [Continual learning](continual-learning.md)
- [Learning without Forgetting (LwF)](learning-without-forgetting.md)
- [Rehearsal and replay](rehearsal-and-replay.md)

## References

- [Kirkpatrick2017](../references.md#kirkpatrick2017): Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks". [doi:10.1073/pnas.1611835114](https://doi.org/10.1073/pnas.1611835114)
- [Wikipedia-CI](../references.md#wikipedia-ci): Wikipedia, "Catastrophic interference", version last edited on 27 November 2026. [permanent link](https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478)

Each citation in the text opens its source, at the cited page where the link allows it. Page numbers are those of the file that was read.

## Added by Claude

Everything in this section is Claude's and does not come from the sources.

- **Fisher information (diagonal):** one number per weight that says how strongly the model's predictions on task A react when that weight is moved.
- **Quadratic penalty:** a cost that grows with the square of the distance from a reference value.
- **DQN:** Deep Q Network, the reinforcement learning agent used in the Atari experiments.

[k17]: https://doi.org/10.1073/pnas.1611835114
[w-elastic_weight_consolidation]: https://en.wikipedia.org/w/index.php?title=Catastrophic_interference&oldid=1388210478#Elastic_weight_consolidation
