# sum-digits

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 1
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  let abs_n = int.abs(n)
  in list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + int.parse(x) ?? 0)
```

**Diagnostic:**

```
error[E120]: this `??` groups differently since dialect 16: the same text meant something else before
  at line 3
  in ??
  here: list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + int.parse(x) ?? 0)
  hint: Since dialect 16 `??` binds looser than `+ - * / % ^ >>`, the ranges and `|>`, and tighter than the comparisons, `and` and `or`: `x ?? 0 - 1` is `x ?? (0 - 1)`, where it was `(x ?? 0) - 1`; `s + b ?? 0` is `(s + b) ?? 0`, where it was `s + (b ?? 0)`; `-x ?? 0` is `(-x) ?? 0`. Add the parentheses for the reading you mean. `almide fix` adds the ones that keep the reading this file was written for. A file stamped `@dialect(16)` is read with the new grouping and is not checked for this.
  |
3 |   list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + int.parse(x) ?? 0)
  |                                                                                     ^^
error: operator '+' requires numeric, String, or List types but got Int and Result[Int, String]
  --> /tmp/dojo-sum-digits-0.almd:3:82
  in operator +
  here: list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + int.parse(x) ?? 0)
  hint: Unwrap the Result operand first: `!` propagates the error (effect fn body), `?? fallback` supplies a default, or `match` handles ok/err
  |
3 |   list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + int.parse(x) ?? 0)
  |                                                                                  ^

2 error(s) found
FAILED: /tmp/dojo-sum-digits-0.almd
Compile error for /tmp/dojo-sum-digits-0.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (PASS)

```almide
fn sum_digits(n: Int) -> Int = 
  let abs_n = int.abs(n)
  in list.fold(string.to_list(int.to_string(abs_n)), 0, (acc, x) => acc + (int.parse(x) ?? 0))
```
