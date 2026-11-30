# MSR cross-language run 2026-11-30 [no-cheatsheet]

> **Verdict: `comparable` — every language saw the same complete task set, and the bank discriminated**
>
> - certified as a comparison: **yes**
> - the bank discriminated: **yes**

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **planned tasks**: 21 (msr/task-set.json rev 2026-09-22.1) — every rate below has this as its denominator
- **retries**: 3
- **conditions**: `shipped` (every language), `bare` (Almide only — the effect-declaration A/B below)
- **manifest**: manifest.json next to this file (`verdict`, and the per-cell states in results.json)

| language | toolchain | reached | absent | final pass (of 21) | 1-shot (of 21) | retries |
|---|---|---|---|---|---|---|
| Almide | almide 0.69.0 (release, 39f128a2d) | 21/21 | 0 | 17/21 (80%) | 11/21 (52%) | 19 |

## Per task

| task | Almide |
|---|---|
| `clamp` | pass |
| `count-vowels` | pass |
| `factorial` | pass |
| `fibonacci` | pass |
| `fizzbuzz` | pass@1 |
| `gcd` | pass |
| `is-palindrome` | pass |
| `is-prime` | pass@1 |
| `list-sum` | pass |
| `remove-duplicates` | pass |
| `repeat-string` | pass |
| `string-reverse` | pass |
| `sum-digits` | pass@1 |
| `title-case` | pass@2 |
| `anagram-check` | pass@1 |
| `balanced-parens` | FAIL |
| `caesar-cipher` | FAIL |
| `flatten-nested` | pass |
| `roman-numeral` | FAIL |
| `run-length-encoding` | FAIL |
| `matrix-ops` | pass@1 |

Cell states (almide/almide#1963): `pass` / `pass@N` / `FAIL` = `measured`; `not-run` = planned, but the model was never answered (see `reason` in results.json); `n/t` = `harness-limitation`, the toolchain is not on this machine. A rate printed as `a–b%` has `not-run` cells: the true rate is somewhere in that interval, and the row is not comparable with a complete one.

## Effect-declaration A/B (almide-dojo#2) — Almide only

> **A/B verdict: `comparable`** — certified as a comparison: **yes**; the bank discriminated: **yes**

Arm A is the Almide row above (the same cells). Arm B re-asks the same 21 tasks with the only change being the Almide notes; the pinned compiler still enforces effects in both arms, and the other languages have no effect system to remove.

| arm | what the model is told | reached | final pass (of 21) | 1-shot (of 21) | retries |
|---|---|---|---|---|---|
| Almide · `shipped` | the Almide notes as every run sends them, which teach the effect discipline | 21/21 | 17/21 (80%) | 11/21 (52%) | 19 |
| Almide · `bare` | the notes replaced by one line like the other languages' (standard library only, one file built with `almide build`): no syntax, no stdlib listing; signatures, user prompt, retry prompt, model, sampling and the compiler unchanged | 21/21 | 9/21 (42%) | 0/21 (0%) | 55 |

| task | `shipped` | `bare` |
|---|---|---|
| `clamp` | pass | pass@2 |
| `count-vowels` | pass | FAIL |
| `factorial` | pass | pass@2 |
| `fibonacci` | pass | pass@2 |
| `fizzbuzz` | pass@1 | pass@2 |
| `gcd` | pass | pass@2 |
| `is-palindrome` | pass | FAIL |
| `is-prime` | pass@1 | pass@2 |
| `list-sum` | pass | FAIL |
| `remove-duplicates` | pass | FAIL |
| `repeat-string` | pass | FAIL |
| `string-reverse` | pass | FAIL |
| `sum-digits` | pass@1 | pass@2 |
| `title-case` | pass@2 | pass@3 |
| `anagram-check` | pass@1 | FAIL |
| `balanced-parens` | FAIL | FAIL |
| `caesar-cipher` | FAIL | FAIL |
| `flatten-nested` | pass | FAIL |
| `roman-numeral` | FAIL | pass@2 |
| `run-length-encoding` | FAIL | FAIL |
| `matrix-ops` | pass@1 | FAIL |
