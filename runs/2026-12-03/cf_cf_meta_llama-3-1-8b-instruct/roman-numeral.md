# roman-numeral

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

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
  ]

  let result = list.fold(symbols, "", (acc, (value, symbol)) => {
    while n >= value {
      n -= value
      acc + symbol
    }
    acc
  })

  result
}
```

**Diagnostic:**

```
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-roman-numeral-0.almd:20:10
  in assignment-in-expr
  here: n -= value
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
20 |       n -= value
   |          ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 24:4 (got RParen ')')
  --> /tmp/dojo-roman-numeral-0.almd:24:4
  here: })
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
24 |   })
   |    ^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-0.almd:15:9
  in fn 'to_roman'
  here: (1, "I")
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
15 |     (1, "I")
   |         ^^^

3 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: Assignments return Unit and can't appear here
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 24:4 (got RParen ')')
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
  ]

  let result = list.fold(symbols, "", (acc, (value, symbol)) => {
    let count = n / value
    let new_acc = list.fold(list.repeat(symbol, count), acc, (acc, _) => acc)
    new_acc
  })

  result
}
```

**Diagnostic:**

```
FAILED: /tmp/dojo-roman-numeral-1.almd
  test: to_roman 1
  at:   /tmp/dojo-roman-numeral-1.almd:27
  expected: I
  found:    
  test: to_roman 4
  at:   /tmp/dojo-roman-numeral-1.almd:28
  expected: IV
  found:    
  test: to_roman 9
  at:   /tmp/dojo-roman-numeral-1.almd:29
  expected: IX
  found:    
  test: to_roman 14
  at:   /tmp/dojo-roman-numeral-1.almd:30
  expected: XIV
  found:    
  test: to_roman 42
  at:   /tmp/dojo-roman-numeral-1.almd:31
  expected: XLII
  found:    
  test: to_roman 99
  at:   /tmp/dojo-roman-numeral-1.almd:32
  expected: XCIX
  found:    
  test: to_roman 399
  at:   /tmp/dojo-roman-numeral-1.almd:33
  expected: CCCXCIX
  found:    
  test: to_roman 500
  at:   /tmp/dojo-roman-numeral-1.almd:34
  expected: D
  found:    
  test: to_roman 1994
  at:   /tmp/dojo-roman-numeral-1.almd:35
  expected: MCMXCIV
  found:    
  test: to_roman 3999
  at:   /tmp/dojo-roman-numeral-1.almd:36
  expected: MMMCMXCIX
  found:    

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
  ]

  let result = list.fold(symbols, "", (acc, (value, symbol)) => {
    let count = n / value
    let new_acc = list.fold(list.repeat(symbol, count), acc, (acc, _) => acc)
    new_acc
  })

  let remaining = n - list.fold(symbols, 0, (acc, (value, _)) => {
    let count = acc / value
    acc - count * value
  })

  if remaining > 0 then {
    let last_symbol = list.last(symbols)
    let last_value = last_symbol._1
    let last_symbol_str = last_symbol._2
    let count = remaining / last_value
    let new_acc = list.fold(list.repeat(last_symbol_str, count), result, (acc, _) => acc)
    new_acc
  } else {
    result
  }
}
```

**Diagnostic:**

```
error[E013]: field access '._1' on Option[(Int, String)] — the value is optional
  --> /tmp/dojo-roman-numeral-2.almd:31:22
  in field access ._1
  here: let last_value = last_symbol._1
  hint: Use optional chaining: `?._1` yields Option[field type] ((Int, String) may be absent). To unwrap first: `?? fallback`, or `match` on some/none.
  try:
      last_symbol?._1
   |
31 |     let last_value = last_symbol._1
   |                      ^^^^^^^^^^^
error[E013]: field access '._2' on Option[(Int, String)] — the value is optional
  --> /tmp/dojo-roman-numeral-2.almd:32:27
  in field access ._2
  here: let last_symbol_str = last_symbol._2
  hint: Use optional chaining: `?._2` yields Option[field type] ((Int, String) may be absent). To unwrap first: `?? fallback`, or `match` on some/none.
  try:
      last_symbol?._2
   |
32 |     let last_symbol_str = last_symbol._2
   |                           ^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[Unknown])
  --> /tmp/dojo-roman-numeral-2.almd:34:29
  in this expression with an unconstrained type
  here: let new_acc = list.fold(list.repeat(last_symbol_str, count), result, (acc, _) => acc)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
34 |     let new_acc = list.fold(list.repeat(last_symbol_str, count), result, (acc, _) => acc)
   |                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

3 error(s) found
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
  ]

  let result = list.fold(symbols, "", (acc, (value, symbol)) => {
    let count = n / value
    let new_acc = list.fold(list.repeat(symbol, count), acc, (acc, _) => acc)
    new_acc
  })

  let remaining = n - list.fold(symbols, 0, (acc, (value, _)) => {
    let count = acc / value
    acc - count * value
  })

  if remaining > 0 then {
    let last_symbol = list.last(symbols)
    match last_symbol {
      some((last_value, last_symbol_str)) => {
        let count = remaining / last_value
        let new_acc = list.fold(list.repeat(last_symbol_str, count), result, (acc, _) => acc)
        new_acc
      },
      none => result
    }
  } else {
    result
  }
}
```

**Diagnostic:**

```
FAILED: /tmp/dojo-roman-numeral-3.almd
  test: to_roman 1
  at:   /tmp/dojo-roman-numeral-3.almd:44
  expected: I
  found:    
  test: to_roman 4
  at:   /tmp/dojo-roman-numeral-3.almd:45
  expected: IV
  found:    
  test: to_roman 9
  at:   /tmp/dojo-roman-numeral-3.almd:46
  expected: IX
  found:    
  test: to_roman 14
  at:   /tmp/dojo-roman-numeral-3.almd:47
  expected: XIV
  found:    
  test: to_roman 42
  at:   /tmp/dojo-roman-numeral-3.almd:48
  expected: XLII
  found:    
  test: to_roman 99
  at:   /tmp/dojo-roman-numeral-3.almd:49
  expected: XCIX
  found:    
  test: to_roman 399
  at:   /tmp/dojo-roman-numeral-3.almd:50
  expected: CCCXCIX
  found:    
  test: to_roman 500
  at:   /tmp/dojo-roman-numeral-3.almd:51
  expected: D
  found:    
  test: to_roman 1994
  at:   /tmp/dojo-roman-numeral-3.almd:52
  expected: MCMXCIV
  found:    
  test: to_roman 3999
  at:   /tmp/dojo-roman-numeral-3.almd:53
  expected: MMMCMXCIX
  found:    

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
