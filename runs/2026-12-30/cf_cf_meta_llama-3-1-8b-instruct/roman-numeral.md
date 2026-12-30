# roman-numeral

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 2
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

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
  let result = String();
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

3 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: Almide has no compound assignment
  parse error: Almide has no compound assignment
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 23:3 (got RBrace '}')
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
  let result = String();
  for (value, symbol) in symbols {
    while n >= value {
      result = result + symbol;
      n = n - value;
    }
  }
  result
}
```

**Diagnostic:**

```
error[E003]: unknown type or constructor 'String' in call position
  --> /tmp/dojo-roman-numeral-1.almd:17:16
  in call to String()
  here: let result = String();
  hint: A type is not a conversion: write the value in a string, `"${x}"`
   |
17 |   let result = String();
   |                ^^^^^^
error: operator '+' requires numeric, String, or List types but got String and String
  --> /tmp/dojo-roman-numeral-1.almd:20:25
  in operator +
  here: result = result + symbol;
  hint: Use + with numeric types, String, List, or Bytes
   |
20 |       result = result + symbol;
   |                         ^^^^^^
error[E009]: cannot reassign immutable binding 'result'
  --> /tmp/dojo-roman-numeral-1.almd:20:25
  in result = ...
  here: result = result + symbol;
  hint: Use 'var result = ...' instead of 'let result = ...' to declare a mutable variable
  try:
      // let result = ...  →  var result = ...
      var result = <initial value>
   |
17 |   let result = String();
   |   ---------------------- 'result' declared here
...
20 |       result = result + symbol;
   |                         ^^^^^^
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
error[E001]: type mismatch in fn 'to_roman': expected String (the builtin) but got String (the declared `type String`)
  --> /tmp/dojo-roman-numeral-1.almd:24:3
  in fn 'to_roman'
  here: result
  hint: `String` here is a type declared under the builtin's name, not the builtin `String`. In the file that declares it, the bare `String` names that type in every position, signatures included (module-system §4.5), so the builtin cannot be written there: rename the declared type, or declare it in its own module and write it qualified
   |
24 |   result
   |   ^^^^^^

5 error(s) found
FAILED: /tmp/dojo-roman-numeral-1.almd
Compile error for /tmp/dojo-roman-numeral-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (PASS)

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
  var result = "";
  var n_ = n;
  for (value, symbol) in symbols {
    while n_ >= value {
      result = result + symbol;
      n_ = n_ - value;
    }
  }
  result
}
```
