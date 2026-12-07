# roman-numeral

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  in
  list.fold(pairs, "", (acc, (value, symbol)) => 
    let count = int.clamp(n / value, 0, n / value)
    in
    acc + string.repeat(symbol, count)
  )
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-roman-numeral-0.almd:7:5
  in let-in
  here: let count = int.clamp(n / value, 0, n / value)
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
7 |     let count = int.clamp(n / value, 0, n / value)
  |     ^^^
error: Expected expression at line 10:3 (got RParen ')')
  --> /tmp/dojo-roman-numeral-0.almd:10:3
  here: )
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |   )
   |   ^
error[E003]: undefined variable 'acc'
  --> /tmp/dojo-roman-numeral-0.almd:9:5
  in variable acc
  here: acc + string.repeat(symbol, count)
  hint: Check the variable name
  |
9 |     acc + string.repeat(symbol, count)
  |     ^^^
error[E003]: undefined variable 'symbol'
  --> /tmp/dojo-roman-numeral-0.almd:9:25
  in variable symbol
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `symbols`?
  try:
      symbols
  |
9 |     acc + string.repeat(symbol, count)
  |                         ^^^^^^
error[E003]: undefined variable 'count'
  --> /tmp/dojo-roman-numeral-0.almd:9:33
  in variable count
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `map.count`?
  try:
      map.count
  |
9 |     acc + string.repeat(symbol, count)
  |                                 ^^^^^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-0.almd:9:33
  in fn 'to_roman'
  here: acc + string.repeat(symbol, count)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
  |
9 |     acc + string.repeat(symbol, count)
  |                                 ^^^^^

6 error(s) found
FAILED: /tmp/dojo-roman-numeral-0.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected expression at line 10:3 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  in
  list.fold(pairs, "", (acc, (value, symbol)) => 
    let count = n / value
    in
    acc + string.repeat(symbol, count)
  ) 
  |> (x) => 
    if string.len(x) == 0 then "" 
    else x
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-roman-numeral-1.almd:7:5
  in let-in
  here: let count = n / value
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
7 |     let count = n / value
  |     ^^^
error: Expected expression at line 10:3 (got RParen ')')
  --> /tmp/dojo-roman-numeral-1.almd:10:3
  here: )
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |   )
   |   ^
error[E003]: undefined variable 'acc'
  --> /tmp/dojo-roman-numeral-1.almd:9:5
  in variable acc
  here: acc + string.repeat(symbol, count)
  hint: Check the variable name
  |
9 |     acc + string.repeat(symbol, count)
  |     ^^^
error[E003]: undefined variable 'symbol'
  --> /tmp/dojo-roman-numeral-1.almd:9:25
  in variable symbol
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `symbols`?
  try:
      symbols
  |
9 |     acc + string.repeat(symbol, count)
  |                         ^^^^^^
error[E003]: undefined variable 'count'
  --> /tmp/dojo-roman-numeral-1.almd:9:33
  in variable count
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `map.count`?
  try:
      map.count
  |
9 |     acc + string.repeat(symbol, count)
  |                                 ^^^^^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-1.almd:12:19
  in variable x
  here: if string.len(x) == 0 then ""
  hint: Did you mean `n`?
  try:
      n
   |
12 |     if string.len(x) == 0 then ""
   |                   ^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-1.almd:13:10
  in variable x
  here: else x
  hint: Did you mean `n`?
  try:
      n
   |
13 |     else x
   |          ^

7 error(s) found
FAILED: /tmp/dojo-roman-numeral-1.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected expression at line 10:3 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  in
  list.fold(pairs, "", (acc, pair) => 
    let value = list.first(pair) ?? 0
    let symbol = list.last(pair) ?? ""
    let count = n / value
    in
    acc + string.repeat(symbol, count)
  ) 
  |> ((x) => 
    if string.len(x) == 0 then "" 
    else x)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-roman-numeral-2.almd:7:5
  in let-in
  here: let value = list.first(pair) ?? 0
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
7 |     let value = list.first(pair) ?? 0
  |     ^^^
error: Expected expression at line 12:3 (got RParen ')')
  --> /tmp/dojo-roman-numeral-2.almd:12:3
  here: )
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
12 |   )
   |   ^
error: Expected expression at line 15:11 (got RParen ')')
  --> /tmp/dojo-roman-numeral-2.almd:15:11
  here: else x)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
15 |     else x)
   |           ^
error[E003]: undefined variable 'pair'
  --> /tmp/dojo-roman-numeral-2.almd:8:28
  in variable pair
  here: let symbol = list.last(pair) ?? ""
  hint: Did you mean `pairs`?
  try:
      pairs
  |
8 |     let symbol = list.last(pair) ?? ""
  |                            ^^^^
error[E003]: undefined variable 'value'
  --> /tmp/dojo-roman-numeral-2.almd:9:21
  in variable value
  here: let count = n / value
  hint: Did you mean `values`?
  try:
      values
  |
9 |     let count = n / value
  |                     ^^^^^
error[E003]: undefined variable 'acc'
  --> /tmp/dojo-roman-numeral-2.almd:11:5
  in variable acc
  here: acc + string.repeat(symbol, count)
  hint: Check the variable name
   |
11 |     acc + string.repeat(symbol, count)
   |     ^^^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-2.almd:14:19
  in variable x
  here: if string.len(x) == 0 then ""
  hint: Did you mean `n`?
  try:
      n
   |
14 |     if string.len(x) == 0 then ""
   |                   ^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-2.almd:15:10
  in variable x
  here: else x)
  hint: Did you mean `n`?
  try:
      n
   |
15 |     else x)
   |          ^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-2.almd:15:10
  in fn 'to_roman'
  here: else x)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
15 |     else x)
   |          ^

9 error(s) found
FAILED: /tmp/dojo-roman-numeral-2.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected expression at line 12:3 (got RParen ')')
  parse error: Expected expression at line 15:11 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn to_roman(n: Int) -> String = 
  let values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
  let symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
  let pairs = list.zip(values, symbols)
  in
  list.fold(pairs, "", (acc, (value, symbol)) => 
    let count = n / value
    in
    acc + string.repeat(symbol, count)
  ) 
  |> ((x) => 
    if string.len(x) == 0 then "" 
    else x)
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-roman-numeral-3.almd:7:5
  in let-in
  here: let count = n / value
  hint: Lists are immutable — use `+` to build a new list: `some(stack + [item])`. If you need a temporary binding, use a block: `{ let x = expr; body }`
  |
7 |     let count = n / value
  |     ^^^
error: Expected expression at line 10:3 (got RParen ')')
  --> /tmp/dojo-roman-numeral-3.almd:10:3
  here: )
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
10 |   )
   |   ^
error: Expected expression at line 13:11 (got RParen ')')
  --> /tmp/dojo-roman-numeral-3.almd:13:11
  here: else x)
  hint: The parser expected a different token here. The message names what it wanted; check the token just BEFORE this position too — an unclosed delimiter or an idiom from another language usually breaks the shape one token earlier (grammar reference: docs/GRAMMAR.md).
   |
13 |     else x)
   |           ^
error[E003]: undefined variable 'acc'
  --> /tmp/dojo-roman-numeral-3.almd:9:5
  in variable acc
  here: acc + string.repeat(symbol, count)
  hint: Check the variable name
  |
9 |     acc + string.repeat(symbol, count)
  |     ^^^
error[E003]: undefined variable 'symbol'
  --> /tmp/dojo-roman-numeral-3.almd:9:25
  in variable symbol
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `symbols`?
  try:
      symbols
  |
9 |     acc + string.repeat(symbol, count)
  |                         ^^^^^^
error[E003]: undefined variable 'count'
  --> /tmp/dojo-roman-numeral-3.almd:9:33
  in variable count
  here: acc + string.repeat(symbol, count)
  hint: Did you mean `map.count`?
  try:
      map.count
  |
9 |     acc + string.repeat(symbol, count)
  |                                 ^^^^^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-3.almd:12:19
  in variable x
  here: if string.len(x) == 0 then ""
  hint: Did you mean `n`?
  try:
      n
   |
12 |     if string.len(x) == 0 then ""
   |                   ^
error[E003]: undefined variable 'x'
  --> /tmp/dojo-roman-numeral-3.almd:13:10
  in variable x
  here: else x)
  hint: Did you mean `n`?
  try:
      n
   |
13 |     else x)
   |          ^
error[E001]: type mismatch in fn 'to_roman': expected String but got Unit
  --> /tmp/dojo-roman-numeral-3.almd:13:10
  in fn 'to_roman'
  here: else x)
  hint: Fix the expression type or change the expected type
  try:
      // fn body ends with a statement (returns Unit); add a final expression that evaluates to String:
      //   let tmp = <computation>
      //   tmp                            // <-- the returned value
      // Or inline:
      //   <expression>                   // must have type String
   |
13 |     else x)
   |          ^

9 error(s) found
FAILED: /tmp/dojo-roman-numeral-3.almd
  parse error: 'let' is not an expression in Almide
  parse error: Expected expression at line 10:3 (got RParen ')')
  parse error: Expected expression at line 13:11 (got RParen ')')
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-roman-numeral-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
