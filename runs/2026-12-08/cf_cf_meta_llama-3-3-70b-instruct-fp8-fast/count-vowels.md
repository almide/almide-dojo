# count-vowels

- **model**: `cf:@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- **state**: `measured`
- **success**: yes
- **retries**: 0
- **category**: pass-1shot

## Attempts

### Attempt 1 (PASS)

```almide
fn count_vowels(s: String) -> Int = 
  let chars = string.to_list(s)
  let vowels = list.filter(chars, (c) => 
    list.contains(["a", "e", "i", "o", "u"], c))
  in list.len(vowels)
```
