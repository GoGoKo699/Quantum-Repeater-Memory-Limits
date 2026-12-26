# Learning route

The project asks how much an adaptive controller can recover from noisy memories in a quantum repeater chain. Understanding the answer requires both quantum-state reasoning and a careful account of successful source events and elapsed time.

The single educational anchor is Mark M. Wilde's *From Classical to Quantum Shannon Theory*, using the author notes dated 5 December 2021. The [source bridge](SOURCE_BRIDGE.md) identifies the exact version and relevant sections, translates its notation, and separates textbook foundations from the arguments supplied by this project. Reading the whole book is unnecessary.

## Choose a route

| Purpose | Reading route |
| --- | --- |
| See the physical mechanism in a small chain | [Worked tutorial](TUTORIAL.md), then [interpretation](../science/interpretation.md) |
| Build a connected understanding of the project | [Thirty milestones](MILESTONES.md), with the [source bridge](SOURCE_BRIDGE.md) beside the map |
| See how selective retention improves the rate | [Worked two-slot frame](TUTORIAL.md#how-to-attain-the-sublinear-scheduling-gain), then [the sharp scheduling law](../science/scheduling.md) |
| See why a stored segment can pay for both ends | [Cross a fresh failure](TUTORIAL.md#crossing-a-fresh-failure), [follow the turn bound](../science/turns.md#few-turns-constrain-the-available-histories), then [overlap packets](../science/turns.md#moving-many-packets-at-once) |
| Compare refresh and first-success at linear lifetime | [Worked three-edge example](TUTORIAL.md#refresh-without-delaying-a-swap), then [the refresh proof](../science/linear_refresh.md) |
| Look up a prerequisite or notation difference | [Verified section map](SOURCE_BRIDGE.md#section-map) and [notation](SOURCE_BRIDGE.md#notation) |
| Reconstruct the formal argument | [Operational model](../science/model.md), [adaptive converse](../science/adaptive_converse.md), then [finite bounds](../science/finite_bounds.md) |
| Reproduce the finite examples | [Verification guide](../verification/README.md) |

The milestone map has two phases. Background and preliminaries assemble the local quantum objects, probabilistic resources and operational rate definition. Narrative and innovation use the source genealogy, adaptive counting and endpoint entanglement budget to explain the sharp scheduling law, the linear-lifetime constructions and the role of the noise channel. Each milestone records an understanding target, earlier dependencies, its role in the story and precise source pointers.

The map is common scientific material. It records neither a reader's progress nor an assessment procedure. The worked tutorial explains a representative route through it; the complete statements and proofs remain in the [science pages](../science/README.md).

[Return to the repository overview](../README.md).
