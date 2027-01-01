# word-count

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E009`

## Attempts

### Attempt 1 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] {
    let words = string.split(s, " ").filter(|w| !w.is_empty());
    let mut m = map.new();
    list.fold(words, m, |m, w| {
        let count = map.get(m, w) ?? 0;
        map.set(m, w, count + 1);
        m
    });
    m
}
```

**Diagnostic:**

```
error: Missing '=' before function body
  --> /tmp/dojo-word-count-0.almd:1:46
  in fn
  here: fn word_count(s: String) -> Map[String, Int] {
  hint: Almide requires '=' before the body. Write: fn word_count(...) -> Type = { ... }
  |
1 | fn word_count(s: String) -> Map[String, Int] {
  |                                              ^
error: '|x|' closure syntax is not valid in Almide
  --> /tmp/dojo-word-count-0.almd:2:45
  in lambda
  here: let words = string.split(s, " ").filter(|w| !w.is_empty());
  hint: Write a lambda as `(x) => expr`: list.map(xs, (x) => x + 1).
  try:
      (x) => x + 1
  |
2 |     let words = string.split(s, " ").filter(|w| !w.is_empty());
  |                                             ^
error: '!' is not valid in Almide
  --> /tmp/dojo-word-count-0.almd:2:49
  in operator
  here: let words = string.split(s, " ").filter(|w| !w.is_empty());
  hint: Use 'not' for boolean negation. Write: not x
  try:
      a not b
  |
2 |     let words = string.split(s, " ").filter(|w| !w.is_empty());
  |                                                 ^
error: 'let mut' is not valid in Almide
  --> /tmp/dojo-word-count-0.almd:3:9
  in let mut
  here: let mut m = map.new();
  hint: Use 'var' for mutable variables. Example: var x = 0
  try:
      var x = 0
  |
3 |     let mut m = map.new();
  |         ^^^
error: '|x|' closure syntax is not valid in Almide
  --> /tmp/dojo-word-count-0.almd:4:25
  in lambda
  here: list.fold(words, m, |m, w| {
  hint: Write a lambda as `(x) => expr`: list.map(xs, (x) => x + 1).
  try:
      (x) => x + 1
  |
4 |     list.fold(words, m, |m, w| {
  |                         ^

5 error(s) found
FAILED: /tmp/dojo-word-count-0.almd
  parse error: Missing '=' before function body
  parse error: '|x|' closure syntax is not valid in Almide
  parse error: '!' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = {
    let words = string.split(s, " ").filter((w) => not w.is_empty());
    var m = map.new();
    list.fold(words, m, (m, w) => {
        let count = map.get(m, w) ?? 0;
        map.set(m, w, count + 1);
        m
    });
    m
}
```

**Diagnostic:**

```
error[E042]: this statement discards a value of type `Map[String, Int]` — the statement does nothing
  --> /tmp/dojo-word-count-1.almd:6:9
  in unused value
  here: map.set(m, w, count + 1);
  hint: Nothing reads this `Map[String, Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
6 |         map.set(m, w, count + 1);
  |         ^^^^^^^^^^^^^^^^^^^^^^^^
error[E042]: this statement discards a value of type `Map[String, Int]` — the statement does nothing
  --> /tmp/dojo-word-count-1.almd:4:14
  in unused value
  here: list.fold(words, m, (m, w) => {
  hint: Nothing reads this `Map[String, Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
4 |     list.fold(words, m, (m, w) => {
  |              ^

2 error(s) found
FAILED: /tmp/dojo-word-count-1.almd
Compile error for /tmp/dojo-word-count-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = {
    let words = string.split(s, " ").filter((w) => not w.is_empty());
    var m = map.new();
    list.fold(words, m, (m, w) => {
        let count = map.get(m, w) ?? 0;
        m = map.set(m, w, count + 1);
        m
    });
    m
}
```

**Diagnostic:**

```
error[E009]: cannot reassign immutable binding 'm'
  --> /tmp/dojo-word-count-2.almd:6:35
  in m = ...
  here: m = map.set(m, w, count + 1);
  hint: Use 'var m = ...' instead of 'let m = ...' to declare a mutable variable
  try:
      // let m = ...  →  var m = ...
      var m = <initial value>
  |
3 |     var m = map.new();
  |     ----------------- 'm' declared here
...
6 |         m = map.set(m, w, count + 1);
  |                                   ^
error[E042]: this statement discards a value of type `Map[String, Int]` — the statement does nothing
  --> /tmp/dojo-word-count-2.almd:4:14
  in unused value
  here: list.fold(words, m, (m, w) => {
  hint: Nothing reads this `Map[String, Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
4 |     list.fold(words, m, (m, w) => {
  |              ^

2 error(s) found
FAILED: /tmp/dojo-word-count-2.almd
Compile error for /tmp/dojo-word-count-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = {
    let words = string.split(s, " ").filter((w) => not w.is_empty());
    var m = map.new();
    list.fold(words, m, (m, w) => {
        let count = map.get(m, w) ?? 0;
        m = map.set(m, w, count + 1);
        m
    });
    m
}
```

**Diagnostic:**

```
error[E009]: cannot reassign immutable binding 'm'
  --> /tmp/dojo-word-count-3.almd:6:35
  in m = ...
  here: m = map.set(m, w, count + 1);
  hint: Use 'var m = ...' instead of 'let m = ...' to declare a mutable variable
  try:
      // let m = ...  →  var m = ...
      var m = <initial value>
  |
3 |     var m = map.new();
  |     ----------------- 'm' declared here
...
6 |         m = map.set(m, w, count + 1);
  |                                   ^
error[E042]: this statement discards a value of type `Map[String, Int]` — the statement does nothing
  --> /tmp/dojo-word-count-3.almd:4:14
  in unused value
  here: list.fold(words, m, (m, w) => {
  hint: Nothing reads this `Map[String, Int]`, and the call is not declared `effect` and takes no `mut` parameter, so the statement does nothing. Use the value (a copy function returns the new value: `m = map.set(m, k, v)`), or discard it on purpose with `let _ = expr` (ADR-0050).
  |
4 |     list.fold(words, m, (m, w) => {
  |              ^

2 error(s) found
FAILED: /tmp/dojo-word-count-3.almd
Compile error for /tmp/dojo-word-count-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
