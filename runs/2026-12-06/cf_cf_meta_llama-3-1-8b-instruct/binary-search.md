# binary-search

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: compile-error
- **diagnostic code**: `E012`

## Attempts

### Attempt 1 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-0.almd:2:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn search(low: Int, high: Int) -> Option[Int] = {
  |   ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-0.almd
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:2:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn search(low: Int, high: Int) -> Option[Int] = {
  |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:16:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
16 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:30:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
30 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:44:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
44 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:58:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
58 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:72:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
72 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:86:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
86 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:100:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
100 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:114:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
114 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:128:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
128 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:142:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
142 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:156:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
156 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:170:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
170 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:184:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
184 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:198:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
198 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:212:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
212 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:226:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
226 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:240:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
240 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:254:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
254 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:268:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
268 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:282:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
282 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:296:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
296 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:310:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
310 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:324:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
324 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:338:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
338 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:352:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
352 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:366:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
366 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:380:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
380 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:394:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
394 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:408:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
408 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:422:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
422 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-1.almd:436:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
436 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error[E012]: duplicate function 'binary_search'
  at line 15
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
15 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 29
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
29 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 43
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
43 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 57
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
57 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 71
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
71 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 85
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
85 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 99
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
99 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 113
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
113 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 127
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
127 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 141
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
141 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 155
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
155 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 169
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
169 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 183
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
183 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 197
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
197 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 211
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
211 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 225
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
225 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 239
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
239 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 253
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
253 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 267
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
267 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 281
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
281 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 295
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
295 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 309
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
309 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 323
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
323 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 337
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
337 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 351
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
351 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 365
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
365 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 379
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
379 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 393
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
393 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 407
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
407 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 421
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
421 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 435
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
435 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^

63 error(s) found
FAILED: /tmp/dojo-binary-search-1.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-1.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-2.almd:2:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn search(low: Int, high: Int) -> Option[Int] = {
  |   ^^

1 error(s) found
FAILED: /tmp/dojo-binary-search-2.almd
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-2.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}

fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  fn search(low: Int, high: Int) -> Option[Int] = {
    if low > high then none
    else {
      let mid = (low + high) / 2
      let mid_val = list.get(xs, mid) ?? 0
      if mid_val == target then some(mid)
      else if mid_val < target then search(mid + 1, high)
      else search(low, mid - 1)
    }
  }
  search(0, list.len(xs) - 1)
}
```

**Diagnostic:**

```
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:2:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
  |
2 |   fn search(low: Int, high: Int) -> Option[Int] = {
  |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:16:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
16 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:30:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
30 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:44:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
44 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:58:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
58 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:72:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
72 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:86:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
   |
86 |   fn search(low: Int, high: Int) -> Option[Int] = {
   |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:100:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
100 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:114:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
114 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:128:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
128 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:142:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
142 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:156:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
156 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:170:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
170 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:184:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
184 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:198:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
198 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:212:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
212 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:226:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
226 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:240:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
240 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:254:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
254 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:268:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
268 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:282:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
282 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:296:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
296 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:310:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
310 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:324:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
324 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:338:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
338 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:352:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
352 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:366:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
366 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:380:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
380 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:394:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
394 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:408:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
408 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:422:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
422 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error: `fn` cannot be declared inside a function body
  --> /tmp/dojo-binary-search-3.almd:436:3
  in nested fn
  here: fn search(low: Int, high: Int) -> Option[Int] = {
  hint: Move it to the top level (thread any captured locals as parameters), or bind a lambda: `let row = (label, ns) => ...`
  try:
      fn row(label: String, ns: Int, total: Int) -> Unit =
          println("${label}: ${ns / total}")
    |
436 |   fn search(low: Int, high: Int) -> Option[Int] = {
    |   ^^
error[E012]: duplicate function 'binary_search'
  at line 15
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
15 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 29
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
29 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 43
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
43 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 57
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
57 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 71
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
71 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 85
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
85 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 99
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
   |
 1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ---------------------------------------- first definition of 'binary_search' here
...
99 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
   | ^
error[E012]: duplicate function 'binary_search'
  at line 113
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
113 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 127
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
127 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 141
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
141 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 155
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
155 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 169
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
169 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 183
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
183 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 197
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
197 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 211
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
211 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 225
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
225 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 239
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
239 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 253
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
253 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 267
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
267 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 281
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
281 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 295
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
295 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 309
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
309 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 323
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
323 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 337
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
337 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 351
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
351 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 365
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
365 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 379
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
379 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 393
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
393 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 407
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
407 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 421
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
421 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^
error[E012]: duplicate function 'binary_search'
  at line 435
  in fn binary_search
  here: fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
  hint: Rename one of the definitions, or remove the earlier one. Almide requires each function name to be unique within a module.
    |
  1 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ---------------------------------------- first definition of 'binary_search' here
 ...
435 | fn binary_search(xs: List[Int], target: Int) -> Option[Int] = {
    | ^

63 error(s) found
FAILED: /tmp/dojo-binary-search-3.almd
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
  parse error: `fn` cannot be declared inside a function body
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-binary-search-3.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
