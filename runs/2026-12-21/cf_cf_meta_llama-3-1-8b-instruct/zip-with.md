# zip-with

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E012`

## Attempts

### Attempt 1 (FAIL)

```almide
fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  match (list.zip(xs, ys), list.len(xs)) {
    (some((x, y)), _) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
    (none, _) => list.nil()
  }
}
```

**Diagnostic:**

```
error[E010]: non-exhaustive match: missing ([], _), ([(_, _), ..], _)
  --> /tmp/dojo-zip-with-0.almd:2:37
  in match
  here: match (list.zip(xs, ys), list.len(xs)) {
  hint: add arms for ([], _), ([(_, _), ..], _):
  ([], arg1) => _
  ([(arg1, arg2), ..], arg3) => _
Or use `_ => todo()` to compile incrementally.
  |
2 |   match (list.zip(xs, ys), list.len(xs)) {
  |                                     ^^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-0.almd:2:37
  in match pattern
  here: match (list.zip(xs, ys), list.len(xs)) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match (list.zip(xs, ys), list.len(xs)) {
  |                                     ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-0.almd:3:26
  in call to list.cons()
  here: (some((x, y)), _) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: Did you mean `list.count`?
  try:
      list.count
  |
3 |     (some((x, y)), _) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                          ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-0.almd:3:90
  in match pattern
  here: (some((x, y)), _) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
3 |     (some((x, y)), _) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                                                                                          ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-0.almd:4:18
  in call to list.nil()
  here: (none, _) => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
  |
4 |     (none, _) => list.nil()
  |                  ^^^^^^^^

5 error(s) found
FAILED: /tmp/dojo-zip-with-0.almd
Compile error for /tmp/dojo-zip-with-0.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  match (list.zip(xs, ys)) {
    some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
    none => list.nil()
  }
}
```

**Diagnostic:**

```
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-1.almd:2:23
  in match pattern
  here: match (list.zip(xs, ys)) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match (list.zip(xs, ys)) {
  |                       ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-1.almd:3:21
  in call to list.cons()
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: Did you mean `list.count`?
  try:
      list.count
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-1.almd:3:85
  in match pattern
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                                                                                     ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-1.almd:4:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
  |
4 |     none => list.nil()
  |             ^^^^^^^^

4 error(s) found
FAILED: /tmp/dojo-zip-with-1.almd
Compile error for /tmp/dojo-zip-with-1.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  match list.zip(xs, ys) {
    some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
    none => list.nil()
  }
}

fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  list.cons(x, xs)
}

fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
  match (list.zip(xs, ys)) {
    some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
    none => list.nil()
  }
}

fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  list.map(list_zip(xs, ys), (x, y) => f(x, y))
}
```

**Diagnostic:**

```
error[E012]: duplicate function 'zip_with'
  at line 19
  in fn zip_with
  here: fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ----------------------------------- first definition of 'zip_with' here
...
19 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-2.almd:2:22
  in match pattern
  here: match list.zip(xs, ys) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match list.zip(xs, ys) {
  |                      ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-2.almd:3:21
  in call to list.cons()
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: Did you mean `list.count`?
  try:
      list.count
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-2.almd:3:85
  in match pattern
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                                                                                     ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-2.almd:4:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
  |
4 |     none => list.nil()
  |             ^^^^^^^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-2.almd:9:3
  in call to list.cons()
  here: list.cons(x, xs)
  hint: Did you mean `list.count`?
  try:
      list.count
  |
9 |   list.cons(x, xs)
  |   ^^^^^^^^^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-2.almd:13:23
  in match pattern
  here: match (list.zip(xs, ys)) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
13 |   match (list.zip(xs, ys)) {
   |                       ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-2.almd:14:21
  in call to list.cons()
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: Did you mean `list.count`?
  try:
      list.count
   |
14 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-2.almd:14:80
  in match pattern
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
14 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                                                                                ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-2.almd:15:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
   |
15 |     none => list.nil()
   |             ^^^^^^^^

10 error(s) found
FAILED: /tmp/dojo-zip-with-2.almd
Compile error for /tmp/dojo-zip-with-2.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  match list.zip(xs, ys) {
    some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
    none => list.nil()
  }
}

fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  list.cons(x, xs)
}

fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
  match (list.zip(xs, ys)) {
    some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
    none => list.nil()
  }
}

fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  list.map(list_zip(xs, ys), (x, y) => f(x, y))
}

fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  list.cons(x, xs)
}

fn list_nil() -> List[Int] = {
  list.nil()
}

fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  list.cons(x, xs)
}

fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
  match (list.zip(xs, ys)) {
    some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
    none => list.nil()
  }
}

fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  match list.zip(xs, ys) {
    some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
    none => list.nil()
  }
}
```

**Diagnostic:**

```
error[E012]: duplicate function 'zip_with'
  at line 19
  in fn zip_with
  here: fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ----------------------------------- first definition of 'zip_with' here
...
19 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ^
error[E012]: duplicate function 'list_cons'
  at line 23
  in fn list_cons
  here: fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 8 | fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
   | ------------------------------------ first definition of 'list_cons' here
...
23 | fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
   | ^
error[E012]: duplicate function 'list_cons'
  at line 31
  in fn list_cons
  here: fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 8 | fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
   | ------------------------------------ first definition of 'list_cons' here
...
31 | fn list_cons(x: Int, xs: List[Int]) -> List[Int] = {
   | ^
error[E012]: duplicate function 'list_zip'
  at line 35
  in fn list_zip
  here: fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
12 | fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
   | ----------------------------------- first definition of 'list_zip' here
...
35 | fn list_zip(xs: List[Int], ys: List[Int]) -> List[(Int, Int)] = {
   | ^
error[E012]: duplicate function 'zip_with'
  at line 42
  in fn zip_with
  here: fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ----------------------------------- first definition of 'zip_with' here
...
42 | fn zip_with(xs: List[Int], ys: List[Int], f: (Int, Int) -> Int) -> List[Int] = {
   | ^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:2:22
  in match pattern
  here: match list.zip(xs, ys) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
2 |   match list.zip(xs, ys) {
  |                      ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:3:21
  in call to list.cons()
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: Did you mean `list.count`?
  try:
      list.count
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:3:85
  in match pattern
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
  |
3 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  |                                                                                     ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-3.almd:4:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
  |
4 |     none => list.nil()
  |             ^^^^^^^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:9:3
  in call to list.cons()
  here: list.cons(x, xs)
  hint: Did you mean `list.count`?
  try:
      list.count
  |
9 |   list.cons(x, xs)
  |   ^^^^^^^^^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:13:23
  in match pattern
  here: match (list.zip(xs, ys)) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
13 |   match (list.zip(xs, ys)) {
   |                       ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:14:21
  in call to list.cons()
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: Did you mean `list.count`?
  try:
      list.count
   |
14 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:14:80
  in match pattern
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
14 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                                                                                ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-3.almd:15:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
   |
15 |     none => list.nil()
   |             ^^^^^^^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:24:3
  in call to list.cons()
  here: list.cons(x, xs)
  hint: Did you mean `list.count`?
  try:
      list.count
   |
24 |   list.cons(x, xs)
   |   ^^^^^^^^^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-3.almd:28:3
  in call to list.nil()
  here: list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
   |
28 |   list.nil()
   |   ^^^^^^^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:32:3
  in call to list.cons()
  here: list.cons(x, xs)
  hint: Did you mean `list.count`?
  try:
      list.count
   |
32 |   list.cons(x, xs)
   |   ^^^^^^^^^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:36:23
  in match pattern
  here: match (list.zip(xs, ys)) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
36 |   match (list.zip(xs, ys)) {
   |                       ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:37:21
  in call to list.cons()
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: Did you mean `list.count`?
  try:
      list.count
   |
37 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:37:80
  in match pattern
  here: some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
37 |     some((x, y)) => list.cons((x, y), list_zip(list.drop(xs, 1), list.drop(ys, 1)))
   |                                                                                ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-3.almd:38:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
   |
38 |     none => list.nil()
   |             ^^^^^^^^
error: pattern `some(..)` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:43:22
  in match pattern
  here: match list.zip(xs, ys) {
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
43 |   match list.zip(xs, ys) {
   |                      ^^
error[E002]: undefined function 'list.cons'
  --> /tmp/dojo-zip-with-3.almd:44:21
  in call to list.cons()
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: Did you mean `list.count`?
  try:
      list.count
   |
44 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
   |                     ^^^^^^^^^
error: pattern `none` cannot match List[(Int, Int)] — the subject is not an Option
  --> /tmp/dojo-zip-with-3.almd:44:85
  in match pattern
  here: some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
  hint: the value is already a plain List[(Int, Int)]. If it comes from an effect-fn call, its `!` already unwrapped it — use the value directly, or replace the `!` with `?? <default>` on that call for a fallback
   |
44 |     some((x, y)) => list.cons(f(x, y), zip_with(list.drop(xs, 1), list.drop(ys, 1), f))
   |                                                                                     ^
error[E002]: undefined function 'list.nil'
  --> /tmp/dojo-zip-with-3.almd:45:13
  in call to list.nil()
  here: none => list.nil()
  hint: Did you mean `list.all`?
  try:
      list.all
   |
45 |     none => list.nil()
   |             ^^^^^^^^

25 error(s) found
FAILED: /tmp/dojo-zip-with-3.almd
Compile error for /tmp/dojo-zip-with-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
