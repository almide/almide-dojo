# caesar-cipher

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = 
  string.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          let 
            code = string.to_codepoint(c) ?? 0
            new_code = (code - 97 + shift) % 26 + 97
          in
            string.from_codepoint(new_code) ?? ""
        else
          c
    )
  )

fn decrypt(text: String, shift: Int) -> String = 
  string.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          let 
            code = string.to_codepoint(c) ?? 0
            new_code = (code - 97 - shift + 26) % 26 + 97
          in
            string.from_codepoint(new_code) ?? ""
        else
          c
    )
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:7:11
  in let-in
  here: let
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
7 |           let
  |           ^^^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:23:11
  in let-in
  here: let
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
23 |           let
   |           ^^^

2 error(s) found
FAILED: /tmp/dojo-caesar-cipher-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-caesar-cipher-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = 
  string.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          {
            let code = string.to_codepoint(c) ?? 0
            let new_code = (code - 97 + shift) % 26 + 97
            string.from_codepoint(new_code) ?? ""
          }
        else
          c
    )
  )

fn decrypt(text: String, shift: Int) -> String = 
  string.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          {
            let code = string.to_codepoint(c) ?? 0
            let new_code = (code - 97 - shift + 26) % 26 + 97
            string.from_codepoint(new_code) ?? ""
          }
        else
          c
    )
  )
```

**Diagnostic:**

```
error[E002]: undefined function 'string.join'
  --> /tmp/dojo-caesar-cipher-1.almd:2:3
  in call to string.join()
  here: string.join(
  hint: `string.join` was removed at dialect epoch 15: rewrite as `list.join(xs, sep)`: the list is the receiver (R-string-01)
  |
2 |   string.join(
  |   ^^^^^^^^^^^
error[E002]: undefined function 'string.join'
  --> /tmp/dojo-caesar-cipher-1.almd:18:3
  in call to string.join()
  here: string.join(
  hint: `string.join` was removed at dialect epoch 15: rewrite as `list.join(xs, sep)`: the list is the receiver (R-string-01)
   |
18 |   string.join(
   |   ^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-caesar-cipher-1.almd
Compile error for /tmp/dojo-caesar-cipher-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

```almide
fn encrypt(text: String, shift: Int) -> String = 
  list.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          {
            let code = string.to_codepoint(c) ?? 0
            let new_code = (code - 97 + shift) % 26 + 97
            string.from_codepoint(new_code) ?? ""
          }
        else
          c
    ),
    ""
  )

fn decrypt(text: String, shift: Int) -> String = 
  list.join(
    list.map(
      string.to_list(text),
      (c) => 
        if string.is_lower(c) then
          {
            let code = string.to_codepoint(c) ?? 0
            let new_code = (code - 97 - shift + 26) % 26 + 97
            string.from_codepoint(new_code) ?? ""
          }
        else
          c
    ),
    ""
  )
```
