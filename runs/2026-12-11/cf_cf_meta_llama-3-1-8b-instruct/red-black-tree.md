# red-black-tree

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E010`

## Attempts

### Attempt 1 (FAIL)

```almide
type Color = | Red | Black

type Tree =
  | Leaf
  | Node(Color, Tree, Int, Tree)

fn insert(t: Tree, v: Int) -> Tree {
  match t {
    Leaf => Node(Red, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x {
        Node(c, l, x, r)
      } else if v < x {
        let left = insert(l, v)
        balance(left, Node(c, left, x, r))
      } else {
        let right = insert(r, v)
        balance(Node(c, l, x, right), right)
      }
  }
}

fn balance(t: Tree, new_node: Tree) -> Tree {
  match t {
    Leaf => new_node
    Node(Red, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            match l {
              Leaf => Node(Black, new_node, x, r)
              Node(Red, left_l, left_x, left_r) =>
                if left_x < new_x {
                  Node(Red, Node(Black, left_l, left_x, left_r), x, r)
                } else {
                  Node(Red, left_l, left_x, Node(Black, new_node, new_x, left_r))
                }
            }
          } else {
            match r {
              Leaf => Node(Black, l, x, new_node)
              Node(Red, right_l, right_x, right_r) =>
                if new_x < right_x {
                  Node(Red, Node(Black, l, x, right_l), new_node, right_r)
                } else {
                  Node(Red, Node(Black, l, x, right_l), right_x, Node(Black, new_node, new_x, right_r))
                }
            }
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
    Node(Black, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            Node(Red, new_node, x, r)
          } else {
            Node(Red, l, x, new_node)
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
  }
}

fn inorder(t: Tree) -> List[Int] {
  match t {
    Leaf => List()
    Node(c, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }
}

fn height(t: Tree) -> Int {
  match t {
    Leaf => 0
    Node(_, l, _, r) =>
      1 + max(height(l), height(r))
  }
}
```

**Diagnostic:**

```
error: Missing '=' before function body at line 7:36
  --> /tmp/dojo-red-black-tree-0.almd:7:36
  here: fn insert(t: Tree, v: Int) -> Tree {
  hint: Almide requires '=' before the body. Write: fn insert(...) -> Type = { ... }
  |
7 | fn insert(t: Tree, v: Int) -> Tree {
  |                                    ^
error: Missing '=' before function body at line 23:45
  --> /tmp/dojo-red-black-tree-0.almd:23:45
  here: fn balance(t: Tree, new_node: Tree) -> Tree {
  hint: Almide requires '=' before the body. Write: fn balance(...) -> Type = { ... }
   |
23 | fn balance(t: Tree, new_node: Tree) -> Tree {
   |                                             ^
error: Missing '=' before function body at line 67:34
  --> /tmp/dojo-red-black-tree-0.almd:67:34
  here: fn inorder(t: Tree) -> List[Int] {
  hint: Almide requires '=' before the body. Write: fn inorder(...) -> Type = { ... }
   |
67 | fn inorder(t: Tree) -> List[Int] {
   |                                  ^
error: Missing '=' before function body at line 75:27
  --> /tmp/dojo-red-black-tree-0.almd:75:27
  here: fn height(t: Tree) -> Int {
  hint: Almide requires '=' before the body. Write: fn height(...) -> Type = { ... }
   |
75 | fn height(t: Tree) -> Int {
   |                           ^

4 error(s) found
FAILED: /tmp/dojo-red-black-tree-0.almd
  parse error: Missing '=' before function body at line 7:36
  parse error: Missing '=' before function body at line 23:45
  parse error: Missing '=' before function body at line 67:34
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

fn insert(t: Tree, v: Int) -> Tree = {
  match t {
    Leaf => Node(Red, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x {
        Node(c, l, x, r)
      } else if v < x {
        let left = insert(l, v)
        balance(left, Node(c, left, x, r))
      } else {
        let right = insert(r, v)
        balance(Node(c, l, x, right), right)
      }
  }
}

fn balance(t: Tree, new_node: Tree) -> Tree = {
  match t {
    Leaf => new_node
    Node(Red, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            match l {
              Leaf => Node(Black, new_node, x, r)
              Node(Red, left_l, left_x, left_r) =>
                if left_x < new_x {
                  Node(Red, Node(Black, left_l, left_x, left_r), x, r)
                } else {
                  Node(Red, left_l, left_x, Node(Black, new_node, new_x, left_r))
                }
            }
          } else {
            match r {
              Leaf => Node(Black, l, x, new_node)
              Node(Red, right_l, right_x, right_r) =>
                if new_x < right_x {
                  Node(Red, Node(Black, l, x, right_l), new_node, right_r)
                } else {
                  Node(Red, Node(Black, l, x, right_l), right_x, Node(Black, new_node, new_x, right_r))
                }
            }
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
    Node(Black, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            Node(Red, new_node, x, r)
          } else {
            Node(Red, l, x, new_node)
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
  }
}

fn inorder(t: Tree) -> List[Int] = {
  match t {
    Leaf => List()
    Node(c, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }
}

fn height(t: Tree) -> Int = {
  match t {
    Leaf => 0
    Node(_, l, _, r) =>
      1 + max(height(l), height(r))
  }
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:11:17
  in if
  here: if v == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |       if v == x {
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:13:23
  in if
  here: } else if v < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
13 |       } else if v < x {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:29:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
29 |           if new_x < x {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:33:35
  in if
  here: if left_x < new_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
33 |                 if left_x < new_x {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:43:36
  in if
  here: if new_x < right_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
43 |                 if new_x < right_x {
   |                                    ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-1.almd:56:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
56 |           if new_x < x {
   |                        ^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-1.almd:27:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
27 |       match new_node {
   |             ^^^^^^^^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-1.almd:30:19
  in match
  here: match l {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
30 |             match l {
   |                   ^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-1.almd:40:19
  in match
  here: match r {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
40 |             match r {
   |                   ^
error[E005]: Node() argument 3 expects Int but got Tree
  --> /tmp/dojo-red-black-tree-1.almd:44:67
  in constructor Node()
  here: Node(Red, Node(Black, l, x, right_l), new_node, right_r)
  hint: Node(Color, Tree, Int, Tree) expects argument #3 to be Int, got Tree
   |
44 |                   Node(Red, Node(Black, l, x, right_l), new_node, right_r)
   |                                                                   ^^^^^^^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-1.almd:54:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
54 |       match new_node {
   |             ^^^^^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-1.almd:69:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
69 |     Leaf => List()
   |             ^^^^
error[E002]: undefined function 'max'
  --> /tmp/dojo-red-black-tree-1.almd:79:11
  in call to max()
  here: 1 + max(height(l), height(r))
  hint: Check the function name
   |
79 |       1 + max(height(l), height(r))
   |           ^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 71 produces it
  --> /tmp/dojo-red-black-tree-1.almd:69:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
69 |     Leaf => List()
   |             ^^^^

14 error(s) found
FAILED: /tmp/dojo-red-black-tree-1.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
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

fn insert(t: Tree, v: Int) -> Tree = {
  match t {
    Leaf => Node(Red, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x {
        Node(c, l, x, r)
      } else if v < x {
        let left = insert(l, v)
        balance(left, Node(Red, left, x, r))
      } else {
        let right = insert(r, v)
        balance(Node(Red, l, x, right), right)
      }
  }
}

fn balance(t: Tree, new_node: Tree) -> Tree = {
  match t {
    Leaf => new_node
    Node(Red, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            match l {
              Leaf => Node(Black, new_node, x, r)
              Node(Red, left_l, left_x, left_r) =>
                if left_x < new_x {
                  Node(Red, Node(Black, left_l, left_x, left_r), x, r)
                } else {
                  Node(Red, left_l, left_x, Node(Black, new_node, new_x, left_r))
                }
            }
          } else {
            match r {
              Leaf => Node(Black, l, x, new_node)
              Node(Red, right_l, right_x, right_r) =>
                if new_x < right_x {
                  Node(Red, Node(Black, l, x, right_l), new_node, right_r)
                } else {
                  Node(Red, Node(Black, l, x, right_l), right_x, Node(Black, new_node, new_x, right_r))
                }
            }
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
    Node(Black, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            Node(Red, new_node, x, r)
          } else {
            Node(Red, l, x, new_node)
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
  }
}

fn inorder(t: Tree) -> List[Int] = {
  match t {
    Leaf => List()
    Node(c, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }
}

fn height(t: Tree) -> Int = {
  match t {
    Leaf => 0
    Node(_, l, _, r) =>
      1 + int.max(height(l), height(r))
  }
}

fn balance(t: Tree, new_node: Tree) -> Tree = {
  match t {
    Leaf => new_node
    Node(Red, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            match l {
              Leaf => Node(Black, new_node, x, r)
              Node(Red, left_l, left_x, left_r) =>
                if left_x < new_x {
                  Node(Red, Node(Black, left_l, left_x, left_r), x, r)
                } else {
                  Node(Red, left_l, left_x, Node(Black, new_node, new_x, left_r))
                }
            }
          } else {
            match r {
              Leaf => Node(Black, l, x, new_node)
              Node(Red, right_l, right_x, right_r) =>
                if new_x < right_x {
                  Node(Red, Node(Black, l, x, right_l), new_node, right_r)
                } else {
                  Node(Red, Node(Black, l, x, right_l), right_x, Node(Black, new_node, new_x, right_r))
                }
            }
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
    Node(Black, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            Node(Red, new_node, x, r)
          } else {
            Node(Red, l, x, new_node)
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
  }
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:11:17
  in if
  here: if v == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |       if v == x {
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:13:23
  in if
  here: } else if v < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
13 |       } else if v < x {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:29:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
29 |           if new_x < x {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:33:35
  in if
  here: if left_x < new_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
33 |                 if left_x < new_x {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:43:36
  in if
  here: if new_x < right_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
43 |                 if new_x < right_x {
   |                                    ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:56:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
56 |           if new_x < x {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:89:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
89 |           if new_x < x {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:93:35
  in if
  here: if left_x < new_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
93 |                 if left_x < new_x {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:103:36
  in if
  here: if new_x < right_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
103 |                 if new_x < right_x {
    |                                    ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-2.almd:116:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
    |
116 |           if new_x < x {
    |                        ^
error[E012]: duplicate function 'balance'
  at line 83
  in fn balance
  here: fn balance(t: Tree, new_node: Tree) -> Tree = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
23 | fn balance(t: Tree, new_node: Tree) -> Tree = {
   | ---------------------------------- first definition of 'balance' here
...
83 | fn balance(t: Tree, new_node: Tree) -> Tree = {
   | ^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-2.almd:27:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
27 |       match new_node {
   |             ^^^^^^^^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-2.almd:30:19
  in match
  here: match l {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
30 |             match l {
   |                   ^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-2.almd:40:19
  in match
  here: match r {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
40 |             match r {
   |                   ^
error[E005]: Node() argument 3 expects Int but got Tree
  --> /tmp/dojo-red-black-tree-2.almd:44:67
  in constructor Node()
  here: Node(Red, Node(Black, l, x, right_l), new_node, right_r)
  hint: Node(Color, Tree, Int, Tree) expects argument #3 to be Int, got Tree
   |
44 |                   Node(Red, Node(Black, l, x, right_l), new_node, right_r)
   |                                                                   ^^^^^^^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-2.almd:54:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
54 |       match new_node {
   |             ^^^^^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-2.almd:69:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
69 |     Leaf => List()
   |             ^^^^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-2.almd:87:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
87 |       match new_node {
   |             ^^^^^^^^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-2.almd:90:19
  in match
  here: match l {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
90 |             match l {
   |                   ^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-2.almd:100:19
  in match
  here: match r {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
    |
100 |             match r {
    |                   ^
error[E005]: Node() argument 3 expects Int but got Tree
  --> /tmp/dojo-red-black-tree-2.almd:104:67
  in constructor Node()
  here: Node(Red, Node(Black, l, x, right_l), new_node, right_r)
  hint: Node(Color, Tree, Int, Tree) expects argument #3 to be Int, got Tree
    |
104 |                   Node(Red, Node(Black, l, x, right_l), new_node, right_r)
    |                                                                   ^^^^^^^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-2.almd:114:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
    |
114 |       match new_node {
    |             ^^^^^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 71 produces it
  --> /tmp/dojo-red-black-tree-2.almd:69:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
69 |     Leaf => List()
   |             ^^^^

23 error(s) found
FAILED: /tmp/dojo-red-black-tree-2.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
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

fn insert(t: Tree, v: Int) -> Tree = {
  match t {
    Leaf => Node(Red, Leaf, v, Leaf)
    Node(c, l, x, r) =>
      if v == x {
        Node(c, l, x, r)
      } else if v < x {
        let left = insert(l, v)
        balance(left, Node(Red, left, x, r))
      } else {
        let right = insert(r, v)
        balance(Node(Red, l, x, right), right)
      }
  }
}

fn balance(t: Tree, new_node: Tree) -> Tree = {
  match t {
    Leaf => new_node
    Node(Red, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            match l {
              Leaf => Node(Black, new_node, x, r)
              Node(Red, left_l, left_x, left_r) =>
                if left_x < new_x {
                  Node(Red, Node(Black, left_l, left_x, left_r), x, r)
                } else {
                  Node(Red, left_l, left_x, Node(Black, new_node, new_x, left_r))
                }
            }
          } else {
            match r {
              Leaf => Node(Black, l, x, new_node)
              Node(Red, right_l, right_x, right_r) =>
                if new_x < right_x {
                  Node(Red, Node(Black, l, x, right_l), new_node, right_r)
                } else {
                  Node(Red, Node(Black, l, x, right_l), right_x, Node(Black, new_node, new_x, right_r))
                }
            }
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
    Node(Black, l, x, r) =>
      match new_node {
        Node(Red, new_l, new_x, new_r) =>
          if new_x < x {
            Node(Red, new_node, x, r)
          } else {
            Node(Red, l, x, new_node)
          }
        Node(Black, new_l, new_x, new_r) =>
          Node(Black, new_l, new_x, new_r)
      }
  }
}

fn inorder(t: Tree) -> List[Int] = {
  match t {
    Leaf => List()
    Node(c, l, x, r) =>
      inorder(l) + [x] + inorder(r)
  }
}

fn height(t: Tree) -> Int = {
  match t {
    Leaf => 0
    Node(_, l, _, r) =>
      1 + int.max(height(l), height(r))
  }
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:11:17
  in if
  here: if v == x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
11 |       if v == x {
   |                 ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:13:23
  in if
  here: } else if v < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
13 |       } else if v < x {
   |                       ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:29:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
29 |           if new_x < x {
   |                        ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:33:35
  in if
  here: if left_x < new_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
33 |                 if left_x < new_x {
   |                                   ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:43:36
  in if
  here: if new_x < right_x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
43 |                 if new_x < right_x {
   |                                    ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-red-black-tree-3.almd:56:24
  in if
  here: if new_x < x {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
56 |           if new_x < x {
   |                        ^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-3.almd:27:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
27 |       match new_node {
   |             ^^^^^^^^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-3.almd:30:19
  in match
  here: match l {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
30 |             match l {
   |                   ^
error[E010]: non-exhaustive match: missing Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _))
  --> /tmp/dojo-red-black-tree-3.almd:40:19
  in match
  here: match r {
  hint: add arms for Node(Black, Leaf, _, Leaf), Node(Black, Node(_, _, _, _), _, Leaf), Node(Black, Leaf, _, Node(_, _, _, _)):
  Node(Black, Leaf, arg1, Leaf) => _
  Node(Black, Node(arg1, arg2, arg3, arg4), arg5, Leaf) => _
  Node(Black, Leaf, arg1, Node(arg2, arg3, arg4, arg5)) => _
Or use `_ => todo()` to compile incrementally.
   |
40 |             match r {
   |                   ^
error[E005]: Node() argument 3 expects Int but got Tree
  --> /tmp/dojo-red-black-tree-3.almd:44:67
  in constructor Node()
  here: Node(Red, Node(Black, l, x, right_l), new_node, right_r)
  hint: Node(Color, Tree, Int, Tree) expects argument #3 to be Int, got Tree
   |
44 |                   Node(Red, Node(Black, l, x, right_l), new_node, right_r)
   |                                                                   ^^^^^^^
error[E010]: non-exhaustive match: missing Leaf
  --> /tmp/dojo-red-black-tree-3.almd:54:13
  in match
  here: match new_node {
  hint: add arms for Leaf:
  Leaf => _
Or use `_ => todo()` to compile incrementally.
   |
54 |       match new_node {
   |             ^^^^^^^^
error[E003]: unknown type or constructor 'List' in call position
  --> /tmp/dojo-red-black-tree-3.almd:69:13
  in call to List()
  here: Leaf => List()
  hint: No type, variant constructor, or opaque alias named 'List' is in scope. Check the spelling or add the missing import.
   |
69 |     Leaf => List()
   |             ^^^^
error[E001]: type mismatch in match arm: expected List[Int] but got List — List[Int] is the declared return type, and the arm at line 71 produces it
  --> /tmp/dojo-red-black-tree-3.almd:69:13
  in match arm
  here: Leaf => List()
  hint: All match arms must share the same type. Change the mismatched arm to return the same type as the others, or change the first arm
   |
69 |     Leaf => List()
   |             ^^^^

13 error(s) found
FAILED: /tmp/dojo-red-black-tree-3.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-red-black-tree-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
