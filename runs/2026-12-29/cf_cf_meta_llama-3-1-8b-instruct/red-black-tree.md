# red-black-tree

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E012`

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
      else if v < x then
        let t' = insert(r, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, t', x, r)
          Red, Leaf, _ => Node(Red, t', x, r)
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Black, _, _ => balance(Node(Red, t', x, r))
        }
      else
        let t' = insert(l, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, l, x, t')
          Red, Leaf, _ => Node(Red, l, x, t')
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Black, _, _ => balance(Node(Red, l, x, t'))
        }
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Red, Node(Black, l1, x1, l2), x, r)
    Node(Red, Node(Red, l, x, r1), x, r2) =>
      Node(Black, Node(Red, l, x, r1), x, r2)
    Node(Red, Node(Red, l, x, r), x, r2) =>
      Node(Black, Node(Red, l, x, r), x, r2)
    Node(Red, l, x, r) => Node(Black, l, x, r)
    _ => t
  }
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-0.almd:13:9
  in let-in
  here: let t' = insert(r, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let t' = insert(r, v)
   |         ^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-0.almd:34:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
34 |     Leaf => List()
   |             ^^^^
error[E002]: undefined function 'max'
  --> /tmp/dojo-red-black-tree-0.almd:41:29
  in call to max()
  here: Node(_, l, _, r) => 1 + max(height(l), height(r))
  hint: Check the function name
   |
41 |     Node(_, l, _, r) => 1 + max(height(l), height(r))
   |                             ^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-0.almd:49:7
  in match
  here: Node(Black, Node(Red, l, x, r1), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
49 |       Node(Black, Node(Red, l, x, r1), x, r2)
   |       ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-0.almd:51:7
  in match
  here: Node(Black, Node(Red, l, x, r), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
51 |       Node(Black, Node(Red, l, x, r), x, r2)
   |       ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 35 produces it
  --> /tmp/dojo-red-black-tree-0.almd:34:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
34 |     Leaf => List()
   |             ^^^^

6 error(s) found
FAILED: /tmp/dojo-red-black-tree-0.almd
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
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then
        let t' = insert(r, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, t', x, r)
          Red, Leaf, _ => Node(Red, t', x, r)
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Black, _, _ => balance(Node(Red, t', x, r))
        }
      else
        let t' = insert(l, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, l, x, t')
          Red, Leaf, _ => Node(Red, l, x, t')
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Black, _, _ => balance(Node(Red, l, x, t'))
        }
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Red, Node(Black, l1, x1, l2), x, r)
    Node(Red, Node(Red, l, x, r1), x, r2) =>
      Node(Black, Node(Red, l, x, r1), x, r2)
    Node(Red, Node(Red, l, x, r), x, r2) =>
      Node(Black, Node(Red, l, x, r), x, r2)
    Node(Red, l, x, r) => Node(Black, l, x, r)
    _ => t
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-1.almd:13:9
  in let-in
  here: let t' = insert(r, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let t' = insert(r, v)
   |         ^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-1.almd:34:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
34 |     Leaf => List()
   |             ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-1.almd:49:7
  in match
  here: Node(Black, Node(Red, l, x, r1), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
49 |       Node(Black, Node(Red, l, x, r1), x, r2)
   |       ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-1.almd:51:7
  in match
  here: Node(Black, Node(Red, l, x, r), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
51 |       Node(Black, Node(Red, l, x, r), x, r2)
   |       ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 35 produces it
  --> /tmp/dojo-red-black-tree-1.almd:34:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
34 |     Leaf => List()
   |             ^^^^

5 error(s) found
FAILED: /tmp/dojo-red-black-tree-1.almd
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
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then
        let t' = insert(r, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, t', x, r)
          Red, Leaf, _ => Node(Red, t', x, r)
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Black, _, _ => balance(Node(Red, t', x, r))
        }
      else
        let t' = insert(l, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, l, x, t')
          Red, Leaf, _ => Node(Red, l, x, t')
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Black, _, _ => balance(Node(Red, l, x, t'))
        }
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Red, Node(Black, l1, x1, l2), x, r)
    Node(Red, Node(Red, l, x, r1), x, r2) =>
      Node(Black, Node(Red, l, x, r1), x, r2)
    Node(Red, Node(Red, l, x, r), x, r2) =>
      Node(Black, Node(Red, l, x, r), x, r2)
    Node(Red, l, x, r) => Node(Black, l, x, r)
    _ => t
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b

fn list() -> List[Int] = List()

fn list(x: Int) -> List[Int] = List(x)

fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-2.almd:13:9
  in let-in
  here: let t' = insert(r, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
13 |         let t' = insert(r, v)
   |         ^^^
error[E012]: duplicate function 'list'
  at line 61
  in fn list
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
59 | fn list() -> List[Int] = List()
   | ------------------------------- first definition of 'list' here
...
61 | fn list(x: Int) -> List[Int] = List(x)
   | ^
error[E012]: duplicate function 'list'
  at line 63
  in fn list
  here: fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
59 | fn list() -> List[Int] = List()
   | ------------------------------- first definition of 'list' here
...
63 | fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]
   | ^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-2.almd:34:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
34 |     Leaf => List()
   |             ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-2.almd:49:7
  in match
  here: Node(Black, Node(Red, l, x, r1), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
49 |       Node(Black, Node(Red, l, x, r1), x, r2)
   |       ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-2.almd:51:7
  in match
  here: Node(Black, Node(Red, l, x, r), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
51 |       Node(Black, Node(Red, l, x, r), x, r2)
   |       ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-2.almd:59:26
  in call to List()
  here: fn list() -> List[Int] = List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
59 | fn list() -> List[Int] = List()
   |                          ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-2.almd:61:37
  in call to List()
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
61 | fn list(x: Int) -> List[Int] = List(x)
   |                                     ^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 35 produces it
  --> /tmp/dojo-red-black-tree-2.almd:34:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
34 |     Leaf => List()
   |             ^^^^
error[E001]: type mismatch in fn 'list': expected List[Int] but got List
  --> /tmp/dojo-red-black-tree-2.almd:59:26
  in fn 'list'
  here: fn list() -> List[Int] = List()
  hint: Fix the expression type or change the expected type
   |
59 | fn list() -> List[Int] = List()
   |                          ^^^^
error[E001]: type mismatch in fn 'list': expected List[Int] but got List
  --> /tmp/dojo-red-black-tree-2.almd:61:32
  in fn 'list'
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: Fix the expression type or change the expected type
   |
61 | fn list(x: Int) -> List[Int] = List(x)
   |                                ^^^^

11 error(s) found
FAILED: /tmp/dojo-red-black-tree-2.almd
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

fn list() -> List[Int] = List()

fn list(x: Int) -> List[Int] = List(x)

fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]

fn insert(t: Tree, v: Int) -> Tree =
  match t {
    Leaf => Node(Black, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x then t
      else if v < x then
        let t' = insert(r, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, t', x, r)
          Red, Leaf, _ => Node(Red, t', x, r)
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, r)
          Black, _, _ => balance(Node(Red, t', x, r))
        }
      else
        let t' = insert(l, v)
        match c, t'.left, t'.right {
          Red, Leaf, Leaf => Node(Red, l, x, t')
          Red, Leaf, _ => Node(Red, l, x, t')
          Red, _, Leaf => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Red, _, _ => Node(Red, Node(Black, t'.left, x, t'.right), v, l)
          Black, _, _ => balance(Node(Red, l, x, t'))
        }
  }

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(_, l, x, r) => inorder(l) + [x] + inorder(r)
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }

fn balance(t: Tree) -> Tree =
  match t {
    Node(Red, Node(Red, l1, x1, l2), x, r) =>
      Node(Red, Node(Black, l1, x1, l2), x, r)
    Node(Red, Node(Red, l, x, r1), x, r2) =>
      Node(Black, Node(Red, l, x, r1), x, r2)
    Node(Red, Node(Red, l, x, r), x, r2) =>
      Node(Black, Node(Red, l, x, r), x, r2)
    Node(Red, l, x, r) => Node(Black, l, x, r)
    _ => t
  }

fn max(a: Int, b: Int) -> Int =
  if a > b then a else b

fn list(xs: List[Int]) -> List[Int] = xs

fn inorder(t: Tree) -> List[Int] =
  match t {
    Leaf => List()
    Node(_, l, x, r) => list(inorder(l)) + [x] + list(inorder(r))
  }

fn height(t: Tree) -> Int =
  match t {
    Leaf => 0
    Node(_, l, _, r) => 1 + max(height(l), height(r))
  }
```

**Diagnostic:**

```
error: 'let' is not an expression in Almide
  --> /tmp/dojo-red-black-tree-3.almd:19:9
  in let-in
  here: let t' = insert(r, v)
  hint: A `let` is a statement, and Almide has no `let ... in`. To bind a temporary where a value is expected, use a block — its last expression is its value: `{ let x = expr; body }`
  try:
      {
          let x = 1
          x + 1
      }
   |
19 |         let t' = insert(r, v)
   |         ^^^
error[E012]: duplicate function 'list'
  at line 9
  in fn list
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
  |
7 | fn list() -> List[Int] = List()
  | ------------------------------- first definition of 'list' here
...
9 | fn list(x: Int) -> List[Int] = List(x)
  | ^
error[E012]: duplicate function 'list'
  at line 11
  in fn list
  here: fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 7 | fn list() -> List[Int] = List()
   | ------------------------------- first definition of 'list' here
...
11 | fn list(xs: List[Int], x: Int) -> List[Int] = xs + [x]
   | ^
error[E012]: duplicate function 'list'
  at line 65
  in fn list
  here: fn list(xs: List[Int]) -> List[Int] = xs
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 7 | fn list() -> List[Int] = List()
   | ------------------------------- first definition of 'list' here
...
65 | fn list(xs: List[Int]) -> List[Int] = xs
   | ^
error[E012]: duplicate function 'inorder'
  at line 67
  in fn inorder
  here: fn inorder(t: Tree) -> List[Int] =
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
38 | fn inorder(t: Tree) -> List[Int] =
   | ---------------------------------- first definition of 'inorder' here
...
67 | fn inorder(t: Tree) -> List[Int] =
   | ^
error[E012]: duplicate function 'height'
  at line 73
  in fn height
  here: fn height(t: Tree) -> Int =
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
44 | fn height(t: Tree) -> Int =
   | --------------------------------- first definition of 'height' here
...
73 | fn height(t: Tree) -> Int =
   | ^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-3.almd:7:26
  in call to List()
  here: fn list() -> List[Int] = List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
  |
7 | fn list() -> List[Int] = List()
  |                          ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-3.almd:9:37
  in call to List()
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
  |
9 | fn list(x: Int) -> List[Int] = List(x)
  |                                     ^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-3.almd:40:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
40 |     Leaf => List()
   |             ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-3.almd:55:7
  in match
  here: Node(Black, Node(Red, l, x, r1), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
55 |       Node(Black, Node(Red, l, x, r1), x, r2)
   |       ^^^^
error[E014]: unreachable match arm
  --> /tmp/dojo-red-black-tree-3.almd:57:7
  in match
  here: Node(Black, Node(Red, l, x, r), x, r2)
  hint: This arm's pattern is already covered by an earlier arm. Either delete it, or tighten the earlier arm so this one is reachable.
   |
57 |       Node(Black, Node(Red, l, x, r), x, r2)
   |       ^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-3.almd:69:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
69 |     Leaf => List()
   |             ^^^^
error[E004]: list() expects 0 argument(s) but got 1
  --> /tmp/dojo-red-black-tree-3.almd:70:38
  in call to list()
  here: Node(_, l, x, r) => list(inorder(l)) + [x] + list(inorder(r))
  hint: Check the number of arguments
  try:
      // list() takes 0 arg(s) — you passed 1
      list()
   |
70 |     Node(_, l, x, r) => list(inorder(l)) + [x] + list(inorder(r))
   |                                      ^
error[E004]: list() expects 0 argument(s) but got 1
  --> /tmp/dojo-red-black-tree-3.almd:70:63
  in call to list()
  here: Node(_, l, x, r) => list(inorder(l)) + [x] + list(inorder(r))
  hint: Check the number of arguments
  try:
      // list() takes 0 arg(s) — you passed 1
      list()
   |
70 |     Node(_, l, x, r) => list(inorder(l)) + [x] + list(inorder(r))
   |                                                               ^
error[E001]: type mismatch in fn 'list': expected List[Int] but got List
  --> /tmp/dojo-red-black-tree-3.almd:7:26
  in fn 'list'
  here: fn list() -> List[Int] = List()
  hint: Fix the expression type or change the expected type
  |
7 | fn list() -> List[Int] = List()
  |                          ^^^^
error[E001]: type mismatch in fn 'list': expected List[Int] but got List
  --> /tmp/dojo-red-black-tree-3.almd:9:32
  in fn 'list'
  here: fn list(x: Int) -> List[Int] = List(x)
  hint: Fix the expression type or change the expected type
  |
9 | fn list(x: Int) -> List[Int] = List(x)
  |                                ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 41 produces it
  --> /tmp/dojo-red-black-tree-3.almd:40:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
40 |     Leaf => List()
   |             ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 70 produces it
  --> /tmp/dojo-red-black-tree-3.almd:69:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
69 |     Leaf => List()
   |             ^^^^

18 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
  parse error: 'let' is not an expression in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
