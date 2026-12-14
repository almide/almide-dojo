# settle-health

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 1
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn check_net(code: Int) -> Result[Int, String] = {
  if code == 200 {
    ok(code)
  } else {
    err("net down")
  }
}

fn check_disk(free: Int) -> Result[Int, String] = {
  if free > 10 {
    ok(free)
  } else {
    err("disk full")
  }
}

effect fn health(code: Int, free: Int) -> String = {
  let (net, disk) = fan.settle {
    check_net(code)
    check_disk(free)
  };

  match (net, disk) {
    (ok(_), ok(_)) => "healthy",
    (err(_), ok(_)) => "net degraded",
    (ok(_), err(_)) => "disk degraded",
    (err(_), err(_)) => "down"
  }
}
```

**Diagnostic:**

```
error: if requires 'then', not a brace block
  --> /tmp/dojo-settle-health-0.almd:2:18
  in if
  here: if code == 200 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
  |
2 |   if code == 200 {
  |                  ^
error: if requires 'then', not a brace block
  --> /tmp/dojo-settle-health-0.almd:10:16
  in if
  here: if free > 10 {
  hint: Write `if cond then a else b`. Braces make a block value: `if cond then { … } else { … }`.
  try:
      if x > 0 then 1 else 2
   |
10 |   if free > 10 {
   |                ^

2 error(s) found
FAILED: /tmp/dojo-settle-health-0.almd
  parse error: if requires 'then', not a brace block
  parse error: if requires 'then', not a brace block
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-settle-health-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (PASS)

```almide
fn check_net(code: Int) -> Result[Int, String] = {
  if code == 200 then ok(code) else err("net down")
}

fn check_disk(free: Int) -> Result[Int, String] = {
  if free > 10 then ok(free) else err("disk full")
}

effect fn health(code: Int, free: Int) -> String = {
  let (net, disk) = fan.settle {
    check_net(code)
    check_disk(free)
  };

  match (net, disk) {
    (ok(_), ok(_)) => "healthy",
    (err(_), ok(_)) => "net degraded",
    (ok(_), err(_)) => "disk degraded",
    (err(_), err(_)) => "down"
  }
}
```
