# run-length-encoding

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: no
- **retries**: 3
- **category**: unknown

## Attempts

### Attempt 1 (FAIL)

```almide
fn rle_encode(s: String) -> String {
    let chars = string.to_list(s)
    let result = list.fold(chars, "", (acc, c) => {
        if string.is_empty(acc) then {
            "1" + c
        } else {
            let count = int.parse(string.slice(acc, 0, 1)) ?? 1
            let prev_char = string.slice(acc, 1, 2)
            if c == prev_char then {
                int.to_string(count + 1) + prev_char
            } else {
                acc + int.to_string(1) + c
            }
        }
    })
    result
}

fn rle_decode(s: String) -> String {
    let chars = string.to_list(s)
    let result = list.fold(chars, "", (acc, c) => {
        if string.is_digit(c) then {
            let count = int.parse(c) ?? 1
            let next_char = list.first(list.drop(chars, list.len(string.to_list(acc)) + 1)) ?? ""
            string.repeat(next_char, count) + acc
        } else {
            acc + c
        }
    })
    string.reverse(result)
}
```

**Diagnostic:**

```
error: Missing '=' before function body at line 1:36
  --> /tmp/dojo-run-length-encoding-0.almd:1:36
  here: fn rle_encode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_encode(...) -> Type = { ... }
  |
1 | fn rle_encode(s: String) -> String {
  |                                    ^
error: Missing '=' before function body at line 19:36
  --> /tmp/dojo-run-length-encoding-0.almd:19:36
  here: fn rle_decode(s: String) -> String {
  hint: Almide requires '=' before the body. Write: fn rle_decode(...) -> Type = { ... }
   |
19 | fn rle_decode(s: String) -> String {
   |                                    ^

2 error(s) found
FAILED: /tmp/dojo-run-length-encoding-0.almd
  parse error: Missing '=' before function body at line 1:36
  parse error: Missing '=' before function body at line 19:36
note: this failure is the wasm leg's verdict; the native re-run that checks it could not build:
  Compile error for /tmp/dojo-run-length-encoding-0.almd:
  compile failed

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 2 (FAIL)

```almide
fn rle_encode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, "", (acc, c) => {
        if string.is_empty(acc) then {
            "1" + c
        } else {
            let count = int.parse(string.slice(acc, 0, 1)) ?? 1
            let prev_char = string.slice(acc, 1, 2)
            if c == prev_char then {
                int.to_string(count + 1) + prev_char
            } else {
                acc + int.to_string(1) + c
            }
        }
    })
    result

fn rle_decode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, "", (acc, c) => {
        if string.is_digit(c) then {
            let count = int.parse(c) ?? 1
            let next_char = list.first(list.drop(chars, list.len(string.to_list(acc)) + 1)) ?? ""
            string.repeat(next_char, count) + acc
        } else {
            acc + c
        }
    })
    string.reverse(result)
```

**Diagnostic:**

```
FAILED: /tmp/dojo-run-length-encoding-1.almd
  test: rle_encode repeats
  at:   /tmp/dojo-run-length-encoding-1.almd:34
  expected: 3a2b1c
  found:    3a1b1b1c
  test: rle_decode single
  at:   /tmp/dojo-run-length-encoding-1.almd:37
  expected: a
  found:    aa
  test: rle_decode multiple
  at:   /tmp/dojo-run-length-encoding-1.almd:38
  expected: aaabbc
  found:    cbaaaacc
  test: rle_decode all same
  at:   /tmp/dojo-run-length-encoding-1.almd:39
  expected: aaaa
  found:    aaaaa
  test: roundtrip
  at:   /tmp/dojo-run-length-encoding-1.almd:40
  expected: aabbccdd
  found:    ddccbbaaa11111

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 3 (FAIL)

```almide
fn rle_encode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, ("", none), (acc, c) => {
        let (str, prev) = acc
        if string.is_empty(str) then {
            ("1" + c, some(c))
        } else {
            let count = int.parse(string.slice(str, 0, 1)) ?? 1
            let prev_char = string.slice(str, 1, 2)
            if c == prev_char then {
                (int.to_string(count + 1) + prev_char, some(c))
            } else {
                (str + int.to_string(1) + c, some(c))
            }
        }
    })
    result.0

fn rle_decode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, ("", 0, none), (acc, c) => {
        let (str, count, prev) = acc
        if string.is_digit(c) then {
            (str, int.parse(c) ?? 1, none)
        } else {
            if count == 0 then {
                (str + string.repeat(c, 1), 0, some(c))
            } else {
                (str + string.repeat(c, count), 0, some(c))
            }
        }
    })
    result.0
```

**Diagnostic:**

```
FAILED: /tmp/dojo-run-length-encoding-2.almd
  test: rle_encode repeats
  at:   /tmp/dojo-run-length-encoding-2.almd:38
  expected: 3a2b1c
  found:    3a1b1b1c

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```

### Attempt 4 (FAIL)

```almide
fn rle_encode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, ("", none), (acc, c) => {
        let (str, prev) = acc
        if string.is_empty(str) then {
            ("1" + c, some(c))
        } else {
            let last_char = string.last(str) ?? ""
            if c == last_char then {
                let count_str = string.slice(str, 0, 1)
                let count = int.parse(count_str) ?? 1
                let new_count_str = int.to_string(count + 1)
                let new_str = new_count_str + last_char
                (new_str, some(c))
            } else {
                let count_str = string.slice(str, 0, 1)
                let count = int.parse(count_str) ?? 1
                let last_char = string.slice(str, 1, 2)
                let new_str = str + "1" + c
                (new_str, some(c))
            }
        }
    })
    result.0

fn rle_decode(s: String) -> String = 
    let chars = string.to_list(s)
    let result = list.fold(chars, ("", 0, none), (acc, c) => {
        let (str, count, prev) = acc
        if string.is_digit(c) then {
            (str, int.parse(c) ?? 1, none)
        } else {
            if count == 0 then {
                (str + string.repeat(c, 1), 0, some(c))
            } else {
                (str + string.repeat(c, count), 0, none)
            }
        }
    })
    result.0
```

**Diagnostic:**

```
warning: unused variable 'count'
  --> /tmp/dojo-run-length-encoding-3.almd:17
  here: let count = int.parse(count_str) ?? 1
  hint: Prefix with '_' to suppress: _count
   |
17 |                 let count = int.parse(count_str) ?? 1
warning: unused variable 'last_char'
  --> /tmp/dojo-run-length-encoding-3.almd:18
  here: let last_char = string.slice(str, 1, 2)
  hint: Prefix with '_' to suppress: _last_char
   |
18 |                 let last_char = string.slice(str, 1, 2)
FAILED: /tmp/dojo-run-length-encoding-3.almd
  test: rle_encode repeats
  at:   /tmp/dojo-run-length-encoding-3.almd:45
  expected: 3a2b1c
  found:    4b1c
  test: roundtrip
  at:   /tmp/dojo-run-length-encoding-3.almd:51
  expected: aabbccdd
  found:    ddddd

0 via WASM, 0 via native fallback, 1 failed (of 1 files)

```
