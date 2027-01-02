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
    let count = map.get(m, w) ?? 0
    map.set(m, w, count + 1)
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-word-count-0.almd:4:5
  in let-in
  here: let count = map.get(m, w) ?? 0
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
4 |     let count = map.get(m, w) ?? 0
  |     ^^^

1 error(s) found
FAILED: /tmp/dojo-word-count-0.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ")
  list.filter(words, (w) => w != "")
  list.fold(words, map.new(), (m, w) => 
    let count = map.get(m, w) ?? 0
    map.set(m, w, count + 1)
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-word-count-1.almd:5:5
  in let-in
  here: let count = map.get(m, w) ?? 0
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
5 |     let count = map.get(m, w) ?? 0
  |     ^^^

1 error(s) found
FAILED: /tmp/dojo-word-count-1.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ")
  list.filter(words, (w) => w != "")
  list.fold(words, map.new(), (m, w) => 
    let count = map.get(m, w) ?? 0
    map.set(m, w, count + 1)
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-word-count-2.almd:5:5
  in let-in
  here: let count = map.get(m, w) ?? 0
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
5 |     let count = map.get(m, w) ?? 0
  |     ^^^

1 error(s) found
FAILED: /tmp/dojo-word-count-2.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn word_count(s: String) -> Map[String, Int] = 
  let words = string.split(s, " ")
  list.filter(words, (w) => w != "")
  list.fold(words, map.new(), (m, w) => 
    let count = map.get(m, w) ?? 0
    map.set(m, w, count + 1)
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-word-count-3.almd:5:5
  in let-in
  here: let count = map.get(m, w) ?? 0
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
5 |     let count = map.get(m, w) ?? 0
  |     ^^^

1 error(s) found
FAILED: /tmp/dojo-word-count-3.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-word-count-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
