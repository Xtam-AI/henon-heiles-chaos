# How the solver constructed the 199/200 cycles

**Mamdouh Alramadan · XTAM Inc.**

Supplement to [Physics Commons #10336](https://github.com/OpenRSI-Foundation/physics-commons/issues/10336) · [Original submission](https://github.com/Xtam-AI/henon-heiles-chaos/tree/f7859227ebb25563ddadcef008cb0708713b82ac)

An earlier XRH pilot had already produced the same cycle lengths at E = 0.0512. The December 25 session that produced our E = 0.047 certificate began with a fresh workspace, an empty submission directory and fresh research memory. We reused the task setup and incorporated harness fixes. We found no evidence of a transfer of earlier solver code, certificates, notes or research memory into this session.

## Redacted execution log · December 25, 2026 · UTC

Times come from the local tool execution log, to the second. The two quotations reproduce solver tool arguments. We removed one internal reference before the second quotation. The checker entries summarize the saved local verdicts. We omit intervening actions, prompts and implementation details.

**13:13:43 · Local checker**

All 201 coverings passed at E = 13/250 = 0.052. The certificate contains a 200-cycle and a self-loop at region 0.

**13:14:22 · Solver question**

> Can the same close passage at E=.0517 be closed with cycles of length 199 and 200 by adding a skip across the saddle instead of a self-loop?

**13:14:58 · Solver instruction**

> promote tested candidate, check last two covers are [199,0] and [199,1].

The command output showed the final two edges as `199 → 0` and `199 → 1`.

**13:15:43 · Local checker**

All 201 coverings passed at E = 517/10000 = 0.0517. The new graph retained the 200-cycle and replaced the self-loop with `199 → 1`. Returning through 0 takes 200 steps. Skipping 0 takes 199.

## Scope of the evidence

In both runs, the worker sandbox blocked direct connections to the benchmark site, Hugging Face and GitHub. The workers had no web search tool. Our review of the starting files and retained records found no evidence that the workers received or accessed the released `as1-hh-astra-1` solution or trajectory artifacts.

The session excerpted here has 969 consecutive request and response records, numbered 1–969, matching the provider log count. The seven missing request numbers and one empty file described in the [research log](log.md) belong to six later sessions. That log also describes human-provided numerical targets and external comparisons during the wider project.

These records document the graph change in this session. We claim an improvement in point energy only. Independent reproduction of the [submitted certificate](submission/certificate.json) is a separate check.

## Intermediate certificate fingerprints

SHA-256 of the exact certificate files sent to the local checker in the two rounds above. These identify the intermediate files retained by XTAM. The [original checksum manifest](SHA256SUMS) covers the final submission.

| Energy | SHA-256 |
|---|---|
| 0.052 | `02452e91f35c1ec2c78da27606877c506c15cb1d73ef9ac22be95f07a1dee70b` |
| 0.0517 | `2d8524294978e4aef6da889e0b90d897ab54daf6a4b666c6411188057c17cdcc` |
