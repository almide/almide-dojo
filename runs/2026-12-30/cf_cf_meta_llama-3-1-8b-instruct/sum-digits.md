# sum-digits

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x))) 
  in sum
```

**Diagnostic:**

```
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-sum-digits-0.almd:2:133
  in call to string.from_codepoint()
  here: let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(x)
  |
2 |   let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  |                                                                                                                                     ^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-sum-digits-0.almd:2:111
  in call to int.parse()
  here: let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
2 |   let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  |                                                                                                               ^^^^^^^^^^^^^^^^^^^^^^^^
error: operator '+' requires numeric, String, or List types but got Int and Result[Int, String]
  --> /tmp/dojo-sum-digits-0.almd:2:111
  in operator +
  here: let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  hint: Unwrap the Result operand first: `!` propagates the error (effect fn body), `?? fallback` supplies a default, or `match` handles ok/err
  |
2 |   let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  |                                                                                                               ^^^^^^^^^^^^^^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Int, String) -> Int but got fn(Int, String) -> Result[Int, String]
  --> /tmp/dojo-sum-digits-0.almd:2:83
  in call to list.fold()
  here: let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  hint: The callback is FALLIBLE (`(A) -> Result[..]`) but the slot is total. Either declare the slot fallible — `f: (A) -> B!` — and consume the Result in the HOF body, or handle the error inside the lambda (`?? fallback` / match). These stdlib HOFs accept a fallible callback natively (first-err short-circuit): list.{map, filter, flat_map, filter_map, fold, find, find_map, each, any, all, count, find_index, partition, take_while, drop_while, reduce, scan, sort_by, group_by, unique_by, zip_with, update, iterate, sort_with, min_by, max_by, min_with, max_with, binary_search_by, binary_search_with}, map.{map, filter, fold, any, all, count, find, update, upsert, zip_with, filter_map, find_map, reduce, scan, partition, group_by, sort_by, sort_with, min_by, max_by, min_with, max_with}, set.{map, filter, fold, any, all, count, find, zip_with, filter_map, find_map, reduce, scan, partition, group_by, sort_by, sort_with, min_by, max_by, min_with, max_with}, option.{map, flat_map, filter, unwrap_or_else, or_else}; plain-slot transparency for user HOFs is #1108 Phase 2b-iii.
  |
2 |   let sum = list.fold(list.to_list(string.to_list(int.to_string(int.abs(n)))), 0, (acc, x) => acc + int.parse(string.from_codepoint(x)))
  |                                                                                   ^

4 error(s) found
FAILED: /tmp/dojo-sum-digits-0.almd
Compile error for /tmp/dojo-sum-digits-0.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn sum_digits(n: Int) -> Int = 
  let digits = string.to_list(int.to_string(int.abs(n)))
  in list.fold(digits, 0, (acc, x) => match int.parse(string.from_codepoint(x)) {
    ok(v) => acc + v,
    err(_) => acc
  })
```

**Diagnostic:**

```
error[E005]: argument 'n' expects Int but got String
  --> /tmp/dojo-sum-digits-1.almd:3:74
  in call to string.from_codepoint()
  here: list.fold(digits, 0, (acc, x) => match int.parse(string.from_codepoint(x)) {
  hint: Fix the argument type. Or use `int.parse(s)` to convert String to Int (returns Result[Int, String])
  try:
      // Try:
      int.parse(x)
  |
3 |   list.fold(digits, 0, (acc, x) => match int.parse(string.from_codepoint(x)) {
  |                                                                          ^
error[E005]: argument 's' expects String but got Option[String]
  --> /tmp/dojo-sum-digits-1.almd:3:52
  in call to int.parse()
  here: list.fold(digits, 0, (acc, x) => match int.parse(string.from_codepoint(x)) {
  hint: the argument is an Option[String] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
3 |   list.fold(digits, 0, (acc, x) => match int.parse(string.from_codepoint(x)) {
  |                                                    ^^^^^^^^^^^^^^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-sum-digits-1.almd
Compile error for /tmp/dojo-sum-digits-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

```almide
fn sum_digits(n: Int) -> Int = 
  let digits = string.to_list(int.to_string(int.abs(n)))
  in list.fold(digits, 0, (acc, x) => match int.parse(x) {
    ok(v) => acc + v,
    err(_) => acc
  })
```
