# What can a single source hide?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 2 and 5.

Write an axis choice as a classical input and read the outputs as density operators. Equal single-source states hide the local basis, yet a common comparison can reveal relations. Entropy quantifies what the sources had to share before that input arrived.

The first 10 steps establish the objects needed to ask **what can a single source hide?** The remaining 20 develop the argument for **which graph constraints force a shared record?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · List the four admissible odd sign triples.

**M02** · Calculate the sign-averaged state of a Pauli eigenbasis.

**M03** · Verify joint commutation of the three paired Pauli observables.

**M04** · Compute their product and infer the parity condition.

**M05** · Construct independent opposite-parity packets on a single edge.

**M06** · Extend those packets to a bipartite graph.

**M07** · Find the parity obstruction on a triangle.

**M08** · Distinguish single-signal axis hiding from two-signal hiding.

**M09** · Write down the joint resource before the common axis is chosen.

**M10** · Calculate total correlation for a copied ternary variable.

## Which graph constraints force a shared record?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M11** · Express the error of a comparison as a linear functional of the prior.

**M12** · Construct the canonical purification of a real marginal.

**M13** · Derive the two steering effects on the support.

**M14** · Dilate each effect difference to a reflection.

**M15** · Construct the common four-outcome receiver dilation.

**M16** · Relate the vector distance of sign reflections to mismatch probability.

**M17** · Telescope the comparison in the correct reverse order.

**M18** · Explain why a real ordered cubic expectation supplies a binary label.

**M19** · Prove the equal-label lower error bound.

**M20** · Convert the improvement in error into a trace distance bound.

**M21** · Apply Pinsker in base-two units.

**M22** · Order a rooted forest and use the entropy chain rule.

**M23** · Count the rank of a monochromatic spanning forest.

**M24** · Contract the monochromatic components.

**M25** · Lift a final bipartition back through an arbitrary contraction sequence.

**M26** · Recover the axis from two distinct ternary slopes.

**M27** · Check hiding of the complete sign packet and key symbol together.

**M28** · Calculate the cost of independent keys over all components.

**M29** · Derive the randomized slope construction for any graph.

**M30** · Compare windmill graphs with long odd cycles and run the finite checks.

[Return to the result](../README.md)
