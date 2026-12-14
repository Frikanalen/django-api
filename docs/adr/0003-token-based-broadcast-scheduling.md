# ADR 0003: Token-based broadcast scheduling

- Date: 2026-12-14

## Status

Proposed. Extends [ADR 0001](0001-airtime-grants.md) and proposes replacing the jukebox selection policy referenced as ADR 0002. No production changes are implied by this proposal.

## Configuration

| Parameter | Proposed value |
| --- | --- |
| Initial sender balances, $T_0$ | 0 |
| Synthetic initial consumption, $C_0$ | 30,240 tokens |
| Base cost | 1 token per allocated minute |
| Quality multiplier, $f$ | 0.8 |
| Negative quality multiplier | 1/f = 1.25 |
| Redistribution interval | Weekly |
| Target circulation ratio, $k$ | 3 |
| Weekly adjustment rate, $\alpha$ | 0.10 (provisional) |
| Consumption averaging period | TBD |
| Initial reserve | 0 |
| Overdraft authorization | 100% of one maximum weekly replenishment |
| Default administrative action | Extend overdraft |
| Lottery | Uniform among eligible programmes |

## Context

Airtime is scarce. Organizations contribute different numbers of programmes of varying quality. Equal airtime quotas do not reward contribution or quality, while an unrestricted programme lottery favours large libraries.

## Decision

Use a token economy with equal weekly redistribution, programme-level lottery selection, independent rotations, multiplicative quality adjustments and an adaptive reserve. Equal token allocation, not equal airtime, is the fairness principle.

### Relationship to airtime grants

Retain the non-overlapping `AirtimeGrant` model, recurring slots, staff approval and compiler of ADR 0001. The proposed scheduler determines allocations and carousel selections; it must not become an independent writer of `Scheduleitem`. Fixed grants take priority, and carousel programming uses remaining designated scheduling opportunities. Whether all otherwise free airtime is designated for carousel use is a policy decision: ADR 0001 currently leaves undesignated gaps to graphics. Live preemption requires transactional changes to affected grants and recompilation through the scheduling service, not overlapping grants. Existing eligibility, editorial responsibility, broadcast-time and on-air constraints remain applicable unless explicitly revised.

### Slots and costs

Scheduling slots have predefined, potentially different durations, not necessarily multiples of a common size. Charge allocated minutes rather than exact programme running time. An ordinary 20-minute allocation costs 20 tokens and a 60-minute allocation costs 60.

Each programme is assessed along separately maintained quality dimensions, each scored +1, 0 or -1. Positive assessments multiply the cost by 0.8, negative assessments divide it by 0.8, and neutral assessments have no effect.

$$
q(p)=f^{Q^+(p)-Q^-(p)},\qquad C(p)=D(p)q(p)
$$

Here $D$ is allocated airtime in minutes. HQ is one quality dimension, not a separate multiplier. Six net positive scores yield a cost factor of approximately 0.262. Quality changes affordability, not the uniform probability of a particular eligible programme winning a draw.

### Initialization and redistribution

Initialize sender balances at zero and seed the redistribution pool with synthetic consumption $C_0 = 3 \times 7 \times 24 \times 60 = 30240$. The first ordinary redistribution handles this seed; reserve adjustment starts after initialization.

At each weekly boundary, redistribute the previous week's net consumption plus returned inactive balances and the signed reserve transfer equally among eligible organizations.

$$
A_n=\frac{C_{n-1}+U_n+X_n}{N_n}
$$

$U$ is returned balances, $X$ is the net transfer from reserve, and $N$ is the eligible organization count. Positive and negative sender balances carry forward. Where accounting precision leaves indivisible remainder units, allocate them first to organizations with the lowest balances. Keep undistributed amounts in the pool if no organizations qualify.

New organizations enter with zero tokens and no special grant. Organizations with programmes participate in redistribution. An organization with no programmes returns any positive balance to the next redistribution pool and ceases participation. An inactive organization with negative balance continues receiving its ordinary share but cannot consume tokens; once nonnegative, return any excess to the next pool and exclude it. Reactivation restores ordinary eligibility.

### Fixed programming

Place fixed allocations first and charge their quality-adjusted slot costs. Honour them even if the balance becomes negative; warn on overdraft. Debt carries forward. Fixed allocations should normally be substantially smaller than available budgets.

### Carousel

For each remaining scheduling opportunity, include every carousel-enabled, otherwise eligible programme that fits and whose organization can afford the allocated slots. Select uniformly among programmes, charge its organization and remove the selected programme from that organization's current weekly rotation.

When all currently affordable, unplayed programmes of an organization have been selected, reset its rotation independently. Repeated broadcasts are then possible. Do not reset endlessly if nothing is affordable or fits. Continue until the schedule is filled or no eligible placement remains. Carousel selection cannot overdraw a sender.

Large libraries have more lottery entries and are expected to exhaust budgets more often. Small contributors may accumulate reserves. A uniform lottery among organizations is an alternative, but would weaken the incentive to contribute more programmes.

### Live programming

Staff-approved ad hoc live broadcasts take precedence over previously allocated slots. Refund each displaced organization the original token charge for the slots replaced, including the original quality factor. Charge the live organization for those same slots using its own quality factor. Live overdrafts are allowed with warnings. Account for net consumption after refunds. Preserve the existing compiler and constraints, and do not retroactively refund airtime already broadcast.

## Adaptive reserve

As average quality improves, token costs fall and a fixed circulating supply becomes less restrictive. Withdraw excess circulation into a reserve rather than destroying tokens; release reserve tokens when demand rises.

Let $T$ be circulating supply (signed sender balances plus pending redistribution), $R$ the signed reserve and $S$ nominal total supply.

$$
S=T+R
$$

After initialization $S$ is 30,240, and remains constant except for explicit administrative token creation.

The target circulation and desired weekly adjustment are:

$$
T^*=k\overline C,\qquad \Delta=\alpha(T^*-T)
$$

The consumption estimate should distinguish quality improvements from unfilled airtime to avoid a contraction feedback loop. A negative adjustment transfers tokens from the redistribution pool to reserve, capped by available pool funds; existing sender balances are not directly confiscated. A positive adjustment releases reserve tokens into the redistribution pool, subject to borrowing authorization.

### Overdraft and alerts

Permit a cumulative reserve overdraft sufficient to cover 100% of one maximum weekly replenishment. This is not a new borrowing allowance each week. Warn whenever a requested release exceeds the available positive reserve; report the reserve, circulating and target supplies, requested release, authorized ceiling and remaining borrowing capacity. Releases must not exceed the authorized ceiling without administrative approval. Future retirement repays reserve debt.

Administrators may:

- **Extend overdraft (default):** authorize enough additional borrowing to cover 100% of one maximum weekly replenishment again. With outstanding debt $D$ and maximum weekly replenishment $M$, the proposed ceiling is $D + M$ (without reducing an existing authorization). Authorization itself does not introduce tokens.
- **Accept new tokens:** permanently increase nominal supply by the outstanding debt, resetting reserve to zero without changing circulating supply or sender balances, and restore the ordinary overdraft facility.
- **Take no action:** retain the current borrowing constraint.

Record administrative changes as accounting transactions. Extensions require approval and are not automatically renewed.

## Weekly procedure

1. Reconcile preceding consumption and refunds.
2. Determine participation and collect inactive balances.
3. Calculate and apply the permitted reserve adjustment.
4. Redistribute the available pool.
5. Allocate and charge fixed programming.
6. Initialize weekly carousel rotations and run the lottery.
7. Process live overrides as required.
8. Carry balances forward.

Accounting and grant changes should be transactional and safe to retry without duplicate charges or allocations.

## Consequences

**Better:** equal baseline allocations, incentives for quantity and quality, controlled repetition, flexible live programming, adaptive scarcity and administrative control over permanent token expansion.

**Costs:** equal airtime, complete utilization and convergence of individual balances are not guaranteed. Small libraries may accumulate tokens; fixed and live allocations may create persistent debt. Quality factors can become extreme, and reserve regulation depends on a suitable consumption estimate.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Uniform lottery among organizations | Removes the direct incentive to contribute more programmes. |
| Fixed airtime quotas | Do not adequately reward contribution or quality. |
| Fixed circulating supply | Does not adapt to quality-adjusted costs. |
| Binary HQ discount | Does not capture multiple quality dimensions. |

## Open questions

- Consumption averaging period and treatment of unfilled airtime.
- Exact finite maximum weekly replenishment for overdraft authorization, including any necessary quality-factor bounds.
- Partial releases when authorized borrowing is insufficient.
- Accounting precision and remainder tie-breaking.
- Slot sizes, placement order and unfillable opportunities.
- Whether carousel fills all free airtime or only designated windows, and how lottery allocations map to grants.
- Treatment of existing jukebox weighting, new-upload quotas and recipe refreshes.
- Treatment of interrupted programmes and their rotation status.
- Quality criteria and governance.
- Conflicting fixed allocations, and the relationship between inactivity and existing fixed/live commitments.
- Attribution of charges when a grant lists another organization's video.
- Week boundaries, DST and scheduling lead time relative to weekly accounting.
