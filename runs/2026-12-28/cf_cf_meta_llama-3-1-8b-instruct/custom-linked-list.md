# custom-linked-list

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
type MyList =
  | Nil
  | Cons(Int, MyList)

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
  --> /tmp/dojo-custom-linked-list-0.almd:8:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
8 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:14:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
14 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:20:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:26:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:32:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-0.almd:39:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
39 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |     ^

6 error(s) found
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
type MyList =
  | Nil
  | Cons(Int, MyList)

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
  --> /tmp/dojo-custom-linked-list-1.almd:8:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
8 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:14:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
14 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:20:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:26:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:32:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-1.almd:39:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
39 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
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
type MyList =
  | Nil
  | Cons(Int, MyList)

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
  --> /tmp/dojo-custom-linked-list-2.almd:8:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
8 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:14:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
14 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:20:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:26:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:32:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-2.almd:39:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
39 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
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
type MyList =
  | Nil
  | Cons(Int, MyList)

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
  --> /tmp/dojo-custom-linked-list-3.almd:8:5
  in match
  here: | Cons(x, xs) => Cons(x, from_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
8 |     | Cons(x, xs) => Cons(x, from_list(xs))
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-3.almd:14:5
  in match
  here: | Cons(x, xs) => Cons(x, to_list(xs))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
14 |     | Cons(x, xs) => Cons(x, to_list(xs))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-3.almd:20:5
  in match
  here: | Cons(_, xs) => 1 + my_len(xs)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Cons(_, xs) => 1 + my_len(xs)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-3.almd:26:5
  in match
  here: | Cons(x, xs) => Cons(f(x), my_map(xs, f))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | Cons(x, xs) => Cons(f(x), my_map(xs, f))
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-3.almd:32:5
  in match
  here: | Cons(x, xs) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Cons(x, xs) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-custom-linked-list-3.almd:39:5
  in match
  here: | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
39 |     | Cons(x, xs) => my_reverse(xs) + [Cons(x, Nil)]
   |     ^

6 error(s) found
FAILED: /tmp/dojo-custom-linked-list-3.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-custom-linked-list-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
