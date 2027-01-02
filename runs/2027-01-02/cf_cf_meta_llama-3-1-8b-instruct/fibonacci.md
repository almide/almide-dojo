# fibonacci

- **model**: `cf:@cf/meta/llama-3.1-8b-instruct`
- **state**: `measured`
- **success**: yes
- **retries**: 1
- **category**: pass-retry

## Attempts

### Attempt 1 (FAIL)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  int.from_saturating(math.sqrt(float.from(5.0)) * float.from(n) / 2.0 + 0.5)
```

**Diagnostic:**

```
FAILED: /tmp/dojo-fibonacci-0.almd
  test: fibonacci 2 is 1
  at:   /tmp/dojo-fibonacci-0.almd:8
  expected: 1
  found:    2
  test: fibonacci 3 is 2
  at:   /tmp/dojo-fibonacci-0.almd:9
  expected: 2
  found:    3
  test: fibonacci 5 is 5
  at:   /tmp/dojo-fibonacci-0.almd:10
  expected: 5
  found:    6
  test: fibonacci 10 is 55
  at:   /tmp/dojo-fibonacci-0.almd:11
  expected: 55
  found:    11
  test: fibonacci 15 is 610
  at:   /tmp/dojo-fibonacci-0.almd:12
  expected: 610
  found:    17

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (PASS)

```almide
fn fibonacci(n: Int) -> Int = 
  if n == 0 then 0 else 
  if n == 1 then 1 else 
  if n == 2 then 1 else 
  fibonacci(n - 1) + fibonacci(n - 2)
```
