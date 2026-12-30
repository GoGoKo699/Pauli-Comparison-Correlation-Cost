# How shared information repairs an odd cycle

A complex qubit can encode a sign along any of three Pauli axes so that the averaged state hides which axis was used. Two such qubits admit a Bell measurement giving a consistent comparison on each axis. In real quantum theory the obstruction depends on the network of pairs that might be tested. We ask how much initial dependence among the sources removes it.

## The experiment

Let $`G=(V,E)`$ be a finite simple graph known to all parties. For each trial, the sources have a joint finite-dimensional real quantum state $`\rho`$ on registers $`A_v`$, independent of the inputs. All shared randomness among them is included. Local private randomness is free. A source gets a uniformly random axis $`k\in\{0,1,2\}`$ common to all sources and its own independent uniform sign $`s_v\in\{-1,1\}`$. It applies a real quantum channel chosen from its own inputs and sends one signal. There is no communication between sources and no source shares a resource with the receiver.

A receiver tests any edge $`uv`$ by measuring **only** those two signals. The receiver knows the edge and gets no input labels. It must output three signs $`t_0,t_1,t_2`$ with product $`-1`$. The error on this edge is the probability that $`t_k\ne s_us_v`$. A single choice of source channels must work for all edges. The sources do not learn the selected edge.

Write $`\sigma_v(k,s)`$ for the marginal signal state, including every classical field sent. The local hiding condition is

```math
\frac{\sigma_v(k,+)+\sigma_v(k,-)}2=\omega_v
\quad\text{for all } k .
```

This condition applies after averaging the actual prior resource. It imposes no hiding on pairs of signals, or on a single signal conditioned on a latent key. These distinctions matter for the upper bound.

Charge the initial **total correlation in bits**

```math
C(\rho)=\sum_v S(\rho_{A_v})-S(\rho)
=D_2\left(\rho\,\middle\|\,\bigotimes_v\rho_{A_v}\right),
```

where $`D_2`$ denotes relative entropy with logarithms to base two. Real positive matrices have the same eigenvalues in their complex embedding, so ordinary entropy inequalities apply. A random variable copied to every vertex of an $`m`$-vertex component costs $`(m-1)H`$ for entropy $`H`$. This count measures dependence among initially separate laboratories. It does not charge the common random input axis.

In complex theory independent sources can send $`(I+s_vP_k)/2`$ for $`(P_0,P_1,P_2)=(X,Y,Z)`$. The products $`P_k\otimes P_k`$ commute and multiply to $`-I`$. Their joint measurement gives zero error at zero initial cost on any graph. The comparison game on a triangle and the local hiding assumption come from [Chen and Ma](https://arxiv.org/html/2612.43091v1).

## The bound

Let $`r(G)`$ be the fewest edges one needs to contract to obtain a bipartite graph, discarding loops and merging parallel edges after contraction. Let $`C_\delta(G)`$ be the infimum of total correlation over real strategies with error at most $`\delta`$ **on every edge**.

For any graph and $`0\le\delta\lt1/18`$,

```math
C_\delta(G)\ge \frac{2}{\ln 2}(1/18-\delta)^2 r(G).
```

For every three-colorable graph, including at zero error,

```math
C_\delta(G)\le (\log_2 3)\,r(G).
```

For every graph and fixed $`0\lt\delta\lt1/18`$ the same order holds, with the upper constant multiplied by $`\lceil\log_3(1/\delta)\rceil`$. All the upper bounds use classical resources. No dimension bound enters the converse. The constants and the admissible error range need not be sharp.

## Step 1. Find a binary label for each marginal

First replace the initial resource by the product of its individual marginals, with the channels and measurements unchanged. Now the signals are independent conditioned on the inputs and still hide the axis locally. We will assign a binary label to each source such that every edge joining equal labels has error at least $`1/18`$ under this replacement.

Purify $`\omega_v`$ in a real eigenbasis using the vector $`\sum_j\sqrt{\lambda_j}|jj\rangle`$. On its purifying half use the binary effects

```math
F_{k,s}=\frac12\left(\omega_v^{-1/2}\sigma_v(k,s)\omega_v^{-1/2}\right)^{\mathsf T}
```

on the support. These sum to identity and prepare the subnormalized state $`\sigma_v(k,s)/2`$ by tracing out the purifier after measurement. Thus measuring the purifying system generates exactly the original sign ensemble.

We can realize each binary test by a reflection $`A_v(k)`$ on a common enlarged purifier. For the symmetric contraction $`H=F_{k,+}-F_{k,-}`$ use

```math
\begin{pmatrix}H&\sqrt{I-H^2}\\ \sqrt{I-H^2}&-H\end{pmatrix}
```

with the extra coordinate initialized in its first block. Let $`\psi_v`$ denote this enlarged purification. Define

```math
\gamma_v=\langle\psi_v,A_v(2)A_v(1)A_v(0)\psi_v\rangle.
```

The number is real, even though the matrix product need not be symmetric. Assign label zero for $`\gamma_v\ge0`$ and one otherwise. The construction uses only the marginal at that vertex and works simultaneously for every incident edge.

Fix an edge. Dilate its four-outcome measurement on the signals to a projective measurement with a fresh ancilla. Explicitly, map a vector $`w`$ to $`\sum_t\sqrt{M_t}w\otimes|t\rangle`$, extend the isometry from the initialized subspace to a real orthogonal transformation and pull the coordinate projectors back. The three sign observables $`T_k`$ are commuting reflections and $`T_0T_1T_2=-I`$. They commute with the purifier observables $`B_k=A_u(k)\otimes A_v(k)`$. For the product purification with the fresh ancilla $`\psi`$, conditional error $`p_k`$ gives

```math
\|(T_k-B_k)\psi\|^2=2-2\langle T_k B_k\rangle=4p_k .
```

Replace $`T_2`$ first in $`T_0 T_1 T_2\psi`$, commute $`B_2`$ to the left, and repeat with $`T_1,T_0`$. Every factor preserves norm. With $`p=(p_0+p_1+p_2)/3`$,

```math
2+2\gamma_u\gamma_v
=\|(-I-B_2B_1B_0)\psi\|^2
\le 4\left(\sum_k\sqrt{p_k}\right)^2\le36p .
```

Equal labels imply $`\gamma_u\gamma_v\ge0`$. The desired error floor follows. The ordering in the product matters since the three purifier measurements need not commute. In complex theory a purely imaginary cubic expectation can make the cross term negative even for identical sources.

## Step 2. Charge the difficult edges without double counting

For equal-label endpoints, restoring their genuine shared state improves the score by at least $`1/18-\delta`$. The average score is the expectation of an effect on their initial registers, obtained by pulling the receiver decision back through the input-conditioned channels and averaging over inputs. Thus the trace distance to the product of this pair's marginals is at least that gap. Pinsker's inequality in bits gives

```math
I(A_u:A_v)_\rho\ge 2(1/18-\delta)^2/\ln 2.
```

Summing over **all** such edges could charge the same correlations repeatedly. Instead take any forest of them. Root each tree and list vertices with parents before children. The entropy chain rule decomposes $`C(\rho)`$ into mutual information of each vertex with all its predecessors. Discarding all predecessors except its parent cannot increase mutual information. Therefore

```math
C(\rho)\ge\sum_{uv\ {\rm in\ the\ forest}} I(A_u:A_v)_\rho .
```

This argument permits overlapping pairs, including a vertex used as a parent arbitrarily many times. The entropy tools are standard, see [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Chapter 5.

## Step 3. Identify the graph quantity

For a binary labeling $`c`$, let $`G_c`$ retain exactly those edges with equal endpoint labels and include every vertex. Let $`b_c`$ be its number of connected components, counting isolated vertices. A spanning forest has $`|V|-b_c`$ edges. In fact

```math
r(G)=\min_c (|V|-b_c).
```

Contracting a spanning tree of each component leaves only edges between different labels, giving one inequality. Conversely any sequence of contractions ending in a bipartite graph partitions the original vertices into connected groups. Lift the final bipartition to labels of all original vertices. Every equal-label edge is internal to a group and each group is connected by internal edges, so the number of contractions was $`|V|-b_c`$. This proves equality and finishes the lower bound for the labels supplied by Step 1.

## Step 4. An exact classical protocol

Take a minimizing binary labeling and a proper three-coloring $`q_v\in\{0,1,2\}`$ of the original graph. Each vertex independently chooses a sign triple of parity $`(-1)^{c_v}`$ uniformly among those whose coordinate $`k`$ equals $`s_v`$. After sign averaging the triple is uniform among its four parity-compatible values for any axis.

Across distinct binary labels, multiply the two triples coordinate by coordinate. This gives odd parity and the correct product. For equal labels the receiver must know which coordinate to preserve while fixing parity. In each nontrivial component of $`G_c`$ supply an independent uniform ternary key $`Z`$ shared by its vertices. Vertex $`v`$ also sends

```math
m_v=Z+q_v k\pmod 3 .
```

This symbol is uniform locally and independent of the sign triple conditioned on the axis. On an equal-label edge the difference $`m_u-m_v`$ gives $`k`$ uniquely because the colors differ. Keep the product at that coordinate and choose the other two signs to satisfy odd parity. Isolated vertices require no key. The cost is the sum of component sizes minus one per component, multiplied by $`\log_2 3`$. This proves the upper bound and states exactly where unconditional local hiding enters.

For a general graph one can instead take $`h=\lceil\log_3(1/\delta)\rceil`$ independent keys per component. On each copy each vertex privately draws a fresh uniform ternary slope and sends it along with the masked symbol. Conditional on all its slopes, a single vertex's symbols remain independent and uniform. On a fixed equal-label edge the chance of no distinct slopes is $`3^{-h}`$. Use any odd answer on that event. The resulting guarantee is per edge and does not require all edges to succeed for the same random draws.

## Examples and boundaries

- On a bipartite graph opposite binary parities suffice without dependence.
- A single odd cycle of any length needs one contraction. Its cost stays bounded even as its path length grows.
- For $`m`$ triangles meeting at one common vertex and otherwise disjoint, each triangle contains a monochromatic edge. Choosing one per triangle always gives a forest, so $`r(G)\ge m`$. Giving all outside vertices the opposite label from the center realizes $`m`$. Removing the central vertex would eliminate every odd cycle, yet the information cost grows linearly. Counting disjoint triangles alone misses this effect.

[Weilenmann, Gisin and Sekatski](https://arxiv.org/abs/2502.20102) studied partial source independence in real quantum networks and shared resources for complex simulation. [Chen and Ma](https://arxiv.org/abs/2612.43091) give a sharper triangle analysis for independent sources. The question here is the graph-wide total correlation needed under marginal hiding. It differs from [testing the handedness of a given qubit channel](https://github.com/GoGoKo699/Qubit-Channel-Handedness) or [reading a Bloch triad with limited memory](https://github.com/GoGoKo699/Quantum-Chirality-Receiver). No claim is made about unconditional hiding of the axis from a pair, a receiver with shared side information, or average success over a graph with negligible weight on hard edges.

The [finite checks](../verification/check.py) compare the forest formula with direct contractions, enumerate the ternary protocol and test its dependence on unequal colors.
