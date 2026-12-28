# balanced-parens

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = 
  let stack = list.new[String]()
  for c in string.to_list(s) do
    match c {
      '(' => list.push(stack, ")")
      '[' => list.push(stack, "]")
      '{' => list.push(stack, "}")
      ')' => if list.is_empty(stack) then false else list.pop(stack) == ")"
      ']' => if list.is_empty(stack) then false else list.pop(stack) == "]"
      '}' => if list.is_empty(stack) then false else list.pop(stack) == "}"
      _ => ()
    }
  }
  list.is_empty(stack)
```

**Diagnostic:**

```
error: Expected LBrace at line 3:30 (got Ident 'do')
  --> /tmp/dojo-balanced-parens-0.almd:3:30
  here: for c in string.to_list(s) do
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   for c in string.to_list(s) do
  |                              ^
error: this indented line is not part of `fn is_balanced`: a body without braces is a single expression
  --> /tmp/dojo-balanced-parens-0.almd:13:3
  in fn body
  here: }
  hint: `fn is_balanced` ends after its first expression (line 12), so line 13 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      fn is_balanced(s: String) -> Bool = {
        let stack = list.new[String]()
        for c in string.to_list(s) do
          match c {
            '(' => list.push(stack, ")")
            '[' => list.push(stack, "]")
            '{' => list.push(stack, "}")
            ')' => if list.is_empty(stack) then false else list.pop(stack) == ")"
            ']' => if list.is_empty(stack) then false else list.pop(stack) == "]"
            '}' => if list.is_empty(stack) then false else list.pop(stack) == "}"
            _ => ()
          }
        }
        list.is_empty(stack)
      }
   |
 1 | fn is_balanced(s: String) -> Bool =
   | ------------- declared here
...
13 |   }
   |   ^

2 error(s) found
FAILED: /tmp/dojo-balanced-parens-0.almd
  parse error: Expected LBrace at line 3:30 (got Ident 'do')
  parse error: this indented line is not part of `fn is_balanced`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = {
  let stack = list.new[String]()
  for c in string.to_list(s) do
    match c {
      '(' => list.push(stack, ")")
      '[' => list.push(stack, "]")
      '{' => list.push(stack, "}")
      ')' => if list.is_empty(stack) then false else list.pop(stack) == ")"
      ']' => if list.is_empty(stack) then false else list.pop(stack) == "]"
      '}' => if list.is_empty(stack) then false else list.pop(stack) == "}"
      _ => ()
    }
  }
  list.is_empty(stack)
```

**Diagnostic:**

```
error: Expected LBrace at line 3:30 (got Ident 'do')
  --> /tmp/dojo-balanced-parens-1.almd:3:30
  here: for c in string.to_list(s) do
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   for c in string.to_list(s) do
  |                              ^
error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 14:3 (got Ident 'list')
  --> /tmp/dojo-balanced-parens-1.almd:14:3
  here: list.is_empty(stack)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
14 |   list.is_empty(stack)
   |   ^

2 error(s) found
FAILED: /tmp/dojo-balanced-parens-1.almd
  parse error: Expected LBrace at line 3:30 (got Ident 'do')
  parse error: Expected top-level declaration (fn, effect fn, type, let, var, protocol, test) at line 14:3 (got Ident 'list')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = {
  let stack = list.new[String]()
  for c in string.to_list(s) do
    match c {
      '(' => list.push(stack, ")")
      '[' => list.push(stack, "]")
      '{' => list.push(stack, "}")
      ')' => if list.is_empty(stack) then false else list.pop(stack) == ")"
      ']' => if list.is_empty(stack) then false else list.pop(stack) == "]"
      '}' => if list.is_empty(stack) then false else list.pop(stack) == "}"
      _ => ()
    }
  list.is_empty(stack)
}
```

**Diagnostic:**

```
error: Expected LBrace at line 3:30 (got Ident 'do')
  --> /tmp/dojo-balanced-parens-2.almd:3:30
  here: for c in string.to_list(s) do
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   for c in string.to_list(s) do
  |                              ^

1 error(s) found
FAILED: /tmp/dojo-balanced-parens-2.almd
  parse error: Expected LBrace at line 3:30 (got Ident 'do')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn is_balanced(s: String) -> Bool = {
  let stack = list.new[String]()
  for c in string.to_list(s) do
    match c {
      '(' => list.push(stack, ")")
      '[' => list.push(stack, "]")
      '{' => list.push(stack, "}")
      ')' => if list.is_empty(stack) then false else list.pop(stack) == ")"
      ']' => if list.is_empty(stack) then false else list.pop(stack) == "]"
      '}' => if list.is_empty(stack) then false else list.pop(stack) == "}"
      _ => ()
    }
  list.is_empty(stack)
}
```

**Diagnostic:**

```
error: Expected LBrace at line 3:30 (got Ident 'do')
  --> /tmp/dojo-balanced-parens-3.almd:3:30
  here: for c in string.to_list(s) do
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
  |
3 |   for c in string.to_list(s) do
  |                              ^

1 error(s) found
FAILED: /tmp/dojo-balanced-parens-3.almd
  parse error: Expected LBrace at line 3:30 (got Ident 'do')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-balanced-parens-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
