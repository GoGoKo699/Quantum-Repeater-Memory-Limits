# From noisy waiting to an entanglement-rate limit

Two distant laboratories want reliable shared entanglement. A chain of intermediate stations can create Bell pairs over short elementary links and join them into a longer pair. Generation succeeds at random times. Successful qubits wait in memory, where noise changes the resource they carry.

The central quantity is the **accumulated storage exposure of the qubits that supplied the final pair**. It can grow in proportion to chain length even when collecting all elementary successes takes only logarithmic time. This project turns that observation into a bound covering every permitted adaptive scheduling policy and collective endpoint distillation.

The [thirty-milestone map](MILESTONES.md) gives the detailed understanding targets. The [Wilde source bridge](SOURCE_BRIDGE.md) supplies the state, channel, entropy and operational foundations; the linked project proofs establish the repeater-specific steps developed here.

## 1. The resource and the rules

A Bell pair is a shared two-qubit state

```math
|\phi_2\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},
\qquad \Phi_2=|\phi_2\rangle\langle\phi_2|.
```

Each qubit separately has a maximally mixed state, yet the joint state is entangled. One perfect Bell pair supplies one **ebit**. A density operator also describes imperfect pairs and statistical mixtures, including uncertainty caused by an inaccessible noise environment. These distinctions begin in [M01–M02](MILESTONES.md#m01).

The [model](../science/model.md) has $`n`$ elementary edges. Each edge permits at most one attempt per slot, independently successful with fixed probability $`p`$. Success is heralded and supplies a fresh perfect Bell pair. Arbitrarily many noisy interior buffers are allowed. Interior stations may join adjacent interval links by ideal Bell measurements, track Pauli corrections, discard links and reset buffers. Classical communication and local processing take no modeled time.

Every occupied interior qubit undergoes independent Markov depolarization: storage for time $`s`$ contracts its Bloch vector by $`e^{-s/\tau}`$. The lifetime $`\tau`$ is measured in source-slot units. The assumption concerns the joint noise process, not just separate decay curves.

Endpoint memories are ideal. The endpoints can process completed pairs jointly by local operations and classical communication, abbreviated **LOCC**. Extracted systems never reenter the chain, and unfinished terminal qubits cannot interact with the endpoint bank. Interior purification, encoding, error detection, backtracking swaps and accessible noise-environment records are excluded. These resource boundaries are collected in [M13](MILESTONES.md#m13).

## 2. A complete three-edge history

Consider vertices $`0,1,2,3`$ and retained elementary birth times

```math
(t_1,t_2,t_3)=(1,3,2).
```

Edge 1 supplies its pair at time 1, edge 3 at time 2, and the middle edge at time 3. At time 3, both interior stations possess the two local qubits needed for their Bell measurements. The measurements use distinct physical registers and can occur in either order with zero processing time.

| Interior node | Birth times of its two qubits | Swap time | Local exposure |
| --- | --- | ---: | ---: |
| 1 | 1 and 3 | 3 | $`(3-1)+(3-3)=2`$ |
| 2 | 3 and 2 | 3 | $`(3-3)+(3-2)=1`$ |

The completed pair arrives at time $`T=3`$ with total interior exposure $`A=3`$. The endpoint qubits also waited, but their memories are ideal and add no noise exposure.

Now delay only node 1's swap until time 4. Node 2 can still join edges 2 and 3 at time 3, creating a link from vertex 1 to vertex 3. At time 4, node 1 joins that link to edge 1. Its two local qubits have each waited an additional slot, so $`A=5`$ and $`T=4`$. Delaying one interior swap by $`\delta`$ adds $`2\delta`$ exposure.

For a general completed lineage, let $`s_i`$ be the swap time at interior node $`i`$. Then

```math
A=\sum_{i=1}^{n-1}(2s_i-t_i-t_{i+1})
\ge\sum_{i=1}^{n-1}|t_i-t_{i+1}|
=\mathrm{TV}(t).
```

The inequality holds because a swap cannot precede either input's birth. The adjacent-time total variation is a lower bound on exposure; the delayed schedule has the same $`\mathrm{TV}=3`$ but larger $`A`$.

Completion time is a different quantity. Changing the births to $`(1,3,1)`$ leaves ASAP completion at time 3 but raises exposure to 4. The [genealogy and exposure proof](../science/adaptive_converse.md#source-genealogies-and-storage-exposure), developed in [M16–M17](MILESTONES.md#m16), extends this bookkeeping to arbitrary permitted schedules and buffers.

## 3. Exposure determines a state, not just a fidelity

Under depolarization, the corrected output is

```math
W(v)=v\Phi_2+(1-v)\frac{I_4}{4},
\qquad v=e^{-A/\tau}.
```

The visibility $`v`$ records the surviving Bell component. This state is entangled exactly when $`v\gt1/3`$. Take $`\tau=3`$ in the worked example. Immediate swapping gives $`v=e^{-1}\gt1/3`$, whereas the delayed swap gives $`v=e^{-5/3}\lt1/3`$. The delayed depolarizing output is separable.

Pure phase noise gives a different state at the same attenuation:

```math
Z(v)=\frac{1+v}{2}\Phi^+
     +\frac{1-v}{2}\Phi^-,
```

where $`\Phi^+=\Phi_2`$ and $`\Phi^-`$ projects onto $`(|00\rangle-|11\rangle)/\sqrt2`$. Unlike $`W(v)`$, this state occupies only two Bell components and remains entangled for every $`v\gt0`$. Both schedules therefore retain phase-noisy entanglement.

Equal coherence attenuation does not specify the full quantum state. The distinction matters because the endpoints can distill many raw pairs collectively. A raw-state calculation alone has not yet bounded that final rate. The threshold appears in [M18](MILESTONES.md#m18), and its operational noise comparison is completed in [M29](MILESTONES.md#m29).

## 4. Count potential successes before a policy selects them

The three-edge example also distinguishes two probability statements. Under first-success acquisition, the history $`(1,3,2)`$ requires edge 2 to fail twice and edge 3 once before succeeding. Its probability is

```math
p^3(1-p)^3.
```

A different controller can attempt edge 1 only at time 1, edge 3 only at time 2, and edge 2 only at time 3. All three designated attempts succeed with probability $`p^3`$. When they do, the retained profile and storage exposure are identical. Selected source times therefore need not follow the first-success distribution.

The converse supplies an independent Bernoulli variable for every potential edge-slot trial, including unused trials. Every completed pair consumes one source leaf on each edge; two outputs cannot reuse the same leaves. Each **fixed potential tuple** requires $`n`$ independent successes and has probability $`p^n`$. This is not a probability assigned after conditioning on the controller's adaptive selection.

An entangled depolarizing delivery requires

```math
\mathrm{TV}(t)\le A\lt\tau\ln3.
```

Birth times are integers, even when swap times are real. Thus the exact integer budget is

```math
a_\tau=\lceil\tau\ln3\rceil-1,
\qquad \mathrm{TV}(t)\le a_\tau.
```

There are at most $`H`$ choices for the first birth time within $`H`$ slots. The signed integer increments with total absolute value at most $`a`$ number

```math
K(n,a)=\sum_{j=0}^{\min(n-1,a)}
2^j\binom{n-1}{j}\binom aj.
```

Choose the nonzero positions, their signs and their positive magnitudes. Counting every successful potential profile gives

```math
\mathbb E N_{\mathrm{ent}}(H)
\le Hp^nK(n,a_\tau).
```

The [pointwise injection](../science/adaptive_converse.md#counting-potential-successful-profiles) behind this expectation is the central step in [M19](MILESTONES.md#m19). It includes replacements, selective discards, pipelining and feedback without treating chosen histories as independent.

## 5. Why the count also constrains endpoint distillation

Separable raw marginals alone would not justify a bound for a correlated stream. The proof establishes a stronger [causal invariant](../science/adaptive_converse.md#conditional-product-invariant): conditional on the complete observed history $`h`$, the state factors as

```math
\Omega_h=\sigma_h\otimes
\bigotimes_{\ell\in\mathcal L(h)}W(v_\ell(h)).
```

Here $`\sigma_h`$ is the entire extracted endpoint bank and $`\mathcal L(h)`$ is the set of active links. The endpoint bank may already contain complicated collective processing.

Fresh generation adds an independent factor. Product memory channels preserve factorization. For each corrected Bell outcome $`m`$,

```math
\mathcal B_m(W(u)\otimes W(v))
=\frac14W(uv).
```

The factor $`1/4`$ is the outcome probability; the normalized output is $`W(uv)`$. The outcome supplies a correction label, not a hidden-noise record. In the three-edge example, the two measurements have sixteen branches of probability $`1/16`$, all giving the same corrected state. Endpoint instruments act only on $`\sigma_h`$. Their outcomes can change subsequent scheduling while preserving the invariant on each causal branch. Hidden errors and future measurement outcomes are never conditioned on.

On extraction, the new endpoint state is $`\sigma_h\otimes W(v)`$. Entanglement of formation, $`E_F`$, is a mixed-state resource measure obtained by minimizing average pure-state entanglement over ensemble decompositions. Its subadditivity gives

```math
E_F(\sigma_h\otimes W(v))
\le E_F(\sigma_h)+E_F(W(v)).
```

A separable arrival contributes zero; any two-qubit arrival contributes at most one ebit. LOCC cannot increase expected $`E_F`$ across all measurement branches. Consequently the endpoint budget is bounded by $`\mathbb E N_{\mathrm{ent}}(H)`$. This uses neither additivity of $`E_F`$ nor equality between $`E_F`$ and an achievable distillation yield. [M15](MILESTONES.md#m15) and [M20](MILESTONES.md#m20) connect the invariant to this accounting.

## 6. Charge a fixed output, including failures

A rate protocol has a deterministic source horizon $`H`$ and predetermined target size $`k_H`$. Its output is compared with $`k_H`$ perfect ebits using

```math
\varepsilon_H=
\frac12\left\|\rho^{(H)}-\Phi_{2^{k_H}}\right\|_1.
```

The output averages over every branch, including failures and aborts. A rare successful branch cannot supply a rate while its probability is ignored. The definition takes $`H\to\infty`$ at fixed $`n,\tau,p`$, requiring $`\varepsilon_H\to0`$, before studying increasing chain length.

Nearly perfect target registers require nearly $`k_H`$ units of the entanglement budget. The [fixed-target argument](../science/adaptive_converse.md#from-entanglement-budget-to-vanishing-error-ebits) applies a free bilateral twirl preserving target overlap. Conditional-entropy concavity and the resulting isotropic spectrum give, for $`\varepsilon_H\le1/2`$,

```math
E_F(\rho^{(H)})
\ge(1-2\varepsilon_H)k_H-h_2(\varepsilon_H),
```

where $`h_2`$ is binary entropy. Only the designated target registers enter; the endpoint ancillas can be arbitrarily large. Combining the budget and source count gives

```math
(1-2\varepsilon_H)k_H-h_2(\varepsilon_H)
\le H\min\{p,\ p^nK(n,a_\tau)\}.
```

The additional bound $`p`$ charges every delivery to a distinct successful trial on one fixed edge. These steps join [M21–M22](MILESTONES.md#m21).

For a matching lower bound, attempt every edge each slot and discard partial successes. An all-edge-success slot produces a perfect pair immediately, with probability $`p^n`$. Over many slots, any fixed target rate below $`p^n`$ has vanishing shortage probability.

If $`\tau_n=o(n)`$, then $`\ln K(n,a_{\tau_n})=o(n)`$. The two bounds therefore imply

```math
\boxed{\ln R_n(\tau_n,p)=n\ln p+o(n).}
```

The correction divided by $`n`$ vanishes. Its size can still matter for a long chain. When $`\tau\le1/\ln3`$, the cutoff is zero and the exact rate is $`R_n=p^n`$.

### How to attain the sublinear scheduling gain

Divide the chain into contiguous blocks of at least two edges. In slot 1, attempt every edge. In each block, scan the heralded results from a predetermined end and retain the initial run of successes if it is nonempty and stops before the block ends. Discard any other successes. In slot 2, try the other edges in each block. A frame succeeds if all blocks have an allowed initial run and all the required slot-2 attempts succeed. Swapping as soon as the two selected neighboring qubits are present makes the storage exposure equal the variation in their birth times.

Alternate the scan direction between neighboring blocks. For two blocks of four edges, one successful choice of retained runs gives the birth times

```math
(1,1,2,2\mid 2,1,1,1).
```

Each block contributes one transition between slots. The equal times at the block boundary mean it contributes zero. Each scan can stop at any of $`m-1`$ positions in a block of length $`m`$. A given run length $`k`$ requires $`k`$ consecutive slot-1 successes, then a slot-1 failure, then $`m-k`$ slot-2 successes. These disjoint cases give the block acceptance probability $`(m-1)(1-p)p^m`$. The extra successes discarded in slot 1 impose no additional condition.

With $`a`$ blocks, there are $`a`$ units of exposure and all accepted pairs have visibility $`e^{-a/\tau}`$. Choose $`a<\tau\ln3`$ so the pairs can be distilled at the endpoints. The factor from the possible run lengths is roughly $`(n/a)^a`$ for balanced blocks. When $`p`$ is fixed and $`\tau_n\to\infty`$ with $`\tau_n=o(n)`$, the [matching profile-count bound and schedule](../science/scheduling.md) yield the rate law

```math
\ln R_n(\tau_n,p)=n\ln p+(\ln3+o(1))\tau_n\ln(n/\tau_n).
```

For fixed $`\tau>0`$, the same mechanism gives $`R_n=\Theta_{p,\tau}\bigl(p^n n^{\lceil\tau\ln3\rceil-1}\bigr)`$. The optimal growing-lifetime coefficient is $`\tfrac12\ln3`$ for protocols that run one first-success cycle at a time, attempt every unfinished edge in every active slot and reset fully between cycles. The attaining first-success scheme uses isolated late interior edges, each costing two transitions. The alternating schedule pays one per block. The formal comparison counts all admissible first-success profiles for the upper bound. Both slots of every frame count, and the rate includes distillation across many frames. Follow [M24](MILESTONES.md#m24) for the proof route.

## 7. Constructive rates and the remaining gap

The ASAP/reset construction uses iid geometric first-success times $`G_i`$. Its duration and exposure are

```math
T_n=\max_iG_i,
\qquad A_n=\sum_{i=1}^{n-1}|G_i-G_{i+1}|.
```

At fixed $`p`$, $`\mathbb ET_n=\Theta(\ln n)`$, while $`\mathbb EA_n=(n-1)\mu_p`$, with $`\mu_p=2(1-p)/(p(2-p))`$. These are inherited ASAP ingredients, attributed in [achievability](../science/achievability.md#the-asapreset-protocol).

The average raw visibility is $`\mathbb E e^{-A_n/\tau}`$, not generally $`e^{-\mathbb EA_n/\tau}`$. A cycle's quality and duration are correlated. To meet a fixed deadline, choose a deterministic number of cycles below $`H/\mathbb ET_n`$ and compare with an infinite-run iid reference. The actual protocol declares failure if those cycles finish late. The timeout probability vanishes and is charged to the unconditional error. This [timing lemma](../science/achievability.md#from-reset-cycles-to-deterministic-horizon-rates), central to [M27](MILESTONES.md#m27), avoids an unjustified iid claim about pairs selected merely because they arrived by the deadline.

For $`\tau=\kappa n`$ and $`\kappa\gt\mu_p/\ln3`$, Jensen's inequality supplies a common entangled Werner input. Finitely many endpoint recurrence rounds followed by hashing give a positive constant yield, including all acceptance costs. The resulting rate is $`\Omega(1/\ln n)`$.

### Refresh without delaying a swap

Take first-success times $`(1,3,1)`$ on three edges. Both swaps are scheduled for slot 3. Each outer edge has an intact pair after slot 1. Try to refresh each of those pairs in spare ports in slots 2 and 3. Keep an incumbent if a trial fails and replace it if the trial succeeds. Apply the slot-3 replacements before the two swaps. If both outer attempts succeed in slot 3, the kept birth profile is $`(3,3,3)`$ and exposure drops from four units to zero. The raw pair still arrives in slot 3, and the four refresh attempts are charged.

The same calculation for geometric clocks gives a strictly smaller exposure per edge across long chains. At $`p=1/2`$, refresh achieves an inverse-logarithmic rate above $`\kappa\approx1.015505`$, while every first-success full-reset policy is exponentially suppressed below $`\kappa\approx1.213652`$. See [M28](MILESTONES.md#m28) and the [refresh proof](../science/linear_refresh.md).

### Crossing a fresh failure

Suppose a link from the left terminal reaches a group of five edges at slot 5. A mark in the table means an elementary success.

| Slot | Edge 1 | Edge 2 | Edge 3 | Edge 4 | Edge 5 |
| --- | --- | --- | --- | --- | --- |
| 4 | Miss | Hit | Hit | Hit | Miss |
| 5 | Hit | Hit | Miss | Miss | Hit |

In slot 4, join edges 2 through 4 immediately. Their two outer qubits survive into slot 5. In slot 5 the fresh prefix ends at edge 2. The stored segment covers the first fresh failure and reaches one edge farther, satisfying the rule for $`d=2`$. Its left qubit is at the station between edges 1 and 2. Use fresh edge 1, the entire old segment, then fresh edge 5. Discard the fresh pair on edge 2. Trying to keep it would require splitting the already joined segment.

The source times are $`(5,4,4,4,5)`$. Both stored ends aged by one slot. The total exposure from this group is two. In spatial order, the times decrease once, stay flat and increase once. That makes **one turn**. The older segment let the packet cross both failures without another slot of waiting. Whether this helps on average requires a calculation over all flags.

For $`p=1/2`$ the mean fresh prefix length is one. A nonempty prefix followed by at least two old successes at the first fresh failure has probability $`1/8`$. In that case the extra length from the failure onward averages three edges. A crossing costs two storage intervals and a wait costs one. Away from the terminal boundary the mean advance and mean exposure per decision are therefore

```math
1+\frac{3}{8}=\frac{11}{8},
\qquad
2\cdot\frac18+1\cdot\frac78=\frac98.
```

Their ratio is $`9/11`$ units of exposure per edge. This ratio by itself describes the progress of a single packet. For a throughput claim, [the construction](../science/turns.md#moving-many-packets-at-once) sends a number of packets proportional to the number of groups, charges all queueing, and makes the fraction of aborted frames small. At $`\kappa=0.8`$, the available exposure per edge tends to $`0.8\ln3`$, strictly between $`9/11`$ and one. The [few-turn converse](../science/turns.md#few-turns-constrain-the-available-histories) shows why restricting the number of turns to a sublinear function loses this opportunity.

## 8. Finite bounds and the role of the noise channel

Charging each arrival its actual $`E_F`$ places the ten-edge example $`p=1/2,\tau=1`$ between $`0.0009765625`$ and approximately $`0.0011180486`$ ebits per slot. For the minimum-variation profile, jumping one slot means an attempt at the preceding time failed. This halves the excess above the synchronized rate and lowers the upper estimate to about $`0.00104730556`$. Follow [M23](MILESTONES.md#m23) and [M25](MILESTONES.md#m25) for the two steps.

For pure phase noise, positive hashing yield survives at every positive visibility. The [noise comparison](../science/noise_comparison.md) proves zero leading chain-length exponent for every diverging lifetime, including sublinear ones. That rate can still be tiny and require large coding blocks.

The [global synthesis](MILESTONES.md#m30) is therefore resource-specific: unlimited noisy buffering and ideal classical coordination leave the depolarizing exponent intact at fixed source bandwidth. Increasing generation bandwidth, changing the noise channel, adding intermediate quantum error mitigation or coupling protected endpoint systems back into unfinished links changes the question. The result establishes a precise limit for the stated architecture, with its inherited ingredients and remaining gaps visible.
