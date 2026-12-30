# word-count

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ") 
  list.fold(words, map.new(), (m, w) => 
    match w {
      some(w) => 
        let count = map.get(m, w) ?? 0
        map.set(m, w, count + 1),
      none => m
    })
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-word-count-0.almd:6:9
  in let-in
  here: let count = map.get(m, w) ?? 0
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
6 |         let count = map.get(m, w) ?? 0
  |         ^^^
error: this indented line is not part of `fn word_count`: a body without braces is a single expression
  --> /tmp/dojo-word-count-0.almd:9:5
  in fn body
  here: })
  hint: `fn word_count` ends after its first expression (line 8), so line 9 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn word_count(s: String) -> Map[String, Int] = {
        let words = string.split(s, " ")
        list.fold(words, map.new(), (m, w) =>
          match w {
            some(w) =>
              let count = map.get(m, w) ?? 0
              map.set(m, w, count + 1),
            none => m
          })
      }
  |
1 | fn word_count(s: String) -> Map[String, Int] =
  | ------------- declared here
...
9 |     })
  |     ^

2 error(s) found
FAILED: /tmp/dojo-word-count-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: this indented line is not part of `fn word_count`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = {
  let words = string.split(s, " ")
  list.filter(words, (w) => w != "")
  list.fold(words, map.new(), (m, w) => {
    match w {
      some(w) => {
        let count = map.get(m, w) ?? 0
        map.set(m, w, count + 1)
      },
      none => m
    }
  })
}
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-1.almd:5:11
  in match pattern
  here: match w {
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
5 |     match w {
  |           ^
error: pattern `none` cannot match String — the subject is not an Option
  --> /tmp/dojo-word-count-1.almd:8:31
  in match pattern
  here: map.set(m, w, count + 1)
  hint: the value is already a plain String. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
8 |         map.set(m, w, count + 1)
  |                               ^
error[E018]: cannot infer the element type of empty map `[:]`
  --> /tmp/dojo-word-count-1.almd:4:20
  in empty map `[:]` with no element-type context
  here: list.fold(words, map.new(), (m, w) => {
  hint: empty map `[:]`'s element type cannot be inferred here. An empty collection carries no element to infer from — bind it with explicit key/value types, e.g. `let m: Map[String, Int] = [:]`. (Almide follows Rust/Swift: an undecidable empty collection is an error even if its elements are never read; it is never silently defaulted.)
  try:
      let m: Map[String, Int] = [:]
  |
4 |   list.fold(words, map.new(), (m, w) => {
  |                    ^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-1.almd:4:20
  in this expression with an unconstrained type
  here: list.fold(words, map.new(), (m, w) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
4 |   list.fold(words, map.new(), (m, w) => {
  |                    ^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-1.almd:8:9
  in this expression with an unconstrained type
  here: map.set(m, w, count + 1)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
8 |         map.set(m, w, count + 1)
  |         ^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Map[Unknown, Int])
  --> /tmp/dojo-word-count-1.almd:4:12
  in this expression with an unconstrained type
  here: list.fold(words, map.new(), (m, w) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Map[Int, Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
4 |   list.fold(words, map.new(), (m, w) => {
  |            ^
error[E042]: this statement discards a value of type `List[String]` — the statement does nothing
  --> /tmp/dojo-word-count-1.almd:3:3
  in unused value
  here: list.filter(words, (w) => w != "")
  hint: Nothing reads this `List[String]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
3 |   list.filter(words, (w) => w != "")
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

7 error(s) found
FAILED: /tmp/dojo-word-count-1.almd
Compile error for /tmp/dojo-word-count-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

```almide
fn word_count(s: String) -> Map[String, Int] = {
  let words = string.split(s, " ")
  let filtered_words = list.filter(words, (w) => w != "")
  let m: Map[String, Int] = map.new()
  list.fold(filtered_words, m, (m, w) => {
    let count = map.get(m, w) ?? 0
    map.set(m, w, count + 1)
  })
}
```
