# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: type-error
- **diagnostic code**: `E002`

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt = list.get(xs, mid)
    opt ?? default
    if list.get(xs, mid) == target then some(mid)
    else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error[E003]: undefined variable 'default'
  --> /tmp/dojo-binary-search-0.almd:9:12
  in variable default
  here: opt ?? default
  hint: Check the variable name
  |
9 |     opt ?? default
  |            ^^^^^^^
error[E037]: operator '==' compares Option[Int] with Int
  --> /tmp/dojo-binary-search-0.almd:10:29
  in operator ==
  here: if list.get(xs, mid) == target then some(mid)
  hint: Unwrap the Option operand first (`?? fallback`, or `match` on some/none) — or compare two Options
   |
10 |     if list.get(xs, mid) == target then some(mid)
   |                             ^^^^^^
error[E030]: operator '<' is not defined for Option[Int] — ordering applies to Int, Float, String, and Bool
  --> /tmp/dojo-binary-search-0.almd:11:33
  in operator <
  here: else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Compare scalar fields explicitly, or use list.sort / list.min / list.max for ordered collections
   |
11 |     else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
   |                                 ^^^^^^
error[E037]: operator '<' compares Option[Int] with Int
  at line 11
  in operator <
  here: else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
  hint: A comparison relates two values of the same type, and nothing converts one side implicitly — convert one side explicitly (`int.to_string(n)`, `int.parse(s)`, `float.from(n)`, `<type>.from(x)` for a sized width), or compare the parts you mean
   |
11 |     else if list.get(xs, mid) < target then binary_search(list.drop(xs, mid + 1), target)
   |             ^

4 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
Compile error for /tmp/dojo-binary-search-0.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt = list.get(xs, mid)
    opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) && opt.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-binary-search-1.almd:11:28
  in operator
  here: else if opt == some(_) && opt.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
11 |     else if opt == some(_) && opt.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
   |                            ^^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-binary-search-1.almd:11:31
  in method call .unwrap()
  here: else if opt == some(_) && opt.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
11 |     else if opt == some(_) && opt.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
   |                               ^^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt = list.get(xs, mid)
    opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) then {
      let next = list.get(xs, mid + 1)
      if next == some(_) && next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
      else binary_search(list.drop(xs, 0), target)
    }
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error: '&&' is not valid in Almide
  --> /tmp/dojo-binary-search-2.almd:13:26
  in operator
  here: if next == some(_) && next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Use 'and' for logical AND. Example: if a and b then ...
  try:
      a and b
   |
13 |       if next == some(_) && next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
   |                          ^^
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-binary-search-2.almd:13:29
  in method call .unwrap()
  here: if next == some(_) && next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
13 |       if next == some(_) && next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
   |                             ^^^^^^^^^^^^^

2 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: '&&' is not valid in Almide
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  let len = list.len(xs)
  if len == 0 then none
  else {
    let low = 0
    let high = len - 1
    let mid = (low + high) / 2
    let opt = list.get(xs, mid)
    opt ?? 0
    if opt == some(target) then some(mid)
    else if opt == some(_) then {
      let next = list.get(xs, mid + 1)
      next ?? 0
      if next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
      else binary_search(list.drop(xs, 0), target)
    }
    else binary_search(list.drop(xs, 0), target)
  }
}
```

**Diagnostic:**

```
error[E002]: undefined method 'unwrap' on option
  --> /tmp/dojo-binary-search-3.almd:14:10
  in method call .unwrap()
  here: if next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
  hint: Almide doesn't use method-call syntax. Write `option.<fn>(x)` (or `x |> option.<fn>`) — there is no method `unwrap` on `option`. Run `almide explain E002` for examples.
   |
14 |       if next.unwrap() < target then binary_search(list.drop(xs, mid + 1), target)
   |          ^^^^^^^^^^^^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
Compile error for /tmp/dojo-binary-search-3.almd:
compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
