def longest_common_prefix(strs: list[str]) -> str:
  if len(strs) == 0:
    return ""

  first_str = strs[0]
  n_strs = len(strs)
  
  i = 0
  while i < len(first_str):
    char = first_str[i]
    j = 1
    while j < n_strs:
      current_str = strs[j]
      if i >= len(current_str) or current_str[i] != char:
        return first_str[:i]
      j += 1
    i += 1

  return first_str