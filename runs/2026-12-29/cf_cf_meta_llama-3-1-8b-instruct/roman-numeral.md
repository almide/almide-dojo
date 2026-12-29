# roman-numeral

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E002`

## Attempts

### Attempt 1 (FAIL)

```almide
fn to_roman(n: Int) -> String {
  let symbols = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
  ];
  let result = String::new();
  for (value, symbol) in symbols {
    while n >= value {
      result += symbol;
      n -= value;
    }
  }
  result
}
```

**Diagnostic:**

```
error: Missing '=' before function body
  --> /tmp/dojo-roman-numeral-0.almd:1:31
  in fn
  here: fn to_roman(n: Int) -> String {
  hint: Almide requires '=' before the body. Write: fn to_roman(...) -> Type = { ... }
  |
1 | fn to_roman(n: Int) -> String {
  |                               ^
error: '::' is not valid in Almide at line 17:22
  --> /tmp/dojo-roman-numeral-0.almd:17:22
  here: let result = String::new();
  hint: Almide uses '.' for module access, not '::'. Write `list.map(...)` instead of `list::map(...)`
   |
17 |   let result = String::new();
   |                      ^
error: Almide has no compound assignment
  --> /tmp/dojo-roman-numeral-0.almd:20:15
  in assignment
  here: result += symbol;
  hint: Write the target on both sides: `result = result + ...`.
   |
20 |       result += symbol;
   |               ^
error: Almide has no compound assignment
  --> /tmp/dojo-roman-numeral-0.almd:21:10
  in assignment
  here: n -= value;
  hint: Write the target on both sides: `n = n - ...`.
   |
21 |       n -= value;
   |          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 23:3 (got RBrace '}')
  --> /tmp/dojo-roman-numeral-0.almd:23:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
23 |   }
   |   ^

5 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: Missing '=' before function body
  parse error: '::' is not valid in Almide at line 17:22
  parse error: Almide has no compound assignment
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn to_roman(n: Int) -> String = {
  let symbols = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
  ];
  let result = list.new();
  for (value, symbol) in symbols {
    while n >= value {
      result = result + [symbol];
      n = n - value;
    }
  }
  string.from_codepoint(list.to_codepoint(result))
}
```

**Diagnostic:**

```
error[E009]: cannot reassign immutable binding 'result'
  --> /tmp/dojo-roman-numeral-1.almd:20:26
  in result = ...
  here: result = result + [symbol];
  hint: Use 'var result = ...' instead of 'let result = ...' to declare a mutable variable
  try:
      // let result = ...  →  var result = ...
      var result = <initial value>
   |
17 |   let result = list.new();
   |   ---------------------- 'result' declared here
...
20 |       result = result + [symbol];
   |                          ^^^^^^
error[E009]: cannot reassign immutable binding 'n'
  --> /tmp/dojo-roman-numeral-1.almd:21:15
  in n = ...
  here: n = n - value;
  hint: 'n' is a function parameter (immutable). Use a local copy: var n_ = n
  try:
      // 'n' is a parameter — make a mutable copy:
      var n_ = n
      // ...then reassign n_ instead of n
   |
21 |       n = n - value;
   |               ^^^^^
error[E002]: undefined function 'list.to_codepoint'
  --> /tmp/dojo-roman-numeral-1.almd:24:25
  in call to list.to_codepoint()
  here: string.from_codepoint(list.to_codepoint(result))
  hint: No function 'to_codepoint' in module 'list'. The same name is in another module: `string.to_codepoint(s: String) -> Option[Int]`. Call it only if the argument types match; otherwise write it with the functions `list` has
   |
24 |   string.from_codepoint(list.to_codepoint(result))
   |                         ^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in fn 'to_roman': expected String but got Option[String]
  --> /tmp/dojo-roman-numeral-1.almd:24:3
  in fn 'to_roman'
  here: string.from_codepoint(list.to_codepoint(result))
  hint: Fix the expression type or change the expected type
   |
24 |   string.from_codepoint(list.to_codepoint(result))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

4 error(s) found
FAILED: /tmp/dojo-roman-numeral-1.almd
Compile error for /tmp/dojo-roman-numeral-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn to_roman(n: Int) -> String = {
  let symbols = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
  ];
  var result = list.new();
  var n_ = n;
  for (value, symbol) in symbols {
    while n_ >= value {
      result = result + [symbol];
      n_ = n_ - value;
    }
  }
  string.from_codepoint(list.to_codepoint(result))
}
```

**Diagnostic:**

```
error[E002]: undefined function 'list.to_codepoint'
  --> /tmp/dojo-roman-numeral-2.almd:25:25
  in call to list.to_codepoint()
  here: string.from_codepoint(list.to_codepoint(result))
  hint: No function 'to_codepoint' in module 'list'. The same name is in another module: `string.to_codepoint(s: String) -> Option[Int]`. Call it only if the argument types match; otherwise write it with the functions `list` has
   |
25 |   string.from_codepoint(list.to_codepoint(result))
   |                         ^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in fn 'to_roman': expected String but got Option[String]
  --> /tmp/dojo-roman-numeral-2.almd:25:3
  in fn 'to_roman'
  here: string.from_codepoint(list.to_codepoint(result))
  hint: Fix the expression type or change the expected type
   |
25 |   string.from_codepoint(list.to_codepoint(result))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-2.almd
Compile error for /tmp/dojo-roman-numeral-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn to_roman(n: Int) -> String = {
  let symbols = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
  ];
  var result = list.new();
  var n_ = n;
  for (value, symbol) in symbols {
    while n_ >= value {
      result = result + [symbol];
      n_ = n_ - value;
    }
  }
  string.from_codepoint(list.to_codepoint(result).get(0))
}
```

**Diagnostic:**

```
error[E002]: undefined function 'list.to_codepoint'
  --> /tmp/dojo-roman-numeral-3.almd:25:25
  in call to list.to_codepoint()
  here: string.from_codepoint(list.to_codepoint(result).get(0))
  hint: No function 'to_codepoint' in module 'list'. The same name is in another module: `string.to_codepoint(s: String) -> Option[Int]`. Call it only if the argument types match; otherwise write it with the functions `list` has
   |
25 |   string.from_codepoint(list.to_codepoint(result).get(0))
   |                         ^^^^^^^^^^^^^^^^^
error[E001]: type mismatch in fn 'to_roman': expected String but got Option[String]
  --> /tmp/dojo-roman-numeral-3.almd:25:3
  in fn 'to_roman'
  here: string.from_codepoint(list.to_codepoint(result).get(0))
  hint: Fix the expression type or change the expected type
   |
25 |   string.from_codepoint(list.to_codepoint(result).get(0))
   |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-roman-numeral-3.almd
Compile error for /tmp/dojo-roman-numeral-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
