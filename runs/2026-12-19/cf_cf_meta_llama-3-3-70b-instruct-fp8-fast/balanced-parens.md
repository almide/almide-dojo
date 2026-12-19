# balanced-parens

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 3
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = 
  let 
    stack = list.new[String]()
    bracket_map = map.from_list([
      (")", "("),
      ("]", "["),
      ("}", "{")
    ])
  in 
    list.fold(
      string.to_list(s),
      true,
      (acc, c) => 
        if list.contains(["(", "[", "{"], c) then 
          list.push(stack, c) |> (x) => true
        else if map.contains(bracket_map, c) then 
          if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then 
            false
          else 
            list.drop_end(stack, 1) |> (x) => true
        else 
          acc
    )
```

**Diagnostic:**

```
error: Expected identifier at line 2:7 (got Newline '')
  --> /tmp/dojo-balanced-parens-0.almd:2:7
  here: let
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
2 |   let
  |      ^
error: Expected expression at line 9:3 (got In 'in')
  --> /tmp/dojo-balanced-parens-0.almd:9:3
  here: in
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
9 |   in
  |   ^
error: '||' is not valid in Almide
  --> /tmp/dojo-balanced-parens-0.almd:17:35
  in operator
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                                   ^^
error[E003]: cannot assign to undefined binding 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:3:21
  in stack = ...
  here: stack = list.new[String]()
  hint: No `let`/`var` named 'stack' is in scope to assign to. Declare it first: `var stack = ...`
  |
3 |     stack = list.new[String]()
  |                     ^
error[E003]: cannot assign to undefined binding 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:7:13
  in bracket_map = ...
  here: ("}", "{")
  hint: No `let`/`var` named 'bracket_map' is in scope to assign to. Declare it first: `var bracket_map = ...`
  |
7 |       ("}", "{")
  |             ^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:15:21
  in variable stack
  here: list.push(stack, c) |> (x) => true
  hint: Check the variable name
   |
15 |           list.push(stack, c) |> (x) => true
   |                     ^^^^^
error[E032]: cannot pass immutable binding 'stack' to `mut` parameter of list.push()
  --> /tmp/dojo-balanced-parens-0.almd:15:28
  in call to list.push()
  here: list.push(stack, c) |> (x) => true
  hint: Declare 'stack' with `var` instead of `let` to allow mutation (a helper that writes its caller's value takes it as a `mut` parameter instead)
   |
15 |           list.push(stack, c) |> (x) => true
   |                            ^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:16:30
  in variable bracket_map
  here: else if map.contains(bracket_map, c) then
  hint: Check the variable name
   |
16 |         else if map.contains(bracket_map, c) then
   |                              ^^^^^^^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:17:28
  in variable stack
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Check the variable name
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                            ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:17:48
  in variable stack
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Check the variable name
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                                                ^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:17:66
  in variable bracket_map
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Check the variable name
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                                                                  ^^^^^^^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:20:27
  in variable stack
  here: list.drop_end(stack, 1) |> (x) => true
  hint: Check the variable name
   |
20 |             list.drop_end(stack, 1) |> (x) => true
   |                           ^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?8])
  --> /tmp/dojo-balanced-parens-0.almd:17:38
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                                      ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?8])
  --> /tmp/dojo-balanced-parens-0.almd:17:58
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
17 |           if list.is_empty(stack) || list.last(stack) != map.get(bracket_map, c) then
   |                                                          ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?10])
  --> /tmp/dojo-balanced-parens-0.almd:20:13
  in this expression with an unconstrained type
  here: list.drop_end(stack, 1) |> (x) => true
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |             list.drop_end(stack, 1) |> (x) => true
   |             ^^^^^^^^^^^^^^^^^^^^^^^

15 error(s) found
FAILED: /tmp/dojo-balanced-parens-0.almd
  parse error: Expected identifier at line 2:7 (got Newline '')
  parse error: Expected expression at line 9:3 (got In 'in')
  parse error: '||' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = 
  let 
    bracket_map = map.from_list([
      (")", "("),
      ("]", "["),
      ("}", "{")
    ])
  in 
    list.fold(
      string.to_list(s),
      list.new[String](),
      (acc, c) => 
        if list.contains(["(", "[", "{"], c) then 
          acc + [c]
        else if map.contains(bracket_map, c) then 
          if list.is_empty(acc) or list.last(acc) != map.get(bracket_map, c) then 
            list.new[String]()
          else 
            list.drop_end(acc, 1)
        else 
          acc
    ) |> list.is_empty
```

**Diagnostic:**

```
error: Expected identifier at line 2:7 (got Newline '')
  --> /tmp/dojo-balanced-parens-1.almd:2:7
  here: let
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
2 |   let
  |      ^
error: Expected expression at line 8:3 (got In 'in')
  --> /tmp/dojo-balanced-parens-1.almd:8:3
  here: in
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
8 |   in
  |   ^
error[E003]: cannot assign to undefined binding 'bracket_map'
  --> /tmp/dojo-balanced-parens-1.almd:6:13
  in bracket_map = ...
  here: ("}", "{")
  hint: No `let`/`var` named 'bracket_map' is in scope to assign to. Declare it first: `var bracket_map = ...`
  |
6 |       ("}", "{")
  |             ^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-1.almd:15:30
  in variable bracket_map
  here: else if map.contains(bracket_map, c) then
  hint: Check the variable name
   |
15 |         else if map.contains(bracket_map, c) then
   |                              ^^^^^^^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-1.almd:16:62
  in variable bracket_map
  here: if list.is_empty(acc) or list.last(acc) != map.get(bracket_map, c) then
  hint: Check the variable name
   |
16 |           if list.is_empty(acc) or list.last(acc) != map.get(bracket_map, c) then
   |                                                              ^^^^^^^^^^^

5 error(s) found
FAILED: /tmp/dojo-balanced-parens-1.almd
  parse error: Expected identifier at line 2:7 (got Newline '')
  parse error: Expected expression at line 8:3 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = 
  let bracket_map = map.from_list([
    (")", "("),
    ("]", "["),
    ("}", "{")
  ])
  in list.fold(
    string.to_list(s),
    list.new[String](),
    (acc, c) => 
      if list.contains(["(", "[", "{"], c) then 
        acc + [c]
      else if map.contains(bracket_map, c) then 
        if list.is_empty(acc) or list.last(acc) ?? "" != map.get(bracket_map, c) ?? "" then 
          list.new[String]()
        else 
          list.drop_end(acc, 1)
      else 
        acc
  ) |> list.is_empty
```

**Diagnostic:**

```
FAILED: /tmp/dojo-balanced-parens-2.almd
  test: unbalanced cross
  at:   /tmp/dojo-balanced-parens-2.almd:27
  expected: false
  found:    true
  test: unbalanced close
  at:   /tmp/dojo-balanced-parens-2.almd:29
  expected: false
  found:    true
  test: unbalanced extra close
  at:   /tmp/dojo-balanced-parens-2.almd:30
  expected: false
  found:    true
  test: unbalanced mismatch
  at:   /tmp/dojo-balanced-parens-2.almd:31
  expected: false
  found:    true

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (PASS)

```almide
fn is_balanced(s: String) -> Bool = 
  let bracket_map = map.from_list([
    (")", "("),
    ("]", "["),
    ("}", "{")
  ])
  in list.is_empty(list.fold(
    string.to_list(s),
    list.new[String](),
    (acc, c) => 
      if list.contains(["(", "[", "{"], c) then 
        acc + [c]
      else if map.contains(bracket_map, c) then 
        if list.is_empty(acc) or list.last(acc) ?? "" != map.get(bracket_map, c) ?? "" then 
          list.new[String]() + ["error"]
        else 
          list.drop_end(acc, 1)
      else 
        acc
  ))
```
