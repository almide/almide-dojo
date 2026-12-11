# caesar-cipher

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E030`

## Attempts

### Attempt 1 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 && codepoint <= 122 then {
      let new_codepoint = (codepoint - 97 + shift) % 26 + 97
      string.from_codepoint(new_codepoint) ?? ""
    } else {
      string.from_codepoint(codepoint) ?? ""
    }
  })
  string.join(shifted, "")
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 && codepoint <= 122 then {
      let new_codepoint = (codepoint - 97 - shift + 26) % 26 + 97
      string.from_codepoint(new_codepoint) ?? ""
    } else {
      string.from_codepoint(codepoint) ?? ""
    }
  })
  string.join(shifted, "")
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:4:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then {
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
  |
4 |     if codepoint >= 97 && codepoint <= 122 then {
  |                        ^^
error: '&&' is not valid in Almide
  --> /tmp/dojo-caesar-cipher-0.almd:17:24
  in operator
  here: if codepoint >= 97 && codepoint <= 122 then {
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
17 |     if codepoint >= 97 && codepoint <= 122 then {
   |                        ^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-0.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E002]: undefined function 'string.join'
  --> /tmp/dojo-caesar-cipher-0.almd:11:3
  in call to string.join()
  here: string.join(shifted, "")
  hint: `string.join` was removed at dialect epoch 15: rewrite as `list.join(xs, sep)`: the list is the receiver (R-string-01)
   |
11 |   string.join(shifted, "")
   |   ^^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-0.almd:16:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
16 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E002]: undefined function 'string.join'
  --> /tmp/dojo-caesar-cipher-0.almd:24:3
  in call to string.join()
  here: string.join(shifted, "")
  hint: `string.join` was removed at dialect epoch 15: rewrite as `list.join(xs, sep)`: the list is the receiver (R-string-01)
   |
24 |   string.join(shifted, "")
   |   ^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?3])
  --> /tmp/dojo-caesar-cipher-0.almd:3:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                               ^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-caesar-cipher-0.almd:16:31
  in this expression with an unconstrained type
  here: let shifted = codepoints.map((codepoint) => {
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
16 |   let shifted = codepoints.map((codepoint) => {
   |                               ^

8 error(s) found
FAILED: /tmp/dojo-caesar-cipher-0.almd
  parse error: '&&' is not valid in Almide
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-caesar-cipher-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then {
      let new_codepoint = (codepoint - 97 + shift) % 26 + 97
      string.from_codepoint(new_codepoint) ?? ""
    } else {
      string.from_codepoint(codepoint) ?? ""
    }
  })
  list.join(shifted, "")
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    if codepoint >= 97 and codepoint <= 122 then {
      let new_codepoint = (codepoint - 97 - shift + 26) % 26 + 97
      string.from_codepoint(new_codepoint) ?? ""
    } else {
      string.from_codepoint(codepoint) ?? ""
    }
  })
  list.join(shifted, "")
}
```

**Diagnostic:**

```
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-1.almd:16:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
16 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-caesar-cipher-1.almd
Compile error for /tmp/dojo-caesar-cipher-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    match string.from_codepoint(codepoint) {
      some(c) => {
        if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
          let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
          string.from_codepoint(new_codepoint) ?? ""
        } else {
          c
        }
      },
      none => c
    }
  })
  list.join(shifted, "")
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    match string.from_codepoint(codepoint) {
      some(c) => {
        if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
          let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
          string.from_codepoint(new_codepoint) ?? ""
        } else {
          c
        }
      },
      none => c
    }
  })
  list.join(shifted, "")
}
```

**Diagnostic:**

```
error[E030]: operator '>=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-2.almd:6:38
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                      ^^
error[E030]: operator '<=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-2.almd:6:71
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                                                       ^^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:7:57
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use numeric types (Int or Float)
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                         ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:7:62
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                              ^^^^^
error: operator '%' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:7:71
  in operator %
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use numeric types (Int or Float)
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                                       ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:7:76
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                                            ^^
error[E005]: argument 'n' expects Int but got Option[Int]
  --> /tmp/dojo-caesar-cipher-2.almd:8:33
  in call to string.from_codepoint()
  here: string.from_codepoint(new_codepoint) ?? ""
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
8 |           string.from_codepoint(new_codepoint) ?? ""
  |                                 ^^^^^^^^^^^^^
error[E003]: undefined variable 'c'
  --> /tmp/dojo-caesar-cipher-2.almd:13:15
  in variable c
  here: none => c
  hint: Check the variable name
   |
13 |       none => c
   |               ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E030]: operator '>=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-2.almd:24:38
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                      ^^
error[E030]: operator '<=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-2.almd:24:71
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                                                       ^^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:25:57
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                         ^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:25:62
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                              ^^^^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:25:70
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                      ^^
error: operator '%' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:25:76
  in operator %
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                            ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-2.almd:25:81
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                                 ^^
error[E005]: argument 'n' expects Int but got Option[Int]
  --> /tmp/dojo-caesar-cipher-2.almd:26:33
  in call to string.from_codepoint()
  here: string.from_codepoint(new_codepoint) ?? ""
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
26 |           string.from_codepoint(new_codepoint) ?? ""
   |                                 ^^^^^^^^^^^^^
error[E003]: undefined variable 'c'
  --> /tmp/dojo-caesar-cipher-2.almd:31:15
  in variable c
  here: none => c
  hint: Check the variable name
   |
31 |       none => c
   |               ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-2.almd:21:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
21 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E037]: operator '>=' compares Option[Int] with Int
  at line 6
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |            ^
error[E037]: operator '<=' compares Option[Int] with Int
  at line 6
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                             ^
error[E037]: operator '>=' compares Option[Int] with Int
  at line 24
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |            ^
error[E037]: operator '<=' compares Option[Int] with Int
  at line 24
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                             ^

23 error(s) found
FAILED: /tmp/dojo-caesar-cipher-2.almd
Compile error for /tmp/dojo-caesar-cipher-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn encrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    match string.from_codepoint(codepoint) {
      some(c) => {
        if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
          let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
          string.from_codepoint(new_codepoint) ?? ""
        } else {
          c
        }
      },
      none => c
    }
  })
  list.join(shifted, "")
}

fn decrypt(text: String, shift: Int) -> String = {
  let codepoints = string.to_list(text).map(string.to_codepoint)
  let shifted = codepoints.map((codepoint) => {
    match string.from_codepoint(codepoint) {
      some(c) => {
        if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
          let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
          string.from_codepoint(new_codepoint) ?? ""
        } else {
          c
        }
      },
      none => c
    }
  })
  list.join(shifted, "")
}
```

**Diagnostic:**

```
error[E030]: operator '>=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-3.almd:6:38
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                      ^^
error[E030]: operator '<=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-3.almd:6:71
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                                                       ^^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:7:57
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use numeric types (Int or Float)
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                         ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:7:62
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                              ^^^^^
error: operator '%' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:7:71
  in operator %
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use numeric types (Int or Float)
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                                       ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:7:76
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
  |
7 |           let new_codepoint = (string.to_codepoint(c) - 97 + shift) % 26 + 97
  |                                                                            ^^
error[E005]: argument 'n' expects Int but got Option[Int]
  --> /tmp/dojo-caesar-cipher-3.almd:8:33
  in call to string.from_codepoint()
  here: string.from_codepoint(new_codepoint) ?? ""
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
  |
8 |           string.from_codepoint(new_codepoint) ?? ""
  |                                 ^^^^^^^^^^^^^
error[E003]: undefined variable 'c'
  --> /tmp/dojo-caesar-cipher-3.almd:13:15
  in variable c
  here: none => c
  hint: Check the variable name
   |
13 |       none => c
   |               ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:3:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
  |
3 |   let shifted = codepoints.map((codepoint) => {
  |                 ^^^^^^^^^^
error[E030]: operator '>=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-3.almd:24:38
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                      ^^
error[E030]: operator '<=' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-caesar-cipher-3.almd:24:71
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                                                       ^^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:25:57
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                         ^^
error: operator '-' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:25:62
  in operator -
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                              ^^^^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:25:70
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                      ^^
error: operator '%' requires numeric types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:25:76
  in operator %
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use numeric types (Int or Float)
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                            ^^
error: operator '+' requires numeric, String, or List types but got Option[Int] and Int
  --> /tmp/dojo-caesar-cipher-3.almd:25:81
  in operator +
  here: let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
  hint: Use + with numeric types, String, List, or Bytes
   |
25 |           let new_codepoint = (string.to_codepoint(c) - 97 - shift + 26) % 26 + 97
   |                                                                                 ^^
error[E005]: argument 'n' expects Int but got Option[Int]
  --> /tmp/dojo-caesar-cipher-3.almd:26:33
  in call to string.from_codepoint()
  here: string.from_codepoint(new_codepoint) ?? ""
  hint: the argument is an Option[Int] — unwrap it first: `?? fallback` supplies a default, or `match` handles the none case
   |
26 |           string.from_codepoint(new_codepoint) ?? ""
   |                                 ^^^^^^^^^^^^^
error[E003]: undefined variable 'c'
  --> /tmp/dojo-caesar-cipher-3.almd:31:15
  in variable c
  here: none => c
  hint: Check the variable name
   |
31 |       none => c
   |               ^
error[E005]: argument 'f' expects fn(Option[Int]) -> B but got fn(Int) -> String
  --> /tmp/dojo-caesar-cipher-3.almd:21:17
  in call to list.map()
  here: let shifted = codepoints.map((codepoint) => {
  hint: Fix the argument type
   |
21 |   let shifted = codepoints.map((codepoint) => {
   |                 ^^^^^^^^^^
error[E037]: operator '>=' compares Option[Int] with Int
  at line 6
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |            ^
error[E037]: operator '<=' compares Option[Int] with Int
  at line 6
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
  |
6 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  |                                             ^
error[E037]: operator '>=' compares Option[Int] with Int
  at line 24
  in operator >=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |            ^
error[E037]: operator '<=' compares Option[Int] with Int
  at line 24
  in operator <=
  here: if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
24 |         if string.to_codepoint(c) >= 97 and string.to_codepoint(c) <= 122 then {
   |                                             ^

23 error(s) found
FAILED: /tmp/dojo-caesar-cipher-3.almd
Compile error for /tmp/dojo-caesar-cipher-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
