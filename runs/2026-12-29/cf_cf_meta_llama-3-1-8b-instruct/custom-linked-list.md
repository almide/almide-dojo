# custom-linked-list

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E029`

## Attempts

### Attempt 1 (FAIL)

```almide
fn from_list(xs: List[Int]) -> MyList =
  match xs {
    Nil => Nil
    | Cons(x, xs) => Cons(x, from_list(xs))
  }

fn to_list(ml: MyList) -> List[Int] =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(x, to_list(xs))
  }

fn my_len(ml: MyList) -> Int =
  match ml {
    Nil => 0
    | Cons(_, xs) => 1 + my_len(xs)
  }

fn my_map(ml: MyList, f: (Int) -> Int) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  }

fn my_filter(ml: MyList, pred: (Int) -> Bool) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) =>
      if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  }

fn my_reverse(ml: MyList) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:4:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
4 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:10:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:16:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
16 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:22:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:28:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
28 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:35:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
35 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |     ^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-0.almd:40:40
  in variable Nil
  here: test "my_len empty" { assert_eq(my_len(Nil), 0) }
  hint: Check the variable name
   |
40 | test "my_len empty" { assert_eq(my_len(Nil), 0) }
   |                                        ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-0.almd:43:49
  in variable Nil
  here: test "my_map on nil" { assert_eq(to_list(my_map(Nil, (x) => x + 1)), []) }
  hint: Check the variable name
   |
43 | test "my_map on nil" { assert_eq(to_list(my_map(Nil, (x) => x + 1)), []) }
   |                                                 ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-0.almd:47:56
  in variable Nil
  here: test "my_reverse empty" { assert_eq(to_list(my_reverse(Nil)), []) }
  hint: Check the variable name
   |
47 | test "my_reverse empty" { assert_eq(to_list(my_reverse(Nil)), []) }
   |                                                        ^^^

9 error(s) found
FAILED: /tmp/dojo-custom-linked-list-0.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-custom-linked-list-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn from_list(xs: List[Int]) -> MyList =
  match xs {
    Nil => Nil
    | Cons(x, xs) => Cons(x, from_list(xs))
  }

fn to_list(ml: MyList) -> List[Int] =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(x, to_list(xs))
  }

fn my_len(ml: MyList) -> Int =
  match ml {
    Nil => 0
    | Cons(_, xs) => 1 + my_len(xs)
  }

fn my_map(ml: MyList, f: (Int) -> Int) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  }

fn my_filter(ml: MyList, pred: (Int) -> Bool) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) =>
      if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  }

fn my_reverse(ml: MyList) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  }

type MyList =
  | Nil
  | Cons(Int, MyList)
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:4:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
4 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:10:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:16:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
16 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:22:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:28:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
28 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:35:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
35 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |     ^

6 error(s) found
FAILED: /tmp/dojo-custom-linked-list-1.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-custom-linked-list-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn from_list(xs: List[Int]) -> MyList =
  match xs {
    Nil => Nil
    | Cons(x, xs) => Cons(x, from_list(xs))
  }

fn to_list(ml: MyList) -> List[Int] =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(x, to_list(xs))
  }

fn my_len(ml: MyList) -> Int =
  match ml {
    Nil => 0
    | Cons(_, xs) => 1 + my_len(xs)
  }

fn my_map(ml: MyList, f: (Int) -> Int) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  }

fn my_filter(ml: MyList, pred: (Int) -> Bool) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) =>
      if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  }

fn my_reverse(ml: MyList) -> MyList =
  match ml {
    Nil => Nil
    | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  }

type MyList =
  | Nil
  | Cons(Int, MyList)
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:4:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
4 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:10:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:16:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
16 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:22:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:28:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
28 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:35:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
35 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |     ^

6 error(s) found
FAILED: /tmp/dojo-custom-linked-list-2.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-custom-linked-list-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn from_list(xs: List[Int]) -> MyList =
  match xs {
    Nil => Nil
    Cons(x, xs) => Cons(x, from_list(xs))
  }

fn to_list(ml: MyList) -> List[Int] =
  match ml {
    Nil => Nil
    Cons(x, xs) => Cons(x, to_list(xs))
  }

fn my_len(ml: MyList) -> Int =
  match ml {
    Nil => 0
    Cons(_, xs) => 1 + my_len(xs)
  }

fn my_map(ml: MyList, f: (Int) -> Int) -> MyList =
  match ml {
    Nil => Nil
    Cons(x, xs) => Cons(f(x), my_map(xs, f))
  }

fn my_filter(ml: MyList, pred: (Int) -> Bool) -> MyList =
  match ml {
    Nil => Nil
    Cons(x, xs) =>
      if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  }

fn my_reverse(ml: MyList) -> MyList =
  match ml {
    Nil => Nil
    Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  }
```

**Diagnostic:**

```
error[E029]: unknown type 'MyList'
  --> /tmp/dojo-custom-linked-list-3.almd:1:32
  in return type of 'from_list'
  here: fn from_list(xs: List[Int]) -> MyList =
  hint: no `type MyList` is declared (or imported) in this program — declare it, or check the spelling
  |
1 | fn from_list(xs: List[Int]) -> MyList =
  |                                ^^^^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:3:12
  in variable Nil
  here: Nil => Nil
  hint: Check the variable name
  |
3 |     Nil => Nil
  |            ^^^
error[E003]: unknown type or constructor 'Cons' in call position
  --> /tmp/dojo-custom-linked-list-3.almd:4:38
  in call to Cons()
  here: Cons(x, xs) => Cons(x, from_list(xs))
  hint: No type, variant constructor, or opaque alias named 'Cons' is in scope. Check the spelling or add the missing import.
  |
4 |     Cons(x, xs) => Cons(x, from_list(xs))
  |                                      ^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:9:12
  in variable Nil
  here: Nil => Nil
  hint: Did you mean `ml`?
  try:
      ml
  |
9 |     Nil => Nil
  |            ^^^
error[E003]: unknown type or constructor 'Cons' in call position
  --> /tmp/dojo-custom-linked-list-3.almd:10:36
  in call to Cons()
  here: Cons(x, xs) => Cons(x, to_list(xs))
  hint: No type, variant constructor, or opaque alias named 'Cons' is in scope. Check the spelling or add the missing import.
   |
10 |     Cons(x, xs) => Cons(x, to_list(xs))
   |                                    ^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:21:12
  in variable Nil
  here: Nil => Nil
  hint: Did you mean `ml`?
  try:
      ml
   |
21 |     Nil => Nil
   |            ^^^
error[E003]: unknown type or constructor 'Cons' in call position
  --> /tmp/dojo-custom-linked-list-3.almd:22:42
  in call to Cons()
  here: Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: No type, variant constructor, or opaque alias named 'Cons' is in scope. Check the spelling or add the missing import.
   |
22 |     Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |                                          ^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:27:12
  in variable Nil
  here: Nil => Nil
  hint: Did you mean `ml`?
  try:
      ml
   |
27 |     Nil => Nil
   |            ^^^
error[E003]: unknown type or constructor 'Cons' in call position
  --> /tmp/dojo-custom-linked-list-3.almd:29:45
  in call to Cons()
  here: if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  hint: No type, variant constructor, or opaque alias named 'Cons' is in scope. Check the spelling or add the missing import.
   |
29 |       if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
   |                                             ^^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:34:12
  in variable Nil
  here: Nil => Nil
  hint: Did you mean `ml`?
  try:
      ml
   |
34 |     Nil => Nil
   |            ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:35:46
  in variable Nil
  here: Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Did you mean `ml`?
  try:
      ml
   |
35 |     Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |                                              ^^^
error[E003]: unknown type or constructor 'Cons' in call position
  --> /tmp/dojo-custom-linked-list-3.almd:35:46
  in call to Cons()
  here: Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: No type, variant constructor, or opaque alias named 'Cons' is in scope. Check the spelling or add the missing import.
   |
35 |     Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |                                              ^^^
error: operator '+' requires numeric, String, or List types but got MyList and List[Cons]
  --> /tmp/dojo-custom-linked-list-3.almd:35:46
  in operator +
  here: Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Use + with numeric types, String, List, or Bytes
   |
35 |     Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |                                              ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:40:40
  in variable Nil
  here: test "my_len empty" { assert_eq(my_len(Nil), 0) }
  hint: Check the variable name
   |
40 | test "my_len empty" { assert_eq(my_len(Nil), 0) }
   |                                        ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:43:49
  in variable Nil
  here: test "my_map on nil" { assert_eq(to_list(my_map(Nil, (x) => x + 1)), []) }
  hint: Check the variable name
   |
43 | test "my_map on nil" { assert_eq(to_list(my_map(Nil, (x) => x + 1)), []) }
   |                                                 ^^^
error[E003]: undefined variable 'Nil'
  --> /tmp/dojo-custom-linked-list-3.almd:47:56
  in variable Nil
  here: test "my_reverse empty" { assert_eq(to_list(my_reverse(Nil)), []) }
  hint: Check the variable name
   |
47 | test "my_reverse empty" { assert_eq(to_list(my_reverse(Nil)), []) }
   |                                                        ^^^
error[E001]: type mismatch in if branches: expected MyList but got Cons — MyList is the declared return type, and the branch at line 29 produces it
  --> /tmp/dojo-custom-linked-list-3.almd:29:23
  in if branches
  here: if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
  hint: Both branches of `if/then/else` must have the same type
   |
29 |       if pred(x) then Cons(x, my_filter(xs, pred)) else my_filter(xs, pred)
   |                       ^^^^
error[E048]: pattern `Nil` is not a case of `List[Int]`
  --> /tmp/dojo-custom-linked-list-3.almd:2:9
  in match pattern
  here: match xs {
  hint: no type declares a case named `Nil`. Write a lowercase name to bind the value, or `_` to match anything
  |
2 |   match xs {
  |         ^^
error[E048]: pattern `Cons(..)` is not a case of `List[Int]`
  --> /tmp/dojo-custom-linked-list-3.almd:3:12
  in match pattern
  here: Nil => Nil
  hint: no type declares a case named `Cons`. Write a lowercase name to bind the value, or `_` to match anything
  |
3 |     Nil => Nil
  |            ^^^

19 error(s) found
FAILED: /tmp/dojo-custom-linked-list-3.almd
Compile error for /tmp/dojo-custom-linked-list-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
