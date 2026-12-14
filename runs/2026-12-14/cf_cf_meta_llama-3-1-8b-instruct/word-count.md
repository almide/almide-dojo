# word-count

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ") 
  list.fold(words, map.new(), (m, w) => 
    match string.trim(w) {
      some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
      none => m
    })
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-0.almd:4:23
  in match pattern
  here: match string.trim(w) {
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
4 |     match string.trim(w) {
  |                       ^
error: pattern `none` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-0.almd:5:53
  in match pattern
  here: some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
5 |       some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  |                                                     ^
error[E018]: cannot infer the element type of empty map `[:]`
  --> /tmp/dojo-word-count-0.almd:3:20
  in empty map `[:]` with no element-type context
  here: list.fold(words, map.new(), (m, w) =>
  hint: empty map `[:]`'s element type cannot be inferred here. An empty collection carries no element to infer from — bind it with explicit key/value types, e.g. `let m: Map[String, Int] = [:]`. (Almide follows Rust/Swift: an undecidable empty collection is an error even if its elements are never read; it is never silently defaulted.)
  try:
      let m: Map[String, Int] = [:]
  |
3 |   list.fold(words, map.new(), (m, w) =>
  |                    ^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-0.almd:3:20
  in this expression with an unconstrained type
  here: list.fold(words, map.new(), (m, w) =>
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   list.fold(words, map.new(), (m, w) =>
  |                    ^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-0.almd:5:18
  in this expression with an unconstrained type
  here: some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
5 |       some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  |                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-0.almd:3:12
  in this expression with an unconstrained type
  here: list.fold(words, map.new(), (m, w) =>
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   list.fold(words, map.new(), (m, w) =>
  |            ^

6 error(s) found
FAILED: /tmp/dojo-word-count-0.almd
Compile error for /tmp/dojo-word-count-0.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ") 
  let m: Map[String, Int] = map.new()
  list.fold(words, m, (m, w) => 
    match string.trim(w) {
      some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
      none => m
    })
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-1.almd:5:23
  in match pattern
  here: match string.trim(w) {
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
5 |     match string.trim(w) {
  |                       ^
error: pattern `none` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-1.almd:6:53
  in match pattern
  here: some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
6 |       some(w) => map.set(m, w, map.get(m, w) ?? 0 + 1),
  |                                                     ^

2 error(s) found
FAILED: /tmp/dojo-word-count-1.almd
Compile error for /tmp/dojo-word-count-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ") 
  let m: Map[String, Int] = map.new()
  list.fold(words, m, (m, w) => 
    match string.trim(w) {
      w => map.set(m, w, map.get(m, w) ?? 0 + 1),
      _ => m
    })
```

**Diagnostic:**

```
error[E014]: unreachable match arm
  --> /tmp/dojo-word-count-2.almd:7:12
  in match
  here: _ => m
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
  |
7 |       _ => m
  |            ^

1 error(s) found
FAILED: /tmp/dojo-word-count-2.almd
Compile error for /tmp/dojo-word-count-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ") 
  let m: Map[String, Int] = map.new()
  list.filter(words, (w) => string.trim(w) != "")
  list.fold(words, m, (m, w) => 
    map.set(m, w, map.get(m, w) ?? 0 + 1))
```

**Diagnostic:**

```
FAILED: /tmp/dojo-word-count-3.almd
  test: word_count empty
  at:   /tmp/dojo-word-count-3.almd:8
  hint: item 0 differs
  diff: -expected +found
    - :
    + "": 1

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
