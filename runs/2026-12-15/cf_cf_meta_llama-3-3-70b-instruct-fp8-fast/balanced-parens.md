# balanced-parens

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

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
    pairs = list.map(string.to_list(s), (x) => 
      match x {
        "(" => some("(")
        ")" => some(")")
        "[" => some("[")
        "]" => some("]")
        "{" => some("{")
        "}" => some("}")
        _ => none
      }
    )
    _ = list.for_each(pairs, (x) => 
      match x {
        some("(") => stack = list.push(stack, "(")
        some("[") => stack = list.push(stack, "[")
        some("{") => stack = list.push(stack, "{")
        some(")") => 
          if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
            false
          else
            stack = list.drop_end(stack, 1)
        some("]") => 
          if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
            false
          else
            stack = list.drop_end(stack, 1)
        some("}") => 
          if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
            false
          else
            stack = list.drop_end(stack, 1)
        none => ()
      }
    )
  in
  list.is_empty(stack)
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
error: Assignments return Unit and can't appear here
  --> /tmp/dojo-balanced-parens-0.almd:20:7
  in assignment-in-expr
  here: _ = list.for_each(pairs, (x) =>
  hint: Almide assignment `x = 5` is a statement, not an expression. Use separate statements: `x = 5; let r = x` — or pick the value directly: `let r = 5`.
   |
20 |     _ = list.for_each(pairs, (x) =>
   |       ^
error: Expected pattern at line 22:28 (got Eq '=')
  --> /tmp/dojo-balanced-parens-0.almd:22:28
  here: some("(") => stack = list.push(stack, "(")
  hint: assignment is a statement, not an expression — a match arm that assigns needs a block body:
    ok(_) => { c = c + 1 }
   |
22 |         some("(") => stack = list.push(stack, "(")
   |                            ^
error: '||' is not valid in Almide
  --> /tmp/dojo-balanced-parens-0.almd:26:35
  in operator
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                                   ^^
error: Expected expression at line 30:19 (got FatArrow '=>')
  --> /tmp/dojo-balanced-parens-0.almd:30:19
  here: some("]") =>
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
30 |         some("]") =>
   |                   ^
error: '||' is not valid in Almide
  --> /tmp/dojo-balanced-parens-0.almd:31:35
  in operator
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                                   ^^
error: Expected expression at line 35:19 (got FatArrow '=>')
  --> /tmp/dojo-balanced-parens-0.almd:35:19
  here: some("}") =>
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
35 |         some("}") =>
   |                   ^
error: '||' is not valid in Almide
  --> /tmp/dojo-balanced-parens-0.almd:36:35
  in operator
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Use 'or' for logical OR. Example: if a or b then ...
  try:
      a or b
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                                   ^^
error: Expected expression at line 40:14 (got FatArrow '=>')
  --> /tmp/dojo-balanced-parens-0.almd:40:14
  here: none => ()
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
40 |         none => ()
   |              ^
error: this indented line is not part of `fn is_balanced`: a body without braces is a single expression
  --> /tmp/dojo-balanced-parens-0.almd:41:7
  in fn body
  here: }
  hint: `fn is_balanced` ends after its first expression (line 40), so line 41 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn is_balanced(s: String) -> Bool = {
        let
          stack = list.new[String]()
          bracket_map = map.from_list([
            (")", "("),
            ("]", "["),
            ("}", "{")
          ])
          pairs = list.map(string.to_list(s), (x) =>
            match x {
              "(" => some("(")
              ")" => some(")")
              "[" => some("[")
              "]" => some("]")
              "{" => some("{")
              "}" => some("}")
              _ => none
            }
          )
          _ = list.for_each(pairs, (x) =>
            match x {
              some("(") => stack = list.push(stack, "(")
              some("[") => stack = list.push(stack, "[")
              some("{") => stack = list.push(stack, "{")
              some(")") =>
                if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
                  false
                else
                  stack = list.drop_end(stack, 1)
              some("]") =>
                if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
                  false
                else
                  stack = list.drop_end(stack, 1)
              some("}") =>
                if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
                  false
                else
                  stack = list.drop_end(stack, 1)
              none => ()
            }
          )
        in
        list.is_empty(stack)
      }
   |
 1 | fn is_balanced(s: String) -> Bool =
   | ------------- declared here
...
41 |       }
   |       ^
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
error[E003]: cannot assign to undefined binding 'pairs'
  --> /tmp/dojo-balanced-parens-0.almd:17:14
  in pairs = ...
  here: _ => none
  hint: No `let`/`var` named 'pairs' is in scope to assign to. Declare it first: `var pairs = ...`
   |
17 |         _ => none
   |              ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:26:28
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                            ^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:26:46
  in variable bracket_map
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                                              ^^^^^^^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:26:77
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                                                                             ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:29:35
  in variable stack
  here: stack = list.drop_end(stack, 1)
  hint: Check the variable name
   |
29 |             stack = list.drop_end(stack, 1)
   |                                   ^^^^^
error[E003]: cannot assign to undefined binding 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:29:42
  in stack = ...
  here: stack = list.drop_end(stack, 1)
  hint: No `let`/`var` named 'stack' is in scope to assign to. Declare it first: `var stack = ...`
   |
29 |             stack = list.drop_end(stack, 1)
   |                                          ^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:31:28
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                            ^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:31:46
  in variable bracket_map
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                                              ^^^^^^^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:31:77
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                                                                             ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:34:35
  in variable stack
  here: stack = list.drop_end(stack, 1)
  hint: Check the variable name
   |
34 |             stack = list.drop_end(stack, 1)
   |                                   ^^^^^
error[E003]: cannot assign to undefined binding 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:34:42
  in stack = ...
  here: stack = list.drop_end(stack, 1)
  hint: No `let`/`var` named 'stack' is in scope to assign to. Declare it first: `var stack = ...`
   |
34 |             stack = list.drop_end(stack, 1)
   |                                          ^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:36:28
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                            ^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-0.almd:36:46
  in variable bracket_map
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                                              ^^^^^^^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:36:77
  in variable stack
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                                                                             ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:39:35
  in variable stack
  here: stack = list.drop_end(stack, 1)
  hint: Check the variable name
   |
39 |             stack = list.drop_end(stack, 1)
   |                                   ^^^^^
error[E003]: cannot assign to undefined binding 'stack'
  --> /tmp/dojo-balanced-parens-0.almd:39:42
  in stack = ...
  here: stack = list.drop_end(stack, 1)
  hint: No `let`/`var` named 'stack' is in scope to assign to. Declare it first: `var stack = ...`
   |
39 |             stack = list.drop_end(stack, 1)
   |                                          ^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-0.almd:29:13
  in if branches
  here: stack = list.drop_end(stack, 1)
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
29 |             stack = list.drop_end(stack, 1)
   |             ^^^^^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-0.almd:34:13
  in if branches
  here: stack = list.drop_end(stack, 1)
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
34 |             stack = list.drop_end(stack, 1)
   |             ^^^^^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-0.almd:39:13
  in if branches
  here: stack = list.drop_end(stack, 1)
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
39 |             stack = list.drop_end(stack, 1)
   |             ^^^^^
error[E001]: type mismatch in fn 'is_balanced': expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-0.almd:40:9
  in fn 'is_balanced'
  here: none => ()
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to Bool:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type Bool
   |
40 |         none => ()
   |         ^^^^
error[E025]: cannot infer a concrete type for this expression (type ?3)
  --> /tmp/dojo-balanced-parens-0.almd:20:5
  in this expression with an unconstrained type
  here: _ = list.for_each(pairs, (x) =>
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Int = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
20 |     _ = list.for_each(pairs, (x) =>
   |     ^
error[E025]: cannot infer a concrete type for this expression (type Option[?5])
  --> /tmp/dojo-balanced-parens-0.almd:26:38
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?5])
  --> /tmp/dojo-balanced-parens-0.almd:26:67
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
26 |           if list.is_empty(stack) || map.get(bracket_map, ")") != list.last(stack) then
   |                                                                   ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?7])
  --> /tmp/dojo-balanced-parens-0.almd:29:21
  in this expression with an unconstrained type
  here: stack = list.drop_end(stack, 1)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
29 |             stack = list.drop_end(stack, 1)
   |                     ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?9])
  --> /tmp/dojo-balanced-parens-0.almd:31:38
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?9])
  --> /tmp/dojo-balanced-parens-0.almd:31:67
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
31 |           if list.is_empty(stack) || map.get(bracket_map, "]") != list.last(stack) then
   |                                                                   ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?11])
  --> /tmp/dojo-balanced-parens-0.almd:34:21
  in this expression with an unconstrained type
  here: stack = list.drop_end(stack, 1)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
34 |             stack = list.drop_end(stack, 1)
   |                     ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?13])
  --> /tmp/dojo-balanced-parens-0.almd:36:38
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?13])
  --> /tmp/dojo-balanced-parens-0.almd:36:67
  in this expression with an unconstrained type
  here: if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
36 |           if list.is_empty(stack) || map.get(bracket_map, "}") != list.last(stack) then
   |                                                                   ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?15])
  --> /tmp/dojo-balanced-parens-0.almd:39:21
  in this expression with an unconstrained type
  here: stack = list.drop_end(stack, 1)
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
39 |             stack = list.drop_end(stack, 1)
   |                     ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type Option[?16])
  --> /tmp/dojo-balanced-parens-0.almd:40:9
  in this expression with an unconstrained type
  here: none => ()
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: Option[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
40 |         none => ()
   |         ^^^^

43 error(s) found
FAILED: /tmp/dojo-balanced-parens-0.almd
  parse error: Expected identifier at line 2:7 (got Newline '')
  parse error: Assignments return Unit and can't appear here
  parse error: Expected pattern at line 22:28 (got Eq '=')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = {
  let stack = list.new[String]()
  let bracket_map = map.from_list([
    (")", "("),
    ("]", "["),
    ("}", "{")
  ])
  let pairs = list.map(string.to_list(s), (x) => 
    match x {
      "(" => some("(")
      ")" => some(")")
      "[" => some("[")
      "]" => some("]")
      "{" => some("{")
      "}" => some("}")
      _ => none
    }
  )
  let _ = list.for_each(pairs, (x) => 
    match x {
      some("(") => { stack = list.push(stack, "(") }
      some("[") => { stack = list.push(stack, "[") }
      some("{") => { stack = list.push(stack, "{") }
      some(")") => 
        if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
          false
        else
          { stack = list.drop_end(stack, 1) }
      some("]") => 
        if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
          false
        else
          { stack = list.drop_end(stack, 1) }
      some("}") => 
        if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
          false
        else
          { stack = list.drop_end(stack, 1) }
      none => ()
    }
  )
  in
  list.is_empty(stack)
}
```

**Diagnostic:**

```
error[E032]: cannot pass immutable binding 'stack' to `mut` parameter of list.push()
  --> /tmp/dojo-balanced-parens-1.almd:21:47
  in call to list.push()
  here: some("(") => { stack = list.push(stack, "(") }
  hint: Declare 'stack' with `var` instead of `let` to allow mutation (a helper that writes its caller's value takes it as a `mut` parameter instead)
   |
21 |       some("(") => { stack = list.push(stack, "(") }
   |                                               ^^^
error[E001]: cannot assign a Unit value to 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:21:47
  in stack = ...
  here: some("(") => { stack = list.push(stack, "(") }
  hint: the right-hand side returns Unit (an in-place mutator). Call it as a statement instead of assigning its result, or rebuild 'stack' with a value-returning expression like `stack = stack + [<item>]`
  try:
      // the mutator already updates 'stack' in place — drop the `stack =` and call it as a statement:
      <mutator>(stack, ...)
      // or rebuild a fresh value:
      stack = stack + [<item>]
   |
21 |       some("(") => { stack = list.push(stack, "(") }
   |                                               ^^^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:21:47
  in stack = ...
  here: some("(") => { stack = list.push(stack, "(") }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
21 |       some("(") => { stack = list.push(stack, "(") }
   |                                               ^^^
error[E032]: cannot pass immutable binding 'stack' to `mut` parameter of list.push()
  --> /tmp/dojo-balanced-parens-1.almd:22:47
  in call to list.push()
  here: some("[") => { stack = list.push(stack, "[") }
  hint: Declare 'stack' with `var` instead of `let` to allow mutation (a helper that writes its caller's value takes it as a `mut` parameter instead)
   |
22 |       some("[") => { stack = list.push(stack, "[") }
   |                                               ^^^
error[E001]: cannot assign a Unit value to 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:22:47
  in stack = ...
  here: some("[") => { stack = list.push(stack, "[") }
  hint: the right-hand side returns Unit (an in-place mutator). Call it as a statement instead of assigning its result, or rebuild 'stack' with a value-returning expression like `stack = stack + [<item>]`
  try:
      // the mutator already updates 'stack' in place — drop the `stack =` and call it as a statement:
      <mutator>(stack, ...)
      // or rebuild a fresh value:
      stack = stack + [<item>]
   |
22 |       some("[") => { stack = list.push(stack, "[") }
   |                                               ^^^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:22:47
  in stack = ...
  here: some("[") => { stack = list.push(stack, "[") }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
22 |       some("[") => { stack = list.push(stack, "[") }
   |                                               ^^^
error[E032]: cannot pass immutable binding 'stack' to `mut` parameter of list.push()
  --> /tmp/dojo-balanced-parens-1.almd:23:47
  in call to list.push()
  here: some("{") => { stack = list.push(stack, "{") }
  hint: Declare 'stack' with `var` instead of `let` to allow mutation (a helper that writes its caller's value takes it as a `mut` parameter instead)
   |
23 |       some("{") => { stack = list.push(stack, "{") }
   |                                               ^^^
error[E001]: cannot assign a Unit value to 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:23:47
  in stack = ...
  here: some("{") => { stack = list.push(stack, "{") }
  hint: the right-hand side returns Unit (an in-place mutator). Call it as a statement instead of assigning its result, or rebuild 'stack' with a value-returning expression like `stack = stack + [<item>]`
  try:
      // the mutator already updates 'stack' in place — drop the `stack =` and call it as a statement:
      <mutator>(stack, ...)
      // or rebuild a fresh value:
      stack = stack + [<item>]
   |
23 |       some("{") => { stack = list.push(stack, "{") }
   |                                               ^^^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:23:47
  in stack = ...
  here: some("{") => { stack = list.push(stack, "{") }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
23 |       some("{") => { stack = list.push(stack, "{") }
   |                                               ^^^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:28:42
  in stack = ...
  here: { stack = list.drop_end(stack, 1) }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
28 |           { stack = list.drop_end(stack, 1) }
   |                                          ^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:33:42
  in stack = ...
  here: { stack = list.drop_end(stack, 1) }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
33 |           { stack = list.drop_end(stack, 1) }
   |                                          ^
error[E009]: cannot reassign immutable binding 'stack'
  --> /tmp/dojo-balanced-parens-1.almd:38:42
  in stack = ...
  here: { stack = list.drop_end(stack, 1) }
  hint: Use 'var stack = ...' instead of 'let stack = ...' to declare a mutable variable
  try:
      // let stack = ...  →  var stack = ...
      var stack = <initial value>
   |
 2 |   let stack = list.new[String]()
   |   --------------------- 'stack' declared here
...
38 |           { stack = list.drop_end(stack, 1) }
   |                                          ^
error[E002]: undefined function 'list.for_each'
  --> /tmp/dojo-balanced-parens-1.almd:19:11
  in call to list.for_each()
  here: let _ = list.for_each(pairs, (x) =>
  hint: No function 'for_each' in module 'list'. See docs/CHEATSHEET.md for available functions
   |
19 |   let _ = list.for_each(pairs, (x) =>
   |           ^^^^^^^^^^^^^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-1.almd:28:11
  in if branches
  here: { stack = list.drop_end(stack, 1) }
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
28 |           { stack = list.drop_end(stack, 1) }
   |           ^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-1.almd:33:11
  in if branches
  here: { stack = list.drop_end(stack, 1) }
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
33 |           { stack = list.drop_end(stack, 1) }
   |           ^
error[E001]: type mismatch in if branches: expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-1.almd:38:11
  in if branches
  here: { stack = list.drop_end(stack, 1) }
  hint: Both branches of `if/then/else` must have the same type
  try:
      // the else-arm is `stack = ...` (assignment, returns Unit).
      // if/else is an *expression*: both arms must produce Bool.
      // Rewrite as a rebinding of `stack`:
      //
      //   let new_stack = if cond then <new-value-for-stack> else stack
      //
      // Or, if stack is a loop-like accumulator, use recursion instead of mutation.
   |
38 |           { stack = list.drop_end(stack, 1) }
   |           ^
error[E001]: type mismatch in match arm: expected Unit but got Bool — the first arm at line 21 fixed the type to Unit
  --> /tmp/dojo-balanced-parens-1.almd:25:9
  in match arm
  here: if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
  try:
      // a match arm is a statement (returns Unit). Each arm must produce Bool.
      //   match expr {
      //     PatA => value_a,   // <-- must be Bool
      //     PatB => value_b,
      //   }
   |
25 |         if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
   |         ^^
error[E001]: type mismatch in match arm: expected Unit but got Bool — the first arm at line 21 fixed the type to Unit
  --> /tmp/dojo-balanced-parens-1.almd:30:9
  in match arm
  here: if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
  try:
      // a match arm is a statement (returns Unit). Each arm must produce Bool.
      //   match expr {
      //     PatA => value_a,   // <-- must be Bool
      //     PatB => value_b,
      //   }
   |
30 |         if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
   |         ^^
error[E001]: type mismatch in match arm: expected Unit but got Bool — the first arm at line 21 fixed the type to Unit
  --> /tmp/dojo-balanced-parens-1.almd:35:9
  in match arm
  here: if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
  try:
      // a match arm is a statement (returns Unit). Each arm must produce Bool.
      //   match expr {
      //     PatA => value_a,   // <-- must be Bool
      //     PatB => value_b,
      //   }
   |
35 |         if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
   |         ^^

19 error(s) found
FAILED: /tmp/dojo-balanced-parens-1.almd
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
  let pairs = list.map(string.to_list(s), (x) => 
    match x {
      "(" => some("(")
      ")" => some(")")
      "[" => some("[")
      "]" => some("]")
      "{" => some("{")
      "}" => some("}")
      _ => none
    }
  )
  let rec loop(stack: List[String], xs: List[Option[String]]) -> Bool = 
    match xs {
      none => list.is_empty(stack)
      some(x) => 
        match x {
          "(" => loop(stack + ["("], list.drop(xs, 1))
          "[" => loop(stack + ["["], list.drop(xs, 1))
          "{" => loop(stack + ["{"], list.drop(xs, 1))
          ")" => 
            if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          "]" => 
            if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          "}" => 
            if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          none => loop(stack, list.drop(xs, 1))
        }
    }
  in
  loop(list.new[String](), pairs)
```

**Diagnostic:**

```
error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  --> /tmp/dojo-balanced-parens-2.almd:18:7
  in let rec
  here: let rec loop(stack: List[String], xs: List[Option[String]]) -> Bool =
  hint: Define recursive functions at top level: `fn name(args) -> ReturnType = body`. Almide has no `let rec` — call the fn directly, including from its own body.
  try:
      fn fact(n: Int) -> Int =
          if n == 0 then 1 else n * fact(n - 1)
   |
18 |   let rec loop(stack: List[String], xs: List[Option[String]]) -> Bool =
   |       ^^^
error: Expected expression at line 44:3 (got In 'in')
  --> /tmp/dojo-balanced-parens-2.almd:44:3
  here: in
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
44 |   in
   |   ^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:19:11
  in variable xs
  here: match xs {
  hint: Did you mean `s`?
  try:
      s
   |
19 |     match xs {
   |           ^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:20:29
  in variable stack
  here: none => list.is_empty(stack)
  hint: Check the variable name
   |
20 |       none => list.is_empty(stack)
   |                             ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:23:23
  in variable stack
  here: "(" => loop(stack + ["("], list.drop(xs, 1))
  hint: Check the variable name
   |
23 |           "(" => loop(stack + ["("], list.drop(xs, 1))
   |                       ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:23:48
  in variable xs
  here: "(" => loop(stack + ["("], list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
23 |           "(" => loop(stack + ["("], list.drop(xs, 1))
   |                                                ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:23:18
  in call to loop()
  here: "(" => loop(stack + ["("], list.drop(xs, 1))
  hint: Check the function name
   |
23 |           "(" => loop(stack + ["("], list.drop(xs, 1))
   |                  ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:24:23
  in variable stack
  here: "[" => loop(stack + ["["], list.drop(xs, 1))
  hint: Check the variable name
   |
24 |           "[" => loop(stack + ["["], list.drop(xs, 1))
   |                       ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:24:48
  in variable xs
  here: "[" => loop(stack + ["["], list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
24 |           "[" => loop(stack + ["["], list.drop(xs, 1))
   |                                                ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:24:18
  in call to loop()
  here: "[" => loop(stack + ["["], list.drop(xs, 1))
  hint: Check the function name
   |
24 |           "[" => loop(stack + ["["], list.drop(xs, 1))
   |                  ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:25:23
  in variable stack
  here: "{" => loop(stack + ["{"], list.drop(xs, 1))
  hint: Check the variable name
   |
25 |           "{" => loop(stack + ["{"], list.drop(xs, 1))
   |                       ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:25:48
  in variable xs
  here: "{" => loop(stack + ["{"], list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
25 |           "{" => loop(stack + ["{"], list.drop(xs, 1))
   |                                                ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:25:18
  in call to loop()
  here: "{" => loop(stack + ["{"], list.drop(xs, 1))
  hint: Check the function name
   |
25 |           "{" => loop(stack + ["{"], list.drop(xs, 1))
   |                  ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:27:30
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
27 |             if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
   |                              ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:27:79
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
27 |             if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
   |                                                                               ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:30:34
  in variable stack
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the variable name
   |
30 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                  ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:30:55
  in variable xs
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
30 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                                       ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:30:15
  in call to loop()
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the function name
   |
30 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |               ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:32:30
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
32 |             if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
   |                              ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:32:79
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
32 |             if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
   |                                                                               ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:35:34
  in variable stack
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the variable name
   |
35 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                  ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:35:55
  in variable xs
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
35 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                                       ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:35:15
  in call to loop()
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the function name
   |
35 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |               ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:37:30
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
37 |             if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
   |                              ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:37:79
  in variable stack
  here: if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
37 |             if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
   |                                                                               ^^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:40:34
  in variable stack
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the variable name
   |
40 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                  ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:40:55
  in variable xs
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
40 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                                       ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:40:15
  in call to loop()
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Check the function name
   |
40 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |               ^^^^
error[E003]: undefined variable 'stack'
  --> /tmp/dojo-balanced-parens-2.almd:41:24
  in variable stack
  here: none => loop(stack, list.drop(xs, 1))
  hint: Check the variable name
   |
41 |           none => loop(stack, list.drop(xs, 1))
   |                        ^^^^^
error[E003]: undefined variable 'xs'
  --> /tmp/dojo-balanced-parens-2.almd:41:41
  in variable xs
  here: none => loop(stack, list.drop(xs, 1))
  hint: Did you mean `s`?
  try:
      s
   |
41 |           none => loop(stack, list.drop(xs, 1))
   |                                         ^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:41:19
  in call to loop()
  here: none => loop(stack, list.drop(xs, 1))
  hint: Check the function name
   |
41 |           none => loop(stack, list.drop(xs, 1))
   |                   ^^^^
error[E002]: undefined function 'loop'
  --> /tmp/dojo-balanced-parens-2.almd:45:3
  in call to loop()
  here: loop(list.new[String](), pairs)
  hint: Check the function name
   |
45 |   loop(list.new[String](), pairs)
   |   ^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?4])
  --> /tmp/dojo-balanced-parens-2.almd:23:38
  in this expression with an unconstrained type
  here: "(" => loop(stack + ["("], list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
23 |           "(" => loop(stack + ["("], list.drop(xs, 1))
   |                                      ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?5])
  --> /tmp/dojo-balanced-parens-2.almd:24:38
  in this expression with an unconstrained type
  here: "[" => loop(stack + ["["], list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
24 |           "[" => loop(stack + ["["], list.drop(xs, 1))
   |                                      ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?6])
  --> /tmp/dojo-balanced-parens-2.almd:25:38
  in this expression with an unconstrained type
  here: "{" => loop(stack + ["{"], list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
25 |           "{" => loop(stack + ["{"], list.drop(xs, 1))
   |                                      ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?9])
  --> /tmp/dojo-balanced-parens-2.almd:30:20
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
30 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                    ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?10])
  --> /tmp/dojo-balanced-parens-2.almd:30:45
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
30 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                             ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?13])
  --> /tmp/dojo-balanced-parens-2.almd:35:20
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
35 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                    ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?14])
  --> /tmp/dojo-balanced-parens-2.almd:35:45
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
35 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                             ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?17])
  --> /tmp/dojo-balanced-parens-2.almd:40:20
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
40 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                    ^^^^^^^^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?18])
  --> /tmp/dojo-balanced-parens-2.almd:40:45
  in this expression with an unconstrained type
  here: loop(list.drop_end(stack, 1), list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
40 |               loop(list.drop_end(stack, 1), list.drop(xs, 1))
   |                                             ^^^^^^^^^^^^^^^^
error[E025]: cannot infer a concrete type for this expression (type List[?19])
  --> /tmp/dojo-balanced-parens-2.almd:41:31
  in this expression with an unconstrained type
  here: none => loop(stack, list.drop(xs, 1))
  hint: Bind the expression to an explicitly-typed `let`, e.g. `let r: List[Int] = ...`, so the unconstrained slot is pinned. An unconstrained type slot cannot be inferred and is never silently defaulted (Almide follows Rust/Swift; cf. Rust E0282).
   |
41 |           none => loop(stack, list.drop(xs, 1))
   |                               ^^^^^^^^^^^^^^^^

42 error(s) found
FAILED: /tmp/dojo-balanced-parens-2.almd
  parse error: `let rec` is OCaml/SML syntax; Almide functions are recursive by default
  parse error: Expected expression at line 44:3 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = 
  let bracket_map = map.from_list([
    (")", "("),
    ("]", "["),
    ("}", "{")
  ])
  let pairs = list.map(string.to_list(s), (x) => 
    match x {
      "(" => some("(")
      ")" => some(")")
      "[" => some("[")
      "]" => some("]")
      "{" => some("{")
      "}" => some("}")
      _ => none
    }
  )
  fn loop(stack: List[String], xs: List[Option[String]]) -> Bool = 
    match xs {
      none => list.is_empty(stack)
      some(x) => 
        match x {
          some("(") => loop(stack + ["("], list.drop(xs, 1))
          some("[") => loop(stack + ["["], list.drop(xs, 1))
          some("{") => loop(stack + ["{"], list.drop(xs, 1))
          some(")") => 
            if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          some("]") => 
            if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          some("}") => 
            if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
              false
            else
              loop(list.drop_end(stack, 1), list.drop(xs, 1))
          none => loop(stack, list.drop(xs, 1))
        }
    }
  in
  loop(list.new[String](), pairs)
```

**Diagnostic:**

```
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 44:3 (got In 'in')
  --> /tmp/dojo-balanced-parens-3.almd:44:3
  here: in
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
44 |   in
   |   ^
error: pattern `none` cannot match List[Option[String]] — the subject is not an Option
  --> /tmp/dojo-balanced-parens-3.almd:19:11
  in match pattern
  here: match xs {
  hint: the value is already a plain List[Option[String]]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
19 |     match xs {
   |           ^^
error: pattern `some(..)` cannot match List[Option[String]] — the subject is not an Option
  --> /tmp/dojo-balanced-parens-3.almd:20:29
  in match pattern
  here: none => list.is_empty(stack)
  hint: the value is already a plain List[Option[String]]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
20 |       none => list.is_empty(stack)
   |                             ^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-3.almd:27:48
  in variable bracket_map
  here: if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
  hint: Check the variable name
   |
27 |             if list.is_empty(stack) or map.get(bracket_map, ")") != list.last(stack) then
   |                                                ^^^^^^^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-3.almd:32:48
  in variable bracket_map
  here: if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
  hint: Check the variable name
   |
32 |             if list.is_empty(stack) or map.get(bracket_map, "]") != list.last(stack) then
   |                                                ^^^^^^^^^^^
error[E003]: undefined variable 'bracket_map'
  --> /tmp/dojo-balanced-parens-3.almd:37:48
  in variable bracket_map
  here: if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
  hint: Check the variable name
   |
37 |             if list.is_empty(stack) or map.get(bracket_map, "}") != list.last(stack) then
   |                                                ^^^^^^^^^^^
error[E001]: type mismatch in fn 'is_balanced': expected Bool but got Unit
  --> /tmp/dojo-balanced-parens-3.almd:15:12
  in fn 'is_balanced'
  here: _ => none
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with `let pairs = ...` (a statement, returns Unit).
      // Add `pairs` as the trailing expression so the fn returns Bool:
      //
      //   let pairs = <computation>
      //   pairs                         // <-- add this line
      //
      // Or inline the computation as the tail expression directly.
   |
15 |       _ => none
   |            ^^^^

7 error(s) found
FAILED: /tmp/dojo-balanced-parens-3.almd
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 44:3 (got In 'in')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
