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
      if x == v then
        Node(c, l, x, r)
      else if v < x then
        let t' = insert(l, v)
        balance(t', c, x, r)
      else
        let t' = insert(r, v)
        balance(t', c, x, l)
  }

fn balance(t: Tree, c: Color, x: Int, r: Tree) -> Tree =
  match t {
    | Leaf => t
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x && x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x && x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x && x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x && x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(c, l, y, r) =>
      Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => []
    | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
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
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-0.almd:14:9
  in let-in
  here: let t' = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
14 |         let t' = insert(l, v)
   |         ^^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:23:5
  in match
  here: | Leaf => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
23 |     | Leaf => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:24:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-red-black-tree-0.almd:25:16
  in operator
  here: if y < x && x < z then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
25 |       if y < x && x < z then
   |                ^^
error: '&&' is not valid in Almide
  --> /tmp/dojo-red-black-tree-0.almd:27:21
  in operator
  here: else if y > x && x > z then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
27 |       else if y > x && x > z then
   |                     ^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:31:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: '&&' is not valid in Almide
  --> /tmp/dojo-red-black-tree-0.almd:32:16
  in operator
  here: if y < x && x < z then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
32 |       if y < x && x < z then
   |                ^^
error: '&&' is not valid in Almide
  --> /tmp/dojo-red-black-tree-0.almd:34:21
  in operator
  here: else if y > x && x > z then
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
34 |       else if y > x && x > z then
   |                     ^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:38:5
  in match
  here: | Node(c, l, y, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(c, l, y, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:44:5
  in match
  here: | Leaf => []
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
44 |     | Leaf => []
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:45:5
  in match
  here: | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
45 |     | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:50:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
50 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:51:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
51 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

15 error(s) found
FAILED: /tmp/dojo-red-black-tree-0.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: 'let' is not an expression in Almide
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
      if x == v then
        Node(c, l, x, r)
      else if v < x then
        let t' = insert(l, v)
        balance(t', c, x, r)
      else
        let t' = insert(r, v)
        balance(t', c, x, l)
  }

fn balance(t: Tree, c: Color, x: Int, r: Tree) -> Tree =
  match t {
    | Leaf => t
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(c, l, y, r) =>
      Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => []
    | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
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
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-1.almd:14:9
  in let-in
  here: let t' = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
14 |         let t' = insert(l, v)
   |         ^^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:23:5
  in match
  here: | Leaf => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
23 |     | Leaf => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:24:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:31:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:38:5
  in match
  here: | Node(c, l, y, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(c, l, y, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:44:5
  in match
  here: | Leaf => []
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
44 |     | Leaf => []
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:45:5
  in match
  here: | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
45 |     | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:50:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
50 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:51:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
51 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-1.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: 'let' is not an expression in Almide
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
      if x == v then
        Node(c, l, x, r)
      else if v < x then
        let t' = insert(l, v)
        balance(t', c, x, r)
      else
        let t' = insert(r, v)
        balance(t', c, x, l)
  }

fn balance(t: Tree, c: Color, x: Int, r: Tree) -> Tree =
  match t {
    | Leaf => t
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(c, l, y, r) =>
      Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => []
    | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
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
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-2.almd:14:9
  in let-in
  here: let t' = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
14 |         let t' = insert(l, v)
   |         ^^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:23:5
  in match
  here: | Leaf => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
23 |     | Leaf => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:24:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:31:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:38:5
  in match
  here: | Node(c, l, y, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(c, l, y, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:44:5
  in match
  here: | Leaf => []
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
44 |     | Leaf => []
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:45:5
  in match
  here: | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
45 |     | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:50:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
50 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:51:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
51 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-2.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: 'let' is not an expression in Almide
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
      if x == v then
        Node(c, l, x, r)
      else if v < x then
        let t' = insert(l, v)
        balance(t', c, x, r)
      else
        let t' = insert(r, v)
        balance(t', c, x, l)
  }

fn balance(t: Tree, c: Color, x: Int, r: Tree) -> Tree =
  match t {
    | Leaf => t
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(Red, l, y, Node(Red, r1, z, r2)) =>
      if y < x and x < z then
        Node(Black, Node(Red, l, y, r1), x, Node(Red, r2, z, r))
      else if y > x and x > z then
        Node(Black, Node(Red, Node(Red, l, y, r1), x, r2), z, r)
      else
        Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
    | Node(c, l, y, r) =>
      Node(c, balance(l, c, x, r), x, balance(r, c, x, l))
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf => []
    | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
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
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-3.almd:14:9
  in let-in
  here: let t' = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
14 |         let t' = insert(l, v)
   |         ^^^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:23:5
  in match
  here: | Leaf => t
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
23 |     | Leaf => t
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:24:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
24 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:31:5
  in match
  here: | Node(Red, l, y, Node(Red, r1, z, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
31 |     | Node(Red, l, y, Node(Red, r1, z, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:38:5
  in match
  here: | Node(c, l, y, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
38 |     | Node(c, l, y, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:44:5
  in match
  here: | Leaf => []
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
44 |     | Leaf => []
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:45:5
  in match
  here: | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
45 |     | Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:50:5
  in match
  here: | Leaf => 0
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
50 |     | Leaf => 0
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:51:5
  in match
  here: | Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
51 |     | Node(_, l, _, r) => 1 + max(height(l), height(r))
   |     ^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
