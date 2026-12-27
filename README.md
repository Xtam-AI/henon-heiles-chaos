# Positive entropy at E = 0.046050252 in the Hénon–Heiles system

**Mamdouh Alramadan** · Managing General Partner, XTAM Inc.  
[Physics Commons · OpenPhysics Problem 30](https://openrsi.foundation/openrsi-physics/tasks/henon-heiles-chaos/) · Post-benchmark contribution  
Research software · XTAM Research Harness (XRH) with GPT-6.3 Astra, high reasoning effort

## Result

The attached certificate is for the exact energy **11512563/250000000**. The Problem 30 judge verified all **201 one-return coverings** between 200 disjoint regions. The associated graph gives a lower bound of **0.003474429521387210** on topological entropy per section return. The bound follows from the verified edges independently of the checker's more conservative numeric printout.

This lowers the energy of [Bojan Tunguz's Commons #243](https://github.com/OpenRSI-Foundation/physics-commons/issues/243) by exactly **4991/2000000000**, or 0.0000024955. The first-return graph has the same loop lengths, so the energy is the improvement. The [mathematical note](proof.md) also gives two disjoint families of periodic orbits and specifies their guaranteed least periods. These are consequences at this energy. We make no claim about an interval, the onset of chaos, a new physical mechanism, or superiority in a controlled benchmark.

## Reproduce the verification

Download the complete materials at the pinned revision. Only [submission/certificate.json](submission/certificate.json) goes into the checker input directory.

1. Check the local arithmetic using standard Python 3.9 or newer from the materials directory.

   ```sh
   python3 -I check_math.py
   ```

   This checks the certificate digest, rational coordinates, section domain, disjointness, sign of the second momentum, directed graph, period arithmetic and entropy bounds. It does not integrate an orbit.

2. Obtain the authorized [OpenPhysics-Bench dataset](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench), revision `f666f5077098ca7d8d474b779674899e3aaa4f22`, task `henon-heiles-chaos`. Use the unchanged task tests and set `HH_TESTS` to the absolute path of their directory. To run just the dynamical checker from the materials directory, use

   ```sh
   RSI_CHECK_WORKERS=8 RSI_CHECK_THREADS=8 HH_CHECK_ALL=1 python3 -I -B "$HH_TESTS/check.py" submission
   ```

3. For the recorded judge format, run the task's original entry point `/bin/bash /tests/test.sh` in its isolated Linux environment, with the task tests at `/tests`, the candidate directory at `/workspace/submission` (both read-only), and a fresh writable `/logs/verifier`. The replay used eight logical CPUs, 32 GiB RAM and no network inside the grader. The recorded verdict is in [check_output.txt](check_output.txt), with the complete judge console in [judge_output.txt](judge_output.txt).

Compare the valid flag, exact fraction, covering count and milestone. Execution time varies with hardware. The message rounds the energy to eight decimals. Read the exact `certified_E` field. The standalone checker uses the raw score scale. The task judge converts to leaderboard points and caps L3 at **50/100**. Both numbers refer to the same certificate.

| Artifact | SHA-256 |
|---|---|
| certificate.json | `2ea1ce727b503f56ab70681045a56a2f6033dedd2b73611beeadbdde42c02b05` |
| check.py | `b298d6cf4bb78883f90d2257798184f40b63784525f1d75853698fc309eafc16` |

The task files and checker are available through the dataset under its access terms. They are excluded from these materials.

## Method and provenance

The search combined numerical shooting, local frame adjustment and constrained optimization. It retained two alternative return paths. The solver varied how finely particular edges were partitioned and adjusted the directions of the narrow parallelograms to keep their images separated from forbidden boundaries. Only the official interval checker determines acceptance. The certificate is independently replayable without XRH or the numerical search code.

The [research log](log.md) documents multiple sessions, human intervention, source timing, prior work, failed attempts and the scope of the available records. This submission is a human-directed follow-up. It does not claim compliance with the original closed benchmark's source freeze or six-hour resource budget.
