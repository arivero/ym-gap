# What to budget for the Yang–Mills search

## Current allocation · 14 December 2026

Start with written estimates. No new ensemble, GPU time or measured pressure is needed for the [two-cube comparison](notes/cube-pressure.md). Its [optional check](controls/cube_pressure.py) uses only rational arithmetic and lattice indices.

1. Bound the [remaining log integrals](notes/cube-pressure.md#2-isolate-the-interacting-remainder) jointly. Keep a record of what cancels, what depends on the period, and how the unpaired terms scale. Use the [decay criterion](notes/cube-pressure.md#3-a-target-without-a-fitted-scale) where constants are unavailable.
2. If the cubical upper bound loses too much, isolate the [rectangular exchange cost](notes/box-purity.md). If both estimates stall on the neutral sector, try the [planar inequality](NEXT_STEPS.md#independent-planar-test). Review the passage to the selected phases independently.
3. Reuse existing scalar data. Before proposing any further simulation, specify which analytic choice depends on the result. For a single [odd trial](notes/planar-trials.md#1-three-correlations), three correlations on the same ensemble suffice to test sensitivity. A fit at finite delay cannot supply the uniform bound.

## A decision after each stage

**Historical planning scenario · 12 December 2026.** The figures below illustrate costs at the original assumptions. The current priorities above replace the earlier allocation to link dynamics. The evidence gives no reliable time, dollar total or probability for proving a four-dimensional mass gap.

These totals are **cumulative**. One block is six hours of one agent, including its tool waits. The schedule assumes two workers each completing one block per weekday, with expert review in parallel. Six-hour blocks are a planning unit. Some arguments need several consecutive blocks of attention. A single worker roughly doubles the scheduled days. Quotas, queueing and reviewer availability can extend elapsed time.

| Decision point | Blocks | Agent-hours | Weekdays | Output tokens | API scenarios, USD | Expert hours |
|---|---:|---:|---:|---:|---:|---:|
| Check the reductions | 8 | 48 | 4 | 4.8 M | 640–2,720 | 12–20 |
| Decide whether to pursue the Wilson estimate | 24 | 144 | 12 | 14.4 M | 1,920–8,160 | 30–50 |
| Conditional research extension | 120 | 720 | 60 | 72 M | 9,600–40,800 | 120–200 |

**Decision rule.** Extend a line of work when a reviewed estimate improves control as the cutoff is refined or the volume grows, or when a concrete obstruction has been overcome. If the result is another equivalent formulation or only finite-volume evidence, identify the missing estimate and change mechanism. A proof for one $SU(3)$ history would still require independent mathematical scrutiny and a separate assessment of other groups and the [Clay requirements](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

## Why these orders of magnitude?

* In the two PionGap work periods on 12 December, one main research thread used about **6.27 hours and 0.68 million output tokens**, including reasoning. Repeated context accounted for roughly 325 million cached input tokens and 2 million fresh input tokens. Repricing each request class separately at the Standard rates below gives **about USD 313**. This is a workload comparison. It excludes delegated runs and tool fees and says nothing about the actual bill. That session produced drafts and finite checks. It did not resolve the uniform estimate.
* [OpenAI’s account of the Yang–Mills existence project](https://openai.com/index/building-scientific-understanding-with-academic-communities/) dates the natural-language proof to 9 September and completion of its formalization to 16 October 2026. That interval illustrates the work after discovery. The [released scope](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/README.md) leaves the gap question separate.
* The [12 December snapshot of OpenAI math](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/README.md#how-the-results-were-produced) describes about 4,000 posed problems and selected results averaging roughly three hours of ChatGPT Pro equivalent compute with an internal model. Selected successes supply no waiting-time distribution for this problem. The [new arithmetic manuscripts](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026) give no Wilson spectral estimate.
* With up to 24 hours per problem, [OpenAI reports](https://openai.com/index/introducing-gpt-6-3-astra/) 78.5% for GPT‑6.3 Astra in persistent mode versus 67.3% at max effort on an internal research-math set. This motivates longer attempts with independent checks. Neither percentage estimates the chance of success here.
* At a very different scale, the [OpenAI Navier–Stokes report](https://openai.com/index/navier-stokes-solution/) describes about 130 billion output tokens on that problem, 88 hours to the reported result and another 17 for formalization and verification. That was a large parallel effort using internal models. The pilot here has about one nine-thousandth of that output budget. A comparison of wall times alone would be misleading.

## Reprice the plan

The [Standard GPT‑6.3 Astra pricing](https://developers.openai.com/api/docs/models/gpt-6.3-astra) used below applies long-context rates to the **whole request** above 272,000 input tokens. Token quantities in the table are millions **summed across requests** in one block. The two profiles explore different context-management strategies. They are illustrative scenarios, with no guaranteed upper bound on expenditure.

| Scenario | Fresh / cached / output per block | USD per million in the same order | USD per block |
|---|---:|---:|---:|
| Short requests with compact handoffs | 2 / 100 / 0.60 | 8 / 0.40 / 40 | 80 |
| Long requests carrying extensive source context | 2 / 340 / 0.60 | 16 / 0.80 / 60 | 340 |

For a mixed run, add the two classes separately. At the observed PionGap workload the pilot would be closer to the long-context end. Ten million extra cache misses per block, replacing ten million hits, add USD 76 or 152 respectively. Under that change the pilot becomes USD 3,744 or 11,808. Reprice after the first two blocks using actual usage. Set a spend limit independently of the block count. Explicit cache writes, tools, hosted infrastructure, taxes and expert compensation are excluded. Add review hours times the locally applicable hourly rate. Subscription access and API usage have different limits and billing.

```sh
python3 budget.py
python3 budget.py --workers 1 --blocks 8 24
python3 budget.py --blocks 24 --miss 10
python3 budget.py --blocks 24 --short 2 80 0.6 --long 2 300 0.6
```

## Local computing

A workstation with 8–16 CPU threads, about 32 GiB of RAM and 10–20 GiB of working space is a reasonable starting allocation for source reading, small algebra checks and the optional GPU environment. The default controls use the Python standard library. The hosted language model compute is separate. A local **RTX 3060 with 12 GiB** already ran the [Wilson checks](controls/README.md#local-wilson-calculation) at $4^4$ and $8^4$. No additional GPU purchase is justified for this pilot.

For fundamental $SU(3)$, an uncompressed link array in double precision takes $4\times 3^2\times 2\times 8 L^4$ bytes. At $32^4$ that is 576 MiB and at $48^4$ it is 2,916 MiB. Three copies at $48^4$ occupy 8,748 MiB before workspaces, random numbers or measurements. The earlier $48^4$ pion experiment used four real spin components per site and a CPU cluster algorithm. That runtime cannot price a Wilson study. The small Hessian check materializes many derivative blocks and deliberately limits the size.

Before budgeting a production ensemble, specify a matched observable that can distinguish the competing estimates. Measure peak memory and time per sweep at two sizes, then estimate cost per independent reading from integrated autocorrelation time in the actual algorithm. Include thermalization, independent starts, volume changes and a CPU comparison. A sampling algorithm’s speed has no direct implication for the spectrum of the operator $A$ in (W).
