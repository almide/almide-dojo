# word-count

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 1
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] =
  let
    words = list.filter(string.split(s, " "), (w) => w != "")
    freq_map = list.fold(words, map.new(), (m, w) =>
      map.set(m, w, map.get(m, w) ?? 0 + 1)
    )
  in
    freq_map
```

**Diagnostic:**

```
error: `let` must be followed by the name it binds; a `let` block closed by `in` is Haskell/OCaml layout
  --> /tmp/dojo-word-count-0.almd:2:6
  in let ... in
  here: let
  hint: In Almide each binding is its own statement — `let x = expr`, one per line inside a block `{ ... }` — and the block's last expression is its value. There is no `in`.
  try:
      {
          let a = 1
          let b = 2
          a + b
      }
  |
2 |   let
  |      ^
error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
  --> /tmp/dojo-word-count-0.almd:7:3
  in let ... in
  here: in
  hint: Almide has no `in`. Bindings are statements — one `let x = expr` per line inside a block `{ ... }` — and the block's last expression is its value. Delete the `in` and keep what follows it as the last line.
  try:
      {
          let x = 1
          let y = 2
          x + y
      }
  |
7 |   in
  |   ^^

2 error(s) found
FAILED: /tmp/dojo-word-count-0.almd
  parse error: `let` must be followed by the name it binds; a `let` block closed by `in` is Haskell/OCaml layout
  parse error: `in` does not start an expression: `let ... in <expr>` is OCaml/Haskell syntax
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (PASS)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  {
    let words = list.filter(string.split(s, " "), (w) => w != "")
    let freq_map = list.fold(words, map.new(), (m, w) => 
      map.set(m, w, map.get(m, w) ?? 0 + 1)
    )
    freq_map
  }
```
