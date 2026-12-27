# Research log · Problem 30

**Mamdouh Alramadan · XTAM Inc.**  
Retrospective account assembled from time-stamped research notes, saved workspaces, per-attempt certificates and judge records. Times below use UTC. This is a written work log. The raw agent trajectory is held privately.

## Starting point and search

The final certificate came from a sequence of local XRH experiments. We kept solver code, numerical controls, failed attempts, progress notes and earlier certificates between sessions. Several sessions were stopped for corrections to the research software. The final continuation ran four roles with two grading slots, each accepting one candidate at a time. A human set goals, requested restarts and intervened in search priorities. GPT-6.3 Astra ran at high reasoning effort. Development tools included Python, NumPy, SciPy/HiGHS and C++ numerical kernels. The supporting coding assistant helped operate and debug the harness and later checked the mathematics and assembled these materials.

- **25 December 2026.** The earliest session in the retained continuation chain reached 0.047. Further searches and a dedicated conversion effort lowered this to 0.046092. Earlier exploratory pilots also ran.
- **26 December.** Subsequent refinements reached 0.046062 and then 0.046055. A certificate at 0.0460545 provided a starting point for further refinements. A second accepted geometry at 0.04605349 was carried across several interrupted sessions. Work on shape adjustment, competing routes and recovery from unsuccessful coverings continued. An exploratory search near 0.039999 yielded no fully verified certificate.
- **27 December UTC.** The session before the final continuation verified 0.04605035. The team reused this exact local certificate as the baseline and continued optimizing. The last two development submissions were graded concurrently. Selection used the lowest accepted rational energy among tied scores, followed by a final replay of the selected bytes.

## How the selected construction was found

The solver fitted two connected orbit segments with a coupled shooting calculation. It propagated local directions through a numerical approximation of the section map, varied tangential matching parameters and used linear programs to distribute clearance across each group of frames. Near limiting corners it estimated the displacement relative to the width of the smallest checker subdivisions. It chose initial segment counts from those estimates, then recomputed local shear directions with a second-difference correction for curvature. The accepted file uses 23,303 as the sum of the 200 per-region segment counts, 88-bit arithmetic, order 24, Taylor-model degree 2 and step 1237/5000.

Small changes in signed numerical margins proved unreliable. In round 6 the checker could not resolve two coverings at maximum subdivision depth, from 49 to 50 and 50 to 51. A different file at exactly the same energy passed in round 7. The final refinement gave extra weight to the bottom edges of 49, 50 and 51 and the exit edge of 153. A local screen with 113 subdivisions informed selection. Those screens and margin estimates have no role in the mathematical proof. The submitted rational data and the independent interval calculation determine validity.

## Source timing and limitations

We submit this as a **post-benchmark Physics Commons follow-up**. We do not claim a source-isolated attempt under the original 3 November 2026 cutoff. The human and supporting assistant consulted public results during the wider project. The human-directed numerical targets included 0.04605 and 0.0460526. The latter replaced an earlier intermediate goal. These targets entered worker instructions. A supporting assistant downloaded the public #243 certificate for comparison outside the solver workspace at 04:41 UTC on 27 December, after the 0.04605035 final check and during the final continuation. We used it in the comparative analysis. The starting certificate in the final search was our own preceding result.

A targeted review of saved worker messages found the numerical goals and no evidence that the public #243 certificate or its solver code was passed to the research workers. This is a limited audit. Seven request numbers were absent across six stopped sessions in the continuation chain, and one recorded call file was empty. Some calls may have been interrupted before recording completed. Full capture cannot be established. The log distinguishes between the research team, the human operator and supporting comparison work.

## Sources consulted

- [Problem 30 and expert reviews](https://openrsi.foundation/openrsi-physics/tasks/henon-heiles-chaos/) and the [gated OpenPhysics task](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) for the scientific question, checker, rules and scoring.
- [OpenPhysics run table](https://openrsi.foundation/openrsi-physics/data/runs.json) for comparison of published scores. Rounded scores cannot identify precise certificate energies.
- [Bojan Tunguz, #243](https://github.com/OpenRSI-Foundation/physics-commons/issues/243), [pinned certificate](https://github.com/tunguz/research/blob/ee2eed61d488d8057a7faebc88c750bb0093be62/physics/openrsi-physics/PC-30/submission/certificate.json) and [author's receipt](https://github.com/tunguz/research/blob/e8e696ad48e7b643c230fc004e2ce36032d69527/physics/openrsi-physics/PC-30/results/commons-revision-replay/receipt.json) for the exact comparison. The prior checker run is cited from the author's records. We compared the file and digest, graph and coordinates. We did not independently replay its dynamics.
- [Ryan Mirjalili, #176](https://github.com/OpenRSI-Foundation/physics-commons/issues/176), [Denis Titov, #4016](https://github.com/OpenRSI-Foundation/physics-commons/issues/4016) and [withdrawn submission #873](https://github.com/OpenRSI-Foundation/physics-commons/issues/873) for scientific context and submission history.
- [Zgliczyński and Gidea, Covering relations for multidimensional dynamical systems](https://ww2.ii.uj.edu.pl/~zgliczyn/papers/wts/cov.pdf), Theorems 9 and 16, for the covering argument.

## Last continuation

The table gives request times from the round identifiers. The labels identify the submitting role. Elapsed checker time is machine-dependent. Only the accepted results below have certified energies.

| Round | Requested (UTC) | Role | Submitted E | Outcome | Checker seconds |
|---:|---|---|---:|---|---:|
| 1 | 2026-12-27 04:39:14 | Conversion | 0.046050333 | Accepted | 474.5 |
| 2 | 2026-12-27 04:45:21 | Refinement | 0.0460503 | Accepted | 487.9 |
| 3 | 2026-12-27 05:03:36 | Conversion | 0.046050297 | Accepted | 498.5 |
| 4 | 2026-12-27 05:03:41 | Refinement | 0.04605029 | Accepted | 482.1 |
| 5 | 2026-12-27 05:20:04 | Refinement | 0.04605027 | Accepted | 463.9 |
| 6 | 2026-12-27 05:33:11 | Conversion | 0.046050268 | Rejected | 440.5 |
| 7 | 2026-12-27 05:43:08 | Conversion | 0.046050268 | Accepted | 443.2 |
| 8 | 2026-12-27 05:48:43 | Refinement | 0.04605026 | Accepted | 468.8 |
| 9 | 2026-12-27 05:57:51 | Conversion | 0.046050259 | Accepted | 453.3 |
| 10 | 2026-12-27 05:59:29 | Refinement | 0.046050255 | Accepted | 477.4 |
| 11 | 2026-12-27 06:10:07 | Conversion | 0.046050254 | Accepted | 455.6 |
| 12 | 2026-12-27 06:10:12 | Refinement | 0.046050252 | Accepted | 478.1 |
| 13 | 2026-12-27 06:23:42 | Final replay | 0.046050252 | Accepted | 458.4 |

Approximately 34.1 summed session-hours over 19 linked sessions, including grading and some overlap. This excludes separate exploratory pilots, supporting assistant work and pauses between sessions. Worker counts are not multipliers.

The final replay used exactly the same certificate bytes as round 12. The output files are verbatim from the final official task judge run on our own hardware. They do not imply review by the organizers.
