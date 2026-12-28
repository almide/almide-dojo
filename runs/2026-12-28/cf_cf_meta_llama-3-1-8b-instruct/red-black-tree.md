# red-black-tree

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    | Leaf => Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))

  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r, x, r1))
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | t => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => List()
    | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf => 0
    | Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:9:5
  in match
  here: | Leaf => Node(Black, Leaf, v, Leaf)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf => Node(Black, Leaf, v, Leaf)
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:10:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Node(c, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:19:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
19 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:21:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
21 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:23:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, r1)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
23 |     | Node(Red, l, x, Node(Red, r, x1, r1)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:25:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
25 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:27:5
  in match
  here: | t => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
27 |     | t => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:32:5
  in match
  here: | Leaf => List()
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Leaf => List()
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:33:5
  in match
  here: | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
33 |     | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:38:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:39:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
39 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-0.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    | Leaf => Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r, x, r1))
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | t => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => List()
    | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf => 0
    | Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:9:5
  in match
  here: | Leaf => Node(Black, Leaf, v, Leaf)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf => Node(Black, Leaf, v, Leaf)
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:10:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Node(c, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:18:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
18 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:20:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:22:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, r1)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Node(Red, l, x, Node(Red, r, x1, r1)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:24:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:26:5
  in match
  here: | t => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | t => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:31:5
  in match
  here: | Leaf => List()
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Leaf => List()
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:32:5
  in match
  here: | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:37:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
37 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:38:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-1.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    | Leaf => Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r, x, r1))
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | t => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => List()
    | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf => 0
    | Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:9:5
  in match
  here: | Leaf => Node(Black, Leaf, v, Leaf)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf => Node(Black, Leaf, v, Leaf)
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:10:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Node(c, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:18:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
18 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:20:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:22:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, r1)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Node(Red, l, x, Node(Red, r, x1, r1)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:24:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:26:5
  in match
  here: | t => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | t => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:31:5
  in match
  here: | Leaf => List()
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Leaf => List()
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:32:5
  in match
  here: | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:37:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
37 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:38:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-2.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    | Leaf => Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r, x, r1))
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | t => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => List()
    | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf => 0
    | Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:9:5
  in match
  here: | Leaf => Node(Black, Leaf, v, Leaf)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf => Node(Black, Leaf, v, Leaf)
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:10:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
10 |     | Node(c, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:18:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
18 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:20:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
20 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:22:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, r1)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
22 |     | Node(Red, l, x, Node(Red, r, x1, r1)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:24:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:26:5
  in match
  here: | t => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
26 |     | t => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:31:5
  in match
  here: | Leaf => List()
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Leaf => List()
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:32:5
  in match
  here: | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
32 |     | Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:37:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
37 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:38:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
