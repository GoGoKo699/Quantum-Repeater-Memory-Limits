# When an older link improves the rate

Consider a chain whose memory lifetime grows linearly with its length. When a source fails, a repeater can wait for another try or use a segment prepared one slot earlier. Both ends of the older segment have already spent time in storage. Why pay for both? If the segment crosses several edges, it can save more waiting than it costs.

We use the [Bell-link model](model.md) throughout. Let $`p\in(0,1)`$ be fixed, $`q=1-p`$, $`\tau_n/n\to\kappa\in(0,\infty)`$ and $`c=\kappa\ln 3`$. A slot allows one attempt per edge. Every occupied intermediate qubit is subject to independent Markov depolarization. The endpoints have ideal storage and may distill jointly by LOCC. Intermediate stations can join adjacent links by Bell swaps. All flags, classical messages and local operations are instantaneous. The source horizon tends to infinity at each fixed chain length before the large-chain limit.

## A rate separation

Read the elementary birth slots $`t_1,\ldots,t_n`$ of an extracted pair from left to right. Drop zero increments and count changes of sign of the remaining increments. Call each change a **turn**. For example, $`(4,5,5,4,4,6)`$ has two turns. A flat profile has none. This statistic counts changes of direction in the source times along the chain. A controller remains free to choose its swap order.

Write $`R_n^{(b_n)}`$ for the optimal distilled rate with at most $`b_n`$ turns per raw extraction. For every sequence of nonnegative integer caps $`b_n=o(n)`$,

```math
\lim_{n\to\infty}\frac{\ln R_n^{(b_n)}}{n}
=
\begin{cases}
\ln p+(1+c)\ln(1+c)-c\ln c+c\ln q,& c\lt q/p,\\
0,& c\ge q/p .
\end{cases}
```

For $`c\gt q/p`$ even zero turns suffice for rate $`\Theta(1)`$. For each $`c\lt q/p`$ there is a $`\delta\gt0`$ for which even $`\lfloor\delta n\rfloor`$ turns give exponentially small rate. At equality the exponent statement alone applies.

For unrestricted profiles choose any fixed integer $`d\ge1`$ and put

```math
u=\frac{p}{q},\qquad
\rho=p^{d+1},\qquad
a_d=\frac{1+\rho}{u+\rho(d+u)}.
```

A causal schedule achieves $`R_n=\Theta(1)`$ whenever $`c\gt a_d`$. Since $`a_d\lt 1/u=q/p`$, the open interval between these bounds gives a separation at every fixed source probability. The schedule uses $`O(n)`$ noisy buffers per intermediate station as a sufficient allocation.

At $`p=1/2`$ and $`d=2`$, the interval is

```math
\frac{9}{11\ln 3}\lt\kappa\lt\frac{1}{\ln 3},
\qquad\text{approximately } (0.744741,0.910239).
```

The [unrestricted converse](#a-stronger-bound-for-every-schedule) proves exponential suppression below approximately $`0.295887`$ at this probability. The exact unrestricted transition is open.

## Few turns constrain the available histories

The [genealogy and endpoint budget](adaptive_converse.md) give three facts. Every raw pair has exposure $`A\ge\sum_{i=1}^{n-1}|t_{i+1}-t_i|`$. Entanglement requires $`A\lt\tau_n\ln3`$. Finally, each first-edge slot can supply at most one extraction, and the expected number of entangled arrivals bounds the fixed-output ebit rate after division by the horizon. These facts hold under adaptive scheduling and collective endpoint processing.

Set $`a=\lceil\tau_n\ln3\rceil-1`$. Presample independent source flags on all integer slots, extending outside the actual horizon only to relax the upper bound. Fix the first-edge slot. Divide the $`n-1`$ increments into $`r`$ nonempty runs of constant direction, allowing ties. Assign a zero increment to either adjacent run as needed. A flat profile uses one run. Specify the run lengths, signs and total distances, the latter nonnegative integers with sum at most $`a`$. These data determine each run's starting time. For $`n\ge2`$ the number of descriptions is at most

```math
D_n=\sum_{r=1}^{\min(n-1,b_n+1)}
2^r\binom{n-2}{r-1}\binom{a+r}{r}.
```

For each fixed description begin at the prescribed time of each run. On every **new** edge of that run, take the first success weakly ahead in its direction, searching backward for a decreasing run. This is a test on the potential flags. A feasible profile always travels at least as far. Indeed the greedy search starts no farther along than the corresponding profile at each step, so the profile's next success is available to the search. Restart the test at the prescribed time at a turn, even if the greedy walk ended early. The boundary edge was already charged in the previous run.

Every next edge is independent of the search so far. Thus the $`n-1`$ greedy distances are independent copies of $`G`$ with $`\Pr(G=k)=p q^k`$ for $`k\ge0`$. A feasible description requires their sum to be at most $`a`$. Summing over descriptions and over initial slots, and charging the first success, gives

```math
R_n^{(b_n)}\le D_n\,p\Pr(G_1+\cdots+G_{n-1}\le a).
```

The binomial estimate $`\binom{N}{k}\le(eN/k)^k`$ gives $`\ln D_n=o(n)`$ for sublinear caps. For caps at most $`\delta n`$ the limit superior of $`n^{-1}\ln D_n`$ tends to zero as $`\delta\downarrow0`$.

The sum has mass $`\binom{n-2+k}{k}p^{n-1}q^k`$ at $`k`$. Below its limiting mean per edge $`q/p`$, consecutive masses increase up to the cutoff for large $`n`$. The last mass and the sum differ by a factor at most $`a+1`$. Stirling's formula yields the stated exponent. It increases to zero at $`c=q/p`$, proving strict negativity below that point and the claim for sufficiently small linear caps. For larger $`c`$ use $`R_n\le p`$.

For the matching lower bound fix $`0\lt c'\lt\min(c,q/p)`$. Use frames of $`1+\lfloor c'n\rfloor`$ slots. Demand first-edge success at the first slot, then move right using the earliest possible successes, including ties. Attempt all remaining edges in each slot and join the available prefix immediately. Only the advancing end waits. Frame success has probability $`p\Pr(\sum G_i\le\lfloor c'n\rfloor)`$ and exposure then equals the sum of the waits. The visibility exceeds $`1/3`$ by a uniform margin for large $`n`$. The [fixed-output conversion](#from-frames-to-distilled-ebits) below costs a constant yield factor and the frame duration. Take $`n`$ large first and then increase $`c'`$ to $`\min(c,q/p)`$.

## Using a segment from the preceding slot

We first specify service of one incoming link from the left terminal through a group of $`B`$ edges. Call this link the packet. To advance it, a Bell swap consumes its moving end and the left end of a new segment. The right end of that segment becomes the new moving end.

At the start of a decision, edge $`\ell`$ is the next edge to cross. There is no usable old pair on this edge. In the preceding slot, every maximal consecutive run of successes to its right was swapped immediately into a segment. These old segments are still intact. Initialize the condition by reserving one preceding slot for preparation and discarding its first-edge success if any.

Use all fresh flags for the current slot. Suppose the fresh run beginning at $`\ell`$ contains $`J`$ successes and first fails at $`j=\ell+J`$. If the run reaches the end of the group, join it and finish. Otherwise use the following rule.

1. **Cross the failed edge** if $`J\ge1`$ and there are at least $`d`$ old successes starting at $`j`$. The old segment covering $`j`$ starts at some $`k`$ with $`\ell\lt k\le j`$. Let $`R`$ count its successes from $`j`$ onward. Use the fresh prefix only through $`k-1`$, then join the **whole** old segment. Its two ends each waited one slot. Advance $`J+R`$ edges in total. Restart in this same slot at the next old failure $`j+R`$, using the same set of fresh flags.
2. **Wait** in every other case. Join all $`J`$ fresh successes. Swap each untouched run of fresh successes to the right of $`j`$ into a segment for the next slot. The packet waits one slot at $`j`$. Restart there, with $`j`$ now the known old failure.

A crossing never requires breaking a previously joined segment. A second decision in a slot uses only unconsumed edges. The [worked example](../learning/TUTORIAL.md#crossing-a-fresh-failure) shows why the prefix can have to stop before its last available fresh link.

### Exposure per edge

For the calculation extend the group by fictitious independent flags. In the physical rule, if fewer than $`d`$ old positions remain, fill the unused tests with independent classical coins of bias $`p`$. The rule needs at most $`d-1`$ coins for a boundary test. Use only the physical part of the indicated segment and finish upon crossing the group boundary.

In an unbounded row, reveal the flags used by the decision. At a crossing the old suffix beyond the first old failure after the segment is still independent. The fresh suffix beginning at that old failure is also untouched because no fresh flag beyond $`j`$ was used. After waiting, the fresh suffix beyond $`j`$ becomes the old suffix, independent of the decision, and the next slot is independent. Preparing the old segments can be done from all the flags in their slot. The rule uses only the indicated part of that information for each decision. Consequently the following round increments are independent and identically distributed before truncation.

Let $`I`$ indicate a crossing. The fresh count satisfies $`\Pr(J=k)=q p^k`$, so $`\mathbb E J=u`$. A crossing has probability $`\rho=p^{d+1}`$. Given a crossing, $`R`$ is $`d`$ plus another geometric count of successes with mean $`u`$, independent of the positive prefix length. Set $`R=0`$ when waiting. The advance $`L`$ and exposure charge $`C`$ satisfy

```math
L=J+IR,\qquad C=1+I,\qquad
\mathbb E L=u+\rho(d+u),\qquad \mathbb E C=1+\rho .
```

Write $`X`$ for elapsed slots from starting service to finishing, and $`Y`$ for old segments used. A fresh terminal run needs no final wait. Charging both ends of a segment is conservative if the right end is an ideal terminal. Thus $`X+2Y`$ bounds the service exposure and is at most the accumulated $`C`$ through the first crossing of distance $`B`$.

Let $`N_B`$ be the number of these rounds. It is dominated by the number needed for $`B`$ events $`J\ge1`$, so it has an exponential tail for fixed $`B`$. At any remaining distance $`h\ge1`$, conditional on $`L\ge h`$ the expected overshoot is at most $`d+2u`$. If $`J\ge h`$, memorylessness gives mean excess $`u`$, plus at most $`d+u`$ in conditional mean for a bridge. If $`J\lt h`$, crossing requires $`R\ge h-J`$, whose conditional excess is at most $`d+u`$. Conditioning on the position before the terminal round gives the same bound for the final overshoot.

Whether a round is reached depends only on earlier rounds. Summing expectations of reached increments gives

```math
\begin{aligned}
\mathbb E(X+2Y)&\le\mathbb E N_B\,\mathbb E C\\
&=a_d\,\mathbb E N_B\,\mathbb E L\\
&\le a_d(B+d+2u).
\end{aligned}
```

Hence for $`c\gt a_d`$ choose a fixed integer $`B\gt a_d(d+2u)/(c-a_d)`$. This gives $`\mathbb E(X+2Y)\lt Bc`$. For the zero-turn construction use only forward fresh service instead. Then $`Y=0`$ and $`X`$ is the sum of $`B`$ geometric failure counts, with mean $`Bq/p`$.

## Moving many packets at once

One packet crossing the chain in linear time would give only inverse-linear throughput. We now overlap the packets, including the noise accumulated while they wait for each other.

Take $`M=\lfloor(n-1)/B\rfloor`$ full groups after an initial section of $`n-MB`$ edges. Use $`K=\lfloor\alpha M\rfloor`$ packets with small fixed $`\alpha\gt0`$. Reserve the first $`DK`$ slots for supplying these packets, where $`D\gt2B/p`$ is an integer. Build one packet at a time across the initial section, trying just its next edge once per slot until success, joining immediately and then advancing to the next edge in the following slot. Keep each completed packet at the group entrance. The total supply time is a sum of at most $`BK`$ independent geometric waiting times on the positive integers, each of mean $`1/p`$. A Chernoff bound makes the probability of shortage exponentially small in $`K`$. On shortage abort the frame.

Let $`t_{ij}`$ be the time group $`i`$ finishes packet $`j`$. Set $`t_{0j}=DK`$ and $`t_{i0}=0`$. With $`DK\ge2`$, start and finish according to

```math
b_{ij}=\max\{t_{i-1,j},t_{i,j-1}+2\},\qquad
t_{ij}=b_{ij}+X_{ij}.
```

Every service gets an idle preparation slot at $`b_{ij}-1`$. Attempt each available edge once before learning the slot's flags. If the group is still idle after resolving arrivals, prepare its old segments for the next slot, ignoring its first edge and replacing the previous preparation. Same-slot arrivals are handled from left to right. The two-slot spacing leaves any preceding service disjoint from the new preparation. Distinct groups have disjoint edges and distinct storage qubits even at a shared station. At most $`K`$ waiting packets and a constant number of ports for each neighboring group require $`O(n)`$ noisy qubits per station.

The service pairs $`(X_{ij},Y_{ij})`$ are independent with the law just analyzed. For this proof first reveal the schedule in all upstream groups. Given those arrival times, the next preparation time in the present group is determined by earlier jobs and lies strictly beyond the rows they used. The fresh data beginning with that preparation are independent. Their conditional service law is unaffected by starting time. Iterate within a group and then over groups. The argument makes no independence assumption on queueing delays.

Expanding the recurrence along paths from $`(1,1)`$ to $`(M,K)`$ with unit increments in either coordinate gives

```math
t_{M,K}\le DK+2K+\max_{\pi}\sum_{(i,j)\in\pi}X_{ij}.
```

Fix small $`\eta\gt0`$. For a fixed path and $`s\gt0`$ small, the log probability of exceeding $`M(\mathbb EX+\eta)`$ is bounded by

```math
-sM(\mathbb EX+\eta)+(M+K-1)\ln\mathbb E e^{sX}.
```

Choose $`s`$ first, using $`\ln\mathbb E e^{sX}=s\mathbb EX+O(s^2)`$, then take $`\alpha`$ small enough that this is at most $`-s\eta M/2`$. The path count is $`\binom{M+K-2}{K-1}`$. Its logarithm divided by $`M`$ tends to $`(1+\alpha)\ln(1+\alpha)-\alpha\ln\alpha`$, which tends to zero with $`\alpha`$. A union bound therefore controls the maximum. A second Chernoff bound and a union over $`K`$ packets give $`\sum_i Y_{ij}\le M(\mathbb EY+\eta)`$ for every packet with probability tending to one.

From generation through delivery, a packet has only one moving end that waits. Its elapsed time includes the supply phase, queueing and service waits. Add two units for each old segment used. Its exposure is at most

```math
t_{M,K}+2\sum_iY_{ij}.
```

Choose $`\eta`$ and then $`\alpha`$ sufficiently small to have

```math
\mathbb EX+2\mathbb EY+3\eta+(D+2)\alpha\lt Bc .
```

End the frame after $`\lceil DK+2K+M(\mathbb EX+\eta)\rceil`$ slots. Abort on a late finish or excess bridge count. The bounds give acceptance with probability tending to one. Every accepted packet has exposure per edge below $`c`$ by a fixed positive margin for large $`n`$. All zero-bridge fresh schedules here have nondecreasing birth times.

### From frames to distilled ebits

Every accepted visibility $`v=e^{-A/\tau_n}`$ is at least a common $`v_*\gt1/3`$ for large $`n`$. The decision and timing record fixes each visibility. The [conditional product invariant](adaptive_converse.md#conditional-product-invariant) allows the endpoints to store all deliveries without processing during the frame. One endpoint applies independent local depolarization with attenuation $`v_*/v`$ to each accepted pair. This produces identical independent copies of $`W(v_*)`$ even after forgetting the record.

Repeat independent fixed-length frames. At each fixed $`n`$ use a deterministic quota below the expected number of accepted frames, for example half that number rounded down. A shortage gives a fixed separable filler output. Its probability vanishes as the horizon grows. A [fixed positive recurrence and hashing yield](achievability.md#a-sufficient-linear-lifetime-coefficient-using-two-way-locc) then gives vanishing unconditional error on the requested registers. In the pipeline $`K`$ and frame duration are both proportional to $`M`$, with acceptance bounded away from zero. The rate is bounded below by a positive constant and above by $`p`$. The proof supplies no practical lower estimate for the constant as the inequality approaches equality.

## A stronger bound for every schedule

Use the [shell counts and entanglement weights](finite_bounds.md) $`g_{n-1}(m)`$ and $`e_\tau(m)`$. For any finite $`n,\tau`$,

```math
R_n(\tau,p)\le
\min\left\{p,\ p^n\sum_{m=0}^{a_\tau}
g_{n-1}(m)q^m e_\tau(m)\right\}.
```

Fix a first-edge slot in the finite horizon. Among successful potential profiles starting there, choose one minimizing total variation, breaking ties lexicographically by the sequence of absolute jumps and resolving any remaining ties arbitrarily. Charge zero if no such profile exists. This offline choice only bounds a possible extraction. A real extraction from that slot has at least the minimum variation in exposure, and its entanglement of formation decreases with exposure.

On each new edge, all slots from the preceding chosen time toward the current one, excluding the chosen time itself, must be failures. Replacing the current time by any such success would shorten the incoming jump, increasing the outgoing jump by at most the amount saved. The variation would decrease or the lexicographic list would improve. For a fixed candidate of variation $`m`$, the forced events are $`n`$ successes and $`m`$ failures in distinct edge-slot cells. Its probability of being chosen is thus at most $`p^n q^m`$. Summing over candidates and initial slots and using the [endpoint budget](adaptive_converse.md#endpoint-entanglement-budget) proves the bound. The forced failures apply to this minimizing representative only.

Discarding the entanglement weights gives, for $`0\lt z\lt1`$,

```math
R_n\le p^n z^{-a_\tau}
\left(\frac{1+qz}{1-qz}\right)^{n-1}.
```

For $`0\lt c\lt 2q/(1-q^2)`$, take $`z=c/[q(1+\sqrt{1+c^2})]`$. The log rate per edge has limit superior bounded by

```math
\ln p+\mathrm{arsinh}(c)+c\,\mathrm{arsinh}(1/c)+c\ln q.
```

Its derivative is $`-\ln z\gt0`$. It rises from $`\ln p`$ to $`\ln(1+q)`$, giving a unique zero in that interval. At $`p=1/2`$ the zero divided by $`\ln3`$ is approximately $`0.295886757`$. The [finite checks](../verification/README.md) also illustrate why counting the forced absences twice fails.

[Scientific reading map](README.md) · [Related work](../references/RELATED_WORK.md#sequential-service-and-time-multiplexing)
