# red-black-tree

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: parse-error

## Attempts

### Attempt 1 (FAIL)

```almide
fn insert(t: Tree, v: Int) -> Tree =
  match t {
    | Leaf =>
      Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v < x then
        let left = insert(l, v)
        match (c, left) {
          | (Red, _) =>
            match left {
              | Leaf =>
                Node(Black, left, x, r)
              | Node(Red, ll, lv, lr) =>
                Node(Black, Node(Red, ll, lv, lr), x, r)
              | Node(Black, ll, lv, lr) =>
                let right = Node(Red, lr, x, Leaf)
                let left = Node(Red, ll, lv, right)
                balance(left)
            }
          | (Black, _) =>
            Node(Black, left, x, r)
        }
      else if v > x then
        let right = insert(r, v)
        match (c, right) {
          | (Red, _) =>
            match right {
              | Leaf =>
                Node(Black, l, x, right)
              | Node(Red, rl, rv, rr) =>
                Node(Black, Node(Red, l, x, rl), rv, rr)
              | Node(Black, rl, rv, rr) =>
                let left = Node(Red, Leaf, x, rl)
                let right = Node(Red, rr, rv, Leaf)
                balance(Node(Red, left, x, right))
            }
          | (Black, _) =>
            Node(Black, l, x, right)
        }
      else
        t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf =>
      []
    | Node(_, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf =>
      0
    | Node(_, _, _, r) =>
      1 + max(height(r), 0)
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
      Node(Black, Node(Red, l, x, r), Node(Red, r1, x1, r2), x2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, r) =>
      Node(Black, l, x, r)
    | Node(_, l, x, r) =>
      t
  }
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:3:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
3 |     | Leaf =>
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:5:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
5 |     | Node(c, l, x, r) =>
  |     ^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-0.almd:7:9
  in let-in
  here: let left = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
  |
7 |         let left = insert(l, v)
  |         ^^^
error: Expected pattern at line 8:9 (got Match 'match')
  --> /tmp/dojo-red-black-tree-0.almd:8:9
  here: match (c, left) {
  hint: Valid patterns: _, variable, Type(args), (a, b), [], [a, b], some(x), ok(x), err(x), none, true, false, 42, "text"
  |
8 |         match (c, left) {
  |         ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:46:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
46 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:48:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
48 |     | Node(_, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:54:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
54 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:56:5
  in match
  here: | Node(_, _, _, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
56 |     | Node(_, _, _, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:62:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
62 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:64:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
64 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:66:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
66 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:68:5
  in match
  here: | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
68 |     | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:70:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
70 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:72:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
72 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:74:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
74 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:76:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
76 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:78:5
  in match
  here: | Node(Red, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
78 |     | Node(Red, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-0.almd:80:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
80 |     | Node(_, l, x, r) =>
   |     ^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:84:64
  in variable Leaf
  here: test "inorder sorted" { assert_eq(inorder(insert(insert(insert(Leaf, 5), 3), 8)), [3, 5, 8]) }
  hint: Check the variable name
   |
84 | test "inorder sorted" { assert_eq(inorder(insert(insert(insert(Leaf, 5), 3), 8)), [3, 5, 8]) }
   |                                                                ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:85:45
  in variable Leaf
  here: test "empty tree height" { assert_eq(height(Leaf), 0) }
  hint: Check the variable name
   |
85 | test "empty tree height" { assert_eq(height(Leaf), 0) }
   |                                             ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:86:53
  in variable Leaf
  here: test "single node height" { assert_eq(height(insert(Leaf, 42)), 1) }
  hint: Check the variable name
   |
86 | test "single node height" { assert_eq(height(insert(Leaf, 42)), 1) }
   |                                                     ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:88:38
  in variable Leaf
  here: let t = list.fold([2, 1, 2, 3, 1], Leaf, (acc, v) => insert(acc, v))
  hint: Check the variable name
   |
88 |   let t = list.fold([2, 1, 2, 3, 1], Leaf, (acc, v) => insert(acc, v))
   |                                      ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:92:51
  in variable Leaf
  here: let t = list.fold([10, 4, 17, 1, 6, 12, 20, 4], Leaf, (acc, v) => insert(acc, v))
  hint: Check the variable name
   |
92 |   let t = list.fold([10, 4, 17, 1, 6, 12, 20, 4], Leaf, (acc, v) => insert(acc, v))
   |                                                   ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:96:29
  in variable Leaf
  here: let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, v))
  hint: Check the variable name
   |
96 |   let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, v))
   |                             ^^^^
error[E003]: undefined variable 'Leaf'
  --> /tmp/dojo-red-black-tree-0.almd:101:29
  in variable Leaf
  here: let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, 32 - v))
  hint: Check the variable name
    |
101 |   let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, 32 - v))
    |                             ^^^^

25 error(s) found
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
    | Leaf =>
      Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v < x then
        let left = insert(l, v)
        match (c, left) {
          | (Red, _) =>
            match left {
              | Leaf =>
                Node(Black, left, x, r)
              | Node(Red, ll, lv, lr) =>
                Node(Black, Node(Red, ll, lv, lr), x, r)
              | Node(Black, ll, lv, lr) =>
                let right = Node(Red, lr, x, Leaf)
                let left = Node(Red, ll, lv, right)
                balance(left)
            }
          | (Black, _) =>
            Node(Black, left, x, r)
        }
      else if v > x then
        let right = insert(r, v)
        match (c, right) {
          | (Red, _) =>
            match right {
              | Leaf =>
                Node(Black, l, x, right)
              | Node(Red, rl, rv, rr) =>
                Node(Black, Node(Red, l, x, rl), rv, rr)
              | Node(Black, rl, rv, rr) =>
                let left = Node(Red, Leaf, x, rl)
                let right = Node(Red, rr, rv, Leaf)
                balance(Node(Red, left, x, right))
            }
          | (Black, _) =>
            Node(Black, l, x, right)
        }
      else
        t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf =>
      []
    | Node(_, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf =>
      0
    | Node(_, _, _, r) =>
      1 + max(height(r), 0)
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
      Node(Black, Node(Red, l, x, r), Node(Red, r1, x1, r2), x2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, r) =>
      Node(Black, l, x, r)
    | Node(_, l, x, r) =>
      t
  }

let Leaf = Leaf

fn test_inorder_sorted() {
  assert_eq(inorder(insert(insert(insert(Leaf, 5), 3), 8)), [3, 5, 8])
}

fn test_empty_tree_height() {
  assert_eq(height(Leaf), 0)
}

fn test_single_node_height() {
  assert_eq(height(insert(Leaf, 42)), 1)
}

fn test_insert_descending() {
  let t = list.fold([2, 1, 2, 3, 1], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 1, 2, 2, 3])
}

fn test_insert_ascending() {
  let t = list.fold([10, 4, 17, 1, 6, 12, 20, 4], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 4, 4, 6, 10, 12, 17, 20])
}

fn test_insert_large() {
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, v))
  assert_eq(height(t), 10)
}

fn test_insert_large_descending() {
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, 32 - v))
  assert_eq(height(t), 10)
}
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:9:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf =>
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:11:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
11 |     | Node(c, l, x, r) =>
   |     ^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-1.almd:13:9
  in let-in
  here: let left = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let left = insert(l, v)
   |         ^^^
error: Expected pattern at line 14:9 (got Match 'match')
  --> /tmp/dojo-red-black-tree-1.almd:14:9
  here: match (c, left) {
  hint: Valid patterns: _, variable, Type(args), (a, b), [], [a, b], some(x), ok(x), err(x), none, true, false, 42, "text"
   |
14 |         match (c, left) {
   |         ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:52:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
52 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:54:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
54 |     | Node(_, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:60:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
60 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:62:5
  in match
  here: | Node(_, _, _, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
62 |     | Node(_, _, _, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:68:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
68 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:70:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
70 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:72:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
72 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:74:5
  in match
  here: | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
74 |     | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:76:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
76 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:78:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
78 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:80:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
80 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:82:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
82 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:84:5
  in match
  here: | Node(Red, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
84 |     | Node(Red, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-1.almd:86:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
86 |     | Node(_, l, x, r) =>
   |     ^
error: Missing return type at line 92:26
  --> /tmp/dojo-red-black-tree-1.almd:92:26
  here: fn test_inorder_sorted() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_inorder_sorted(...) -> Type = { ... }
   |
92 | fn test_inorder_sorted() {
   |                          ^
error: Missing return type at line 96:29
  --> /tmp/dojo-red-black-tree-1.almd:96:29
  here: fn test_empty_tree_height() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_empty_tree_height(...) -> Type = { ... }
   |
96 | fn test_empty_tree_height() {
   |                             ^
error: Missing return type at line 100:30
  --> /tmp/dojo-red-black-tree-1.almd:100:30
  here: fn test_single_node_height() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_single_node_height(...) -> Type = { ... }
    |
100 | fn test_single_node_height() {
    |                              ^
error: Missing return type at line 104:29
  --> /tmp/dojo-red-black-tree-1.almd:104:29
  here: fn test_insert_descending() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_insert_descending(...) -> Type = { ... }
    |
104 | fn test_insert_descending() {
    |                             ^
error: Missing return type at line 109:28
  --> /tmp/dojo-red-black-tree-1.almd:109:28
  here: fn test_insert_ascending() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_insert_ascending(...) -> Type = { ... }
    |
109 | fn test_insert_ascending() {
    |                            ^
error: Missing return type at line 114:24
  --> /tmp/dojo-red-black-tree-1.almd:114:24
  here: fn test_insert_large() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_insert_large(...) -> Type = { ... }
    |
114 | fn test_insert_large() {
    |                        ^
error: Missing return type at line 119:35
  --> /tmp/dojo-red-black-tree-1.almd:119:35
  here: fn test_insert_large_descending() {
  hint: every fn declares its return type and takes '=' before its body:
        fn test_insert_large_descending(...) -> Type = { ... }
    |
119 | fn test_insert_large_descending() {
    |                                   ^

25 error(s) found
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
    | Leaf =>
      Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v < x then
        let left = insert(l, v)
        match (c, left) {
          | (Red, _) =>
            match left {
              | Leaf =>
                Node(Black, left, x, r)
              | Node(Red, ll, lv, lr) =>
                Node(Black, Node(Red, ll, lv, lr), x, r)
              | Node(Black, ll, lv, lr) =>
                let right = Node(Red, lr, x, Leaf)
                let left = Node(Red, ll, lv, right)
                balance(left)
            }
          | (Black, _) =>
            Node(Black, left, x, r)
        }
      else if v > x then
        let right = insert(r, v)
        match (c, right) {
          | (Red, _) =>
            match right {
              | Leaf =>
                Node(Black, l, x, right)
              | Node(Red, rl, rv, rr) =>
                Node(Black, Node(Red, l, x, rl), rv, rr)
              | Node(Black, rl, rv, rr) =>
                let left = Node(Red, Leaf, x, rl)
                let right = Node(Red, rr, rv, Leaf)
                balance(Node(Red, left, x, right))
            }
          | (Black, _) =>
            Node(Black, l, x, right)
        }
      else
        t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf =>
      []
    | Node(_, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf =>
      0
    | Node(_, _, _, r) =>
      1 + max(height(r), 0)
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
      Node(Black, Node(Red, l, x, r), Node(Red, r1, x1, r2), x2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, r) =>
      Node(Black, l, x, r)
    | Node(_, l, x, r) =>
      t
  }

let Leaf = Leaf

fn test_inorder_sorted() -> Unit =
  assert_eq(inorder(insert(insert(insert(Leaf, 5), 3), 8)), [3, 5, 8])

fn test_empty_tree_height() -> Unit =
  assert_eq(height(Leaf), 0)

fn test_single_node_height() -> Unit =
  assert_eq(height(insert(Leaf, 42)), 1)

fn test_insert_descending() -> Unit =
  let t = list.fold([2, 1, 2, 3, 1], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 1, 2, 2, 3])

fn test_insert_ascending() -> Unit =
  let t = list.fold([10, 4, 17, 1, 6, 12, 20, 4], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 4, 4, 6, 10, 12, 17, 20])

fn test_insert_large() -> Unit =
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, v))
  assert_eq(height(t), 10)

fn test_insert_large_descending() -> Unit =
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, 32 - v))
  assert_eq(height(t), 10)
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:9:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf =>
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:11:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
11 |     | Node(c, l, x, r) =>
   |     ^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-2.almd:13:9
  in let-in
  here: let left = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let left = insert(l, v)
   |         ^^^
error: Expected pattern at line 14:9 (got Match 'match')
  --> /tmp/dojo-red-black-tree-2.almd:14:9
  here: match (c, left) {
  hint: Valid patterns: _, variable, Type(args), (a, b), [], [a, b], some(x), ok(x), err(x), none, true, false, 42, "text"
   |
14 |         match (c, left) {
   |         ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:52:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
52 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:54:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
54 |     | Node(_, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:60:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
60 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:62:5
  in match
  here: | Node(_, _, _, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
62 |     | Node(_, _, _, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:68:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
68 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:70:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
70 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:72:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
72 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:74:5
  in match
  here: | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
74 |     | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:76:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
76 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:78:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
78 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:80:5
  in match
  here: | Node(Red, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
80 |     | Node(Red, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-2.almd:82:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
82 |     | Node(_, l, x, r) =>
   |     ^

16 error(s) found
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
    | Leaf =>
      Node(Black, Leaf, v, Leaf)
    | Node(c, l, x, r) =>
      if v < x then
        let left = insert(l, v)
        match (c, left) {
          | (Red, Leaf) =>
            Node(Black, left, x, r)
          | (Red, Node(Red, ll, lv, lr)) =>
            Node(Black, Node(Red, ll, lv, lr), x, r)
          | (Red, Node(Black, ll, lv, lr)) =>
            let right = Node(Red, lr, x, Leaf)
            let left = Node(Red, ll, lv, right)
            balance(left)
          | (Black, _) =>
            Node(Black, left, x, r)
        }
      else if v > x then
        let right = insert(r, v)
        match (c, right) {
          | (Red, Leaf) =>
            Node(Black, l, x, right)
          | (Red, Node(Red, rl, rv, rr)) =>
            Node(Black, Node(Red, l, x, rl), rv, rr)
          | (Red, Node(Black, rl, rv, rr)) =>
            let left = Node(Red, Leaf, x, rl)
            let right = Node(Red, rr, rv, Leaf)
            balance(Node(Red, left, x, right))
          | (Black, _) =>
            Node(Black, l, x, right)
        }
      else
        t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    | Leaf =>
      []
    | Node(_, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    | Leaf =>
      0
    | Node(_, _, _, r) =>
      1 + max(height(r), 0)
  }

fn balance(t: Tree) -> Tree =
  match t {
    | Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, r2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
      Node(Black, Node(Red, l, x, r), Node(Red, r1, x1, r2), x2)
    | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
      Node(Black, Node(Red, l, x, Node(Red, r1, x1, r2)), x2, r3)
    | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r2, x2, r3))
    | Node(Red, l, x, r) =>
      Node(Black, l, x, r)
    | Node(_, l, x, r) =>
      t
  }

let Leaf = Leaf

fn test_inorder_sorted() -> Unit =
  assert_eq(inorder(insert(insert(insert(Leaf, 5), 3), 8)), [3, 5, 8])

fn test_empty_tree_height() -> Unit =
  assert_eq(height(Leaf), 0)

fn test_single_node_height() -> Unit =
  assert_eq(height(insert(Leaf, 42)), 1)

fn test_insert_descending() -> Unit =
  let t = list.fold([2, 1, 2, 3, 1], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 1, 2, 2, 3])

fn test_insert_ascending() -> Unit =
  let t = list.fold([10, 4, 17, 1, 6, 12, 20, 4], Leaf, (acc, v) => insert(acc, v))
  assert_eq(inorder(t), [1, 4, 4, 6, 10, 12, 17, 20])

fn test_insert_large() -> Unit =
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, v))
  assert_eq(height(t), 10)

fn test_insert_large_descending() -> Unit =
  let t = list.fold(1...31, Leaf, (acc, v) => insert(acc, 32 - v))
  assert_eq(height(t), 10)
```

**Diagnostic:**

```
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:9:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
  |
9 |     | Leaf =>
  |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:11:5
  in match
  here: | Node(c, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
11 |     | Node(c, l, x, r) =>
   |     ^
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-3.almd:13:9
  in let-in
  here: let left = insert(l, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let left = insert(l, v)
   |         ^^^
error: Expected pattern at line 14:9 (got Match 'match')
  --> /tmp/dojo-red-black-tree-3.almd:14:9
  here: match (c, left) {
  hint: Valid patterns: _, variable, Type(args), (a, b), [], [a, b], some(x), ok(x), err(x), none, true, false, 42, "text"
   |
14 |         match (c, left) {
   |         ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:46:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
46 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:48:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
48 |     | Node(_, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:54:5
  in match
  here: | Leaf =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
54 |     | Leaf =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:56:5
  in match
  here: | Node(_, _, _, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
56 |     | Node(_, _, _, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:62:5
  in match
  here: | Node(Red, Node(Red, l1, x1, l2), x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
62 |     | Node(Red, Node(Red, l1, x1, l2), x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:64:5
  in match
  here: | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
64 |     | Node(Red, l, x, Node(Red, r1, x1, r2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:66:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
66 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:68:5
  in match
  here: | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
68 |     | Node(Red, l, x, Node(Red, r, Node(Red, r1, x1, r2), x2)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:70:5
  in match
  here: | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
70 |     | Node(Red, l, x, Node(Red, Node(Red, r1, x1, r2), x2, r3)) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:72:5
  in match
  here: | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
72 |     | Node(Red, l, x, Node(Red, r, x1, Node(Red, r2, x2, r3))) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:74:5
  in match
  here: | Node(Red, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
74 |     | Node(Red, l, x, r) =>
   |     ^
error: a match arm does not start with '|': it is 'pattern => expr'
  --> /tmp/dojo-red-black-tree-3.almd:76:5
  in match
  here: | Node(_, l, x, r) =>
  hint: Drop the leading `|` (OCaml / Haskell / F#): `match x { 1 => "one", _ => "other" }`. Inside ONE arm, `a | b => expr` matches either pattern.
  try:
      match x { 1 => 2, _ => 3 }
   |
76 |     | Node(_, l, x, r) =>
   |     ^

16 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: a match arm does not start with '|': it is 'pattern => expr'
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
