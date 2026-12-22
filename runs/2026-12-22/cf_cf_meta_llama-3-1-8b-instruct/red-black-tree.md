# red-black-tree

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E014`

## Attempts

### Attempt 1 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))

  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, Node(Red, r2, x, Leaf))
    Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
    Node(Red, l, x, r) => Node(Red, l, x, r)
    _ => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-0.almd:24:7
  in match
  here: Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
24 |       Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
   |       ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-0.almd:31:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
31 |     Leaf => List()
   |             ^^^^
error[E002]: undefined function 'max'
  --> /tmp/dojo-red-black-tree-0.almd:38:29
  in call to max()
  here: Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Check the function name
   |
38 |     Node(_, l, _, r) => 1 + max(height(l), height(r))
   |                             ^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 32 produces it
  --> /tmp/dojo-red-black-tree-0.almd:31:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
31 |     Leaf => List()
   |             ^^^^

4 error(s) found
FAILED: /tmp/dojo-red-black-tree-0.almd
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
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, Node(Red, r2, x, Leaf))
    Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
    Node(Red, l, x, r) => Node(Red, l, x, r)
    _ => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + int.max(height(l), height(r))
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b
```

**Diagnostic:**

```
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-1.almd:23:7
  in match
  here: Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
23 |       Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
   |       ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-1.almd:30:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
30 |     Leaf => List()
   |             ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 31 produces it
  --> /tmp/dojo-red-black-tree-1.almd:30:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
30 |     Leaf => List()
   |             ^^^^

3 error(s) found
FAILED: /tmp/dojo-red-black-tree-1.almd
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
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, Node(Red, r2, x, Leaf))
    Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
    Node(Red, l, x, r) => Node(Red, l, x, r)
    _ => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => list.empty()
    Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + int.max(height(l), height(r))
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b
```

**Diagnostic:**

```
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-2.almd:23:7
  in match
  here: Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
23 |       Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
   |       ^^^^
error[E002]: undefined function 'list.empty'
  --> /tmp/dojo-red-black-tree-2.almd:30:13
  in call to list.empty()
  here: Leaf => list.empty()
  hint: Did you mean `[] (empty list literal)`?
   |
30 |     Leaf => list.empty()
   |             ^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-red-black-tree-2.almd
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
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then balance(Node(Red, l, v, Node(c, Leaf, x, r)))
      else balance(Node(Red, Node(c, l, x, Leaf), v, r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Black, Node(Red, l1, x1, l2), x, r)
    Node(Red, l, x, Node(Red, r1, x1, r2)) =>
      Node(Black, Node(Red, l, x, r1), x1, Node(Red, r2, x, Leaf))
    Node(Red, l, x, Node(Red, r, x1, r1)) =>
      Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
    Node(Red, l, x, r) => Node(Red, l, x, r)
    _ => t
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => []
    Node(c, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + int.max(height(l), height(r))
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b
```

**Diagnostic:**

```
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-3.almd:23:7
  in match
  here: Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
23 |       Node(Black, Node(Red, l, x, r), x1, Node(Red, r1, x, Leaf))
   |       ^^^^

1 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
Compile error for /tmp/dojo-red-black-tree-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
