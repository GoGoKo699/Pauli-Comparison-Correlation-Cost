# The cost of comparing hidden Pauli axes

**How much shared information lets real quantum sources pass a comparison that independent complex qubits pass perfectly?** The answer depends on how the tested pairs fit together.

Each source receives a sign along a common random axis. Its signal alone must hide the axis after averaging the sign. A receiver sees just two signals and predicts the sign product on each of the three possible axes, with an odd number of negative predictions.

For a three-colorable graph of possible comparisons, the required total correlation in bits scales with **the fewest edges one must contract to make the graph bipartite**. This holds from zero error up to any fixed error below 1/18 on every edge.

| Possible comparisons | Contractions needed |
| --- | ---: |
| Any bipartite network | 0 |
| One odd cycle of any length | 1 |
| m triangles meeting at a single center | m |

In the last case a single vertex lies on every odd cycle. Even so, each extra triangle requires additional shared information. The proof turns local sign comparisons into mutual-information bounds on a forest. A classical protocol using a shared ternary key in each necessary component attains the same order.

The hiding requirement is local. A pair of signals can reveal the axis, and the protocol uses that freedom. The argument quantifies total correlation of the initial sources, including classical dependence.


## Further reading and checks

Read the [proof and references](science/result.md) or follow the [30 learning milestones](learning/README.md). The [verification script](verification/check.py) runs with `python3 verification/check.py`.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
