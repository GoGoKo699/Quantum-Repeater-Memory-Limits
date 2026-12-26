# Refreshing unswapped links at linear memory lifetime

An early elementary pair can be refreshed before either of its qubits enters a longer link. A failed refresh leaves the current pair available. A successful refresh reduces the storage time of the pair that eventually enters the chain. Both choices preserve every Bell-swap time of the original first-success schedule.

Fix the [Bell-link model](model.md) and $`p\in(0,1)`$. Write $`q=1-p`$. The mean interior exposure per edge for first-success ASAP is $`\mu_p=2q/(1-q^2)`$. The refresh policy below has the same delivery time on every coupled source history and asymptotic mean exposure per edge

```math
\mu_{\mathrm{refresh}}(p)=
\mu_p\left(1-\frac{q}{(1+q+q^2)^2}\right).
```

For memory lifetime $`\tau_n/n\to\kappa`$, consider the open interval

```math
\frac{\mu_{\mathrm{refresh}}(p)}{\ln 3}\lt\kappa\lt\frac{\mu_p}{\ln 3}.
```

In this interval the refresh policy attains $`\Omega(1/\ln n)`$ distilled ebits per slot. Every policy in the [first-success full-reset class](scheduling.md#first-success-acquisition-has-half-the-correction) has rate $`O(e^{-cn})`$ for some $`c\gt0`$. At $`p=1/2`$, the respective exposure densities are $`164/147`$ and $`4/3`$. The interval for $`\kappa`$ is approximately $`(1.015505,1.213652)`$. The rate comparison is between these acquisition policies in the same Bell-link model. The [all-policy counting bound](finite_bounds.md#5-exponential-suppression-for-small-linear-coefficients) gives a separate exponential region.

## A local slot-by-slot protocol

Use two generation ports at each end of an elementary edge. Start with no links. In each slot, decide the attempts from the earlier record.

1. Attempt once on every edge that has yet to succeed. On an edge with an intact elementary pair, also attempt once in its empty port if neither endpoint of the pair has been Bell-measured. Every other edge remains idle.
2. Read the success flags. On a successful refresh, discard the previous pair and keep the new one. On a failed refresh, keep the previous pair. Handle all flags and replacements before Bell measurements in that slot.
3. At every interior station with a surviving link to each side, Bell-measure its two incident qubits. Track the usual Pauli frame. Extract the complete end-to-end pair and reset the chain.

The refresh attempts stop on an edge at its first adjacent swap. The protocol needs one source attempt per edge per slot and at most four allocated qubit ports at an intermediate station. Swaps at a given slot act on distinct station qubits. If consecutive stations swap in the same slot, their operations can be ordered arbitrarily. The model gives same-slot heralds, zero-duration deterministic swaps and free classical signaling. These assumptions permit the replacements and swaps in steps 2 and 3 to occur at the same source time.

## Coupling and exact exposure

Presample the independent trial field and let $`G_i`$ be the first successful slot on edge $`i`$. These times are independent and geometric on $`\{1,2,\ldots\}`$ with parameter $`p`$. Refresh replaces only pairs that have never participated in a swap and preserves availability of every elementary pair before its first swap. After the slot's flags and replacements, each connected run of edges that has succeeded is partitioned into joined segments with their exterior qubits intact. By induction over slots, each unswapped interior station with a successful incident edge on each side can swap. Thus the station between edges $`i`$ and $`i+1`$ swaps in slot $`S_i=\max(G_i,G_{i+1})`$ under both policies. In particular they deliver in the same slot $`T=\max_i G_i`$.

Write $`B_i`$ for the birth time of the final pair kept on edge $`i`$. After its first swap, the source lineage on that edge is fixed. At each station the two consumed qubits have ages $`S_i-B_i`$ and $`S_i-B_{i+1}`$. Hence the total interior exposure is

```math
A_{\mathrm{refresh}}
=\sum_{i=1}^{n-1}\lvert G_i-G_{i+1}\rvert
-\sum_{i=1}^n d_i(B_i-G_i),
```

where $`d_i`$ is the number of interior endpoints of edge $`i`$. This gives a pathwise exposure comparison while holding the earliest-delivery time fixed. By the [genealogy identity](adaptive_converse.md#source-genealogies-and-storage-exposure), the corrected pair conditioned on the history has Werner visibility $`e^{-A_{\mathrm{refresh}}/\tau_n}`$.

For an interior edge, let $`H_i=\min(G_{i-1},G_{i+1})`$. Its first adjacent swap occurs at $`\max(G_i,H_i)`$. The edge can refresh only when $`H_i\gt G_i`$, an event of probability $`\sum_{g\ge1}p q^{g-1}q^{2g}=q^2/(1+q+q^2)`$. Conditional on that event, the number of refresh slots $`D=H_i-G_i`$ is geometric with parameter $`1-q^2`$. All potential refresh trials on that edge are independent of $`D`$, by independence across edges and independence of the future after the first success.

Given $`D=d`$, the expected time gained by keeping the latest of those successes, counting zero when all refreshes fail, is

```math
\mathbb E[B_i-G_i\mid D=d]
=\sum_{j=1}^d (1-q^j)
=d-\frac{q(1-q^d)}{1-q}.
```

Averaging over $`D`$ and including the probability of a refresh window gives

```math
b_{\mathrm{int}}=\mathbb E[B_i-G_i]
=\frac{q^2}{(1-q^2)(1+q+q^2)^2}.
```

For an end edge with one adjacent station, use the sole neighboring first-success time in place of $`H_i`$. The window occurs with probability $`q/(1+q)`$ and then $`D`$ is geometric with parameter $`1-q`$. This gives $`b_{\mathrm{end}}=q/[(1-q^2)(1+q)]`$. Thus, for $`n\ge2`$,

```math
\mathbb E A_{\mathrm{refresh}}
=(n-1)\mu_p-2(n-2)b_{\mathrm{int}}-2b_{\mathrm{end}}.
```

Dividing by $`n`$ and taking the limit gives $`\mu_p-2b_{\mathrm{int}}=\mu_{\mathrm{refresh}}(p)`$. With a single edge there is no interior exposure and no refresh.

The expected number of initial trials per cycle is $`n/p`$. For $`n\ge2`$, the expected number of additional trials is $`(n-2)a_{\mathrm{int}}+2a_{\mathrm{end}}`$, with

```math
a_{\mathrm{int}}=\frac{q^2}{(1-q^2)(1+q+q^2)},
\qquad
a_{\mathrm{end}}=\frac{q}{1-q^2}.
```

These are the probabilities of a refresh window multiplied by their respective conditional mean lengths. The trials use spare ports on edges that would be idle under first-success acquisition. The slot bandwidth and the raw-pair cycle time are unchanged.

## Converting the raw pairs to an operational rate

At each fixed chain length the reset cycles are iid, including the joint distribution of their durations and states. Their mean duration is the [first-success ASAP mean](achievability.md#the-asapreset-protocol), which is $`\Theta(\ln n)`$ as the chain grows. Discarding the timing record produces a Werner pair with mean visibility at least $`\exp(-\mathbb E A_{\mathrm{refresh}}/\tau_n)`$ by Jensen's inequality. If $`\kappa\gt\mu_{\mathrm{refresh}}(p)/\ln3`$, this lower bound eventually exceeds a fixed number strictly above $`1/3`$.

The endpoints can degrade these average pairs to that fixed visibility and apply the [recurrence and hashing protocol](achievability.md#a-sufficient-linear-lifetime-coefficient-using-two-way-locc). It achieves a yield bounded below by a positive constant per raw pair, including recurrence failures. The [deterministic-horizon timing lemma](achievability.md#from-reset-cycles-to-deterministic-horizon-rates) divides this yield by the mean cycle time. It also accounts for any missed deadline and avoids conditioning the iid state claim on completed cycles. This proves the stated inverse-logarithmic rate.

## Exponential bound for first-success full resets

Use the [same restricted class as in the sublinear comparison](scheduling.md#first-success-acquisition-has-half-the-correction). A cycle begins empty, attempts every unresolved edge in each occupied generation slot, retains its first successful pair, and either delivers one complete link or aborts and resets. It may adapt swapping and the reset decision to all available classical information. Endpoint distillation remains unrestricted within the model.

Condition on the observed history at the start of an attempt and presample its future trials. The first-success times $`G_i`$ remain iid even for an attempt that subsequently aborts. Any entangled delivery in that attempt implies

```math
\sum_{i=1}^{n-1}X_i\lt\tau_n\ln3,
\qquad
X_i=\lvert G_i-G_{i+1}\rvert.
```

This necessary condition follows from the genealogy exposure bound and the raw Werner separability cutoff. Each parity class of the $`X_i`$ is internally independent. Cauchy–Schwarz between the two classes therefore gives, for $`t\gt0`$,

```math
\Pr\left(\sum_{i=1}^{n-1}X_i\lt\tau_n\ln3\right)
\le e^{t\tau_n\ln3}\left(\mathbb E e^{-2tX_1}\right)^{(n-1)/2}.
```

The derivative of $`\log\mathbb E e^{-2tX_1}`$ at $`t=0`$ is $`-2\mu_p`$. If $`\kappa\ln3\lt\mu_p`$, a fixed sufficiently small $`t`$ yields an exponentially small bound $`e^{-cn}`$ for large $`n`$. The bound is uniform over the history at an attempt start. Summing over at most one start per slot through a horizon $`H`$ gives an expected number of entangled arrivals of at most $`H e^{-cn}`$. The [endpoint entanglement budget](adaptive_converse.md#endpoint-entanglement-budget) then bounds the fixed-output, vanishing-error rate by $`e^{-cn}`$. This conclusion permits state-informed global cutoff and abort rules. The refresh comparison alone makes no claim at either endpoint. The [overlapping schedule](turns.md) gives a separate sufficient condition for constant throughput. At $`p=1/2`$ it covers both endpoints of this refresh interval.

The [finite verifier](../verification/check_linear_refresh.py) enumerates legal histories with explicit link joins and checks the exposure coefficients by exact rational calculation. [Related work](../references/RELATED_WORK.md) credits the first-success timing model, adaptive scheduling antecedents and endpoint distillation.
