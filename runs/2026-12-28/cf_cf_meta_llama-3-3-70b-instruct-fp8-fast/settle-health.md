# settle-health

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 1
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn check_net(code: Int) -> Result[Int, String] = 
  if code == 200 then ok(code) else err("net down")

fn check_disk(free: Int) -> Result[Int, String] = 
  if free > 10 then ok(free) else err("disk full")

effect fn health(code: Int, free: Int) -> String = 
  let (net, disk) = fan.settle { check_net(code); check_disk(free) }
  in match (net, disk) {
    (ok(_), ok(_)) => "healthy"
    (err(_), ok(_)) => "net degraded"
    (ok(_), err(_)) => "disk degraded"
    (err(_), err(_)) => "down"
  }
```

**Diagnostic:**

```
error: fan.settle arms are separated by `,` or a newline, not `;`, at line 8:49
  --> /tmp/dojo-settle-health-0.almd:8:49
  here: let (net, disk) = fan.settle { check_net(code); check_disk(free) }
  hint: arms run as parallel siblings — `;` is the sequencing separator and stays legal only INSIDE a block arm: { let x = f(); g(x) }
  |
8 |   let (net, disk) = fan.settle { check_net(code); check_disk(free) }
  |                                                 ^
error: this indented line is not part of `effect fn health`: a body without braces is a single expression
  --> /tmp/dojo-settle-health-0.almd:14:3
  in fn body
  here: }
  hint: `effect fn health` ends after its first expression (line 13), so line 14 is read as a new top-level declaration. To run several statements, wrap the body in braces:
  try:
      effect fn health(code: Int, free: Int) -> String = {
        let (net, disk) = fan.settle { check_net(code); check_disk(free) }
        in match (net, disk) {
          (ok(_), ok(_)) => "healthy"
          (err(_), ok(_)) => "net degraded"
          (ok(_), err(_)) => "disk degraded"
          (err(_), err(_)) => "down"
        }
      }
   |
 7 | effect fn health(code: Int, free: Int) -> String =
   | ------------- declared here
...
14 |   }
   |   ^

2 error(s) found
FAILED: /tmp/dojo-settle-health-0.almd
  parse error: fan.settle arms are separated by `,` or a newline, not `;`, at line 8:49
  parse error: this indented line is not part of `effect fn health`: a body without braces is a single expression
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-settle-health-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (PASS)

```almide
fn check_net(code: Int) -> Result[Int, String] = 
  if code == 200 then ok(code) else err("net down")

fn check_disk(free: Int) -> Result[Int, String] = 
  if free > 10 then ok(free) else err("disk full")

effect fn health(code: Int, free: Int) -> String = {
  let (net, disk) = fan.settle { 
    check_net(code), 
    check_disk(free) 
  }
  match (net, disk) {
    (ok(_), ok(_)) => "healthy"
    (err(_), ok(_)) => "net degraded"
    (ok(_), err(_)) => "disk degraded"
    (err(_), err(_)) => "down"
  }
}
```
