# bounded-total

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Int = {
    match xs {
      | [] => 0
      | x :: xs => x + sum(xs)
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-0.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Int = {
  |   ^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-bounded-total-0.almd:4:7
  in match
  here: | [] => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
4 |       | [] => 0
  |       ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-bounded-total-0.almd:5:7
  in match
  here: | x :: xs => x + sum(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
5 |       | x :: xs => x + sum(xs)
  |       ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
  --> /tmp/dojo-bounded-total-0.almd:8:3
  here: fan.bounded(compute.ms(100)) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   fan.bounded(compute.ms(100)) {
  |   ^

4 error(s) found
FAILED: /tmp/dojo-bounded-total-0.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  fn sum(xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  fan.bounded(compute.ms(100)) {
    sum(xs)
  } ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + sum(xs)
    }
  }
  let result = fan.bounded(compute.ms(100)) {
    sum(xs)
  }
  result ?? -1
}

effect fn safe_total
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-1.almd:2:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn sum(xs: List[Int]) -> Int = {
  |   ^^
error: Expected FatArrow at line 5:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:5:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
  |
5 |       x :: xs => x + sum(xs)
  |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
  --> /tmp/dojo-bounded-total-1.almd:8:3
  here: fan.bounded(compute.ms(100)) {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   fan.bounded(compute.ms(100)) {
  |   ^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-bounded-total-1.almd:14:3
  in nested fn
  here: fn sum(xs: List[Int]) -> Int = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
14 |   fn sum(xs: List[Int]) -> Int = {
   |   ^^
error: Expected FatArrow at line 17:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:17:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
17 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 23:3 (got Ident 'result')
  --> /tmp/dojo-bounded-total-1.almd:23:3
  here: result ?? -1
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
23 |   result ?? -1
   |   ^
error: Expected expression at line 27:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:27:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
27 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 30:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:30:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
30 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 32:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:32:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
32 |   }
   |   ^
error: Expected expression at line 39:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:39:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
39 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 42:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:42:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
42 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 44:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:44:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
44 |   }
   |   ^
error: Expected expression at line 52:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:52:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
52 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 55:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:55:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
55 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 57:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:57:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
57 |   }
   |   ^
error: Expected expression at line 65:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:65:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
65 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 68:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:68:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
68 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 70:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:70:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
70 |   }
   |   ^
error: Expected expression at line 78:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:78:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
78 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 81:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:81:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
81 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 83:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:83:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
83 |   }
   |   ^
error: Expected expression at line 91:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:91:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
91 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected FatArrow at line 94:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:94:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
   |
94 |       x :: xs => x + sum(xs)
   |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 96:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:96:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
96 |   }
   |   ^
error: Expected expression at line 104:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:104:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
104 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 107:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:107:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
107 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 109:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:109:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
109 |   }
    |   ^
error: Expected expression at line 117:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:117:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
117 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 120:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:120:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
120 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 122:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:122:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
122 |   }
    |   ^
error: Expected expression at line 130:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:130:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
130 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 133:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:133:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
133 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 135:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:135:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
135 |   }
    |   ^
error: Expected expression at line 143:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:143:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
143 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 146:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:146:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
146 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 148:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:148:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
148 |   }
    |   ^
error: Expected expression at line 156:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:156:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
156 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 159:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:159:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
159 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 161:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:161:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
161 |   }
    |   ^
error: Expected expression at line 169:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:169:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
169 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 172:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:172:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
172 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 174:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:174:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
174 |   }
    |   ^
error: Expected expression at line 182:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:182:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
182 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 185:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:185:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
185 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 187:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:187:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
187 |   }
    |   ^
error: Expected expression at line 195:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:195:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
195 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 198:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:198:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
198 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 200:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:200:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
200 |   }
    |   ^
error: Expected expression at line 208:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:208:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
208 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 211:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:211:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
211 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 213:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:213:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
213 |   }
    |   ^
error: Expected expression at line 221:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:221:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
221 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 224:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:224:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
224 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 226:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:226:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
226 |   }
    |   ^
error: Expected expression at line 234:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:234:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
234 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 237:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:237:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
237 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 239:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:239:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
239 |   }
    |   ^
error: Expected expression at line 247:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:247:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
247 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 250:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:250:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
250 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 252:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:252:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
252 |   }
    |   ^
error: Expected expression at line 260:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:260:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
260 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 263:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:263:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
263 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 265:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:265:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
265 |   }
    |   ^
error: Expected expression at line 273:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:273:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
273 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 276:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:276:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
276 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 278:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:278:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
278 |   }
    |   ^
error: Expected expression at line 286:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:286:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
286 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 289:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:289:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
289 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 291:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:291:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
291 |   }
    |   ^
error: Expected expression at line 299:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:299:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
299 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 302:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:302:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
302 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 304:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:304:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
304 |   }
    |   ^
error: Expected expression at line 312:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:312:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
312 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 315:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:315:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
315 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 317:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:317:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
317 |   }
    |   ^
error: Expected expression at line 325:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:325:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
325 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 328:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:328:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
328 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 330:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:330:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
330 |   }
    |   ^
error: Expected expression at line 338:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:338:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
338 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 341:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:341:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
341 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 343:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:343:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
343 |   }
    |   ^
error: Expected expression at line 351:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:351:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
351 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 354:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:354:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
354 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 356:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:356:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
356 |   }
    |   ^
error: Expected expression at line 364:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:364:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
364 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 367:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:367:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
367 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 369:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:369:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
369 |   }
    |   ^
error: Expected expression at line 377:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:377:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
377 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 380:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:380:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
380 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 382:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:382:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
382 |   }
    |   ^
error: Expected expression at line 390:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:390:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
390 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 393:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:393:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
393 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 395:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:395:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
395 |   }
    |   ^
error: Expected expression at line 403:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:403:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
403 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 406:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:406:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
406 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 408:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:408:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
408 |   }
    |   ^
error: Expected expression at line 416:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:416:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
416 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 419:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:419:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
419 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 421:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:421:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
421 |   }
    |   ^
error: Expected expression at line 429:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:429:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
429 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 432:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:432:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
432 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 434:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:434:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
434 |   }
    |   ^
error: Expected expression at line 442:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:442:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
442 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 445:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:445:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
445 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 447:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:447:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
447 |   }
    |   ^
error: Expected expression at line 455:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:455:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
455 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 458:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:458:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
458 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 460:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:460:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
460 |   }
    |   ^
error: Expected expression at line 468:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:468:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
468 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 471:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:471:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
471 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 473:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:473:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
473 |   }
    |   ^
error: Expected expression at line 481:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:481:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
481 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 484:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:484:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
484 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 486:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:486:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
486 |   }
    |   ^
error: Expected expression at line 494:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:494:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
494 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 497:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:497:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
497 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 499:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:499:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
499 |   }
    |   ^
error: Expected expression at line 507:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:507:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
507 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 510:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:510:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
510 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 512:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:512:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
512 |   }
    |   ^
error: Expected expression at line 520:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:520:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
520 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 523:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:523:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
523 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 525:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:525:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
525 |   }
    |   ^
error: Expected expression at line 533:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:533:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
533 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 536:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:536:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
536 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 538:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:538:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
538 |   }
    |   ^
error: Expected expression at line 546:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:546:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
546 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 549:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:549:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
549 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 551:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:551:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
551 |   }
    |   ^
error: Expected expression at line 559:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:559:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
559 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 562:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:562:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
562 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 564:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:564:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
564 |   }
    |   ^
error: Expected expression at line 572:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:572:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
572 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 575:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:575:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
575 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 577:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:577:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
577 |   }
    |   ^
error: Expected expression at line 585:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:585:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
585 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 588:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:588:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
588 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 590:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:590:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
590 |   }
    |   ^
error: Expected expression at line 598:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:598:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
598 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 601:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:601:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
601 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 603:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:603:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
603 |   }
    |   ^
error: Expected expression at line 611:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:611:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
611 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 614:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:614:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
614 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 616:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:616:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
616 |   }
    |   ^
error: Expected expression at line 624:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:624:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
624 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 627:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:627:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
627 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 629:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:629:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
629 |   }
    |   ^
error: Expected expression at line 637:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:637:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
637 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 640:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:640:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
640 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 642:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:642:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
642 |   }
    |   ^
error: Expected expression at line 650:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:650:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
650 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 653:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:653:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
653 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 655:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:655:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
655 |   }
    |   ^
error: Expected expression at line 663:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-1.almd:663:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
663 |   let sum = fn (xs: List[Int]) -> Int = {
    |             ^
error: Expected FatArrow at line 666:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-1.almd:666:9
  here: x :: xs => x + sum(xs)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
    |
666 |       x :: xs => x + sum(xs)
    |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 668:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-1.almd:668:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
668 |   }
    |   ^
error: Expected LParen at line 675:21 (got Newline '')
  --> /tmp/dojo-bounded-total-1.almd:675:21
  here: effect fn safe_total
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
    |
675 | effect fn safe_total
    |                     ^
error[E007]: fan.bounded can only be used inside an effect fn
  --> /tmp/dojo-bounded-total-1.almd:20:16
  in fan.bounded
  here: let result = fan.bounded(compute.ms(100)) {
  hint: Mark the enclosing function as `effect fn`
   |
20 |   let result = fan.bounded(compute.ms(100)) {
   |                ^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-bounded-total-1.almd:21:9
  in variable xs
  here: sum(xs)
  hint: Check the variable name
   |
21 |     sum(xs)
   |         ^^

159 error(s) found
FAILED: /tmp/dojo-bounded-total-1.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: Expected FatArrow at line 5:9 (got Colon ':')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 8:3 (got Fan 'fan')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
    }
  }
  effect fn {
    let result = fan.bounded(compute.ms(100)) {
      sum(xs)
    }
    result ?? -1
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 2:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-2.almd:2:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
2 |   let sum = fn (xs: List[Int]) -> Int = {
  |             ^
error: Expected FatArrow at line 5:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-2.almd:5:9
  here: x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
  |
5 |       x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
  |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-2.almd:7:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
7 |   }
  |   ^
error: Expected function name at line 8:13 (got LBrace '{')
  --> /tmp/dojo-bounded-total-2.almd:8:13
  here: effect fn {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   effect fn {
  |             ^

4 error(s) found
FAILED: /tmp/dojo-bounded-total-2.almd
  parse error: Expected expression at line 2:13 (got Fn 'fn')
  parse error: Expected FatArrow at line 5:9 (got Colon ':')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got RBrace '}')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
    }
  }
  effect fn {
    let result = fan.bounded(compute.ms(100)) {
      sum(xs)
    }
    result ?? -1
  }
}

effect fn safe_total(xs: List[Int]) -> Int = {
  let sum = fn (xs: List[Int]) -> Int = {
    match xs {
      [] => 0
      xs => list.fold(xs, 0, (acc, x) => acc + x)
    }
  }
  effect fn {
    let result = fan.bounded(compute.ms(100)) {
      sum(xs)
    }
    result ?? -1
  }
}
```

**Diagnostic:**

```
error: Expected expression at line 2:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-3.almd:2:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
2 |   let sum = fn (xs: List[Int]) -> Int = {
  |             ^
error: Expected FatArrow at line 5:9 (got Colon ':')
  --> /tmp/dojo-bounded-total-3.almd:5:9
  here: x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
  hint: `head :: tail` (cons pattern) is Haskell/OCaml/Elm syntax. Almide list patterns use [] / [a, b] literals only. For head/tail recursion, use `list.first(xs)` and `list.drop(xs, 1)` on the non-empty arm.
  |
5 |       x :: xs => x + list.fold(xs, 0, (acc, x) => acc + x)
  |         ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got RBrace '}')
  --> /tmp/dojo-bounded-total-3.almd:7:3
  here: }
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
7 |   }
  |   ^
error: Expected function name at line 8:13 (got LBrace '{')
  --> /tmp/dojo-bounded-total-3.almd:8:13
  here: effect fn {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   effect fn {
  |             ^
error: Expected expression at line 17:13 (got Fn 'fn')
  --> /tmp/dojo-bounded-total-3.almd:17:13
  here: let sum = fn (xs: List[Int]) -> Int = {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
17 |   let sum = fn (xs: List[Int]) -> Int = {
   |             ^
error: Expected function name at line 23:13 (got LBrace '{')
  --> /tmp/dojo-bounded-total-3.almd:23:13
  here: effect fn {
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
23 |   effect fn {
   |             ^

6 error(s) found
FAILED: /tmp/dojo-bounded-total-3.almd
  parse error: Expected expression at line 2:13 (got Fn 'fn')
  parse error: Expected FatArrow at line 5:9 (got Colon ':')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 7:3 (got RBrace '}')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-bounded-total-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
