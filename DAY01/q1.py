def length_of_last_word(s: str) -> int:
  i = len(s) - 1
  length = 0

  # Skip trailing spaces from the right
  while i >= 0 and s[i] == " ":
    i -= 1

  # Count characters of the last word moving left
  while i >= 0 and s[i] != " ":
    length += 1
    i -= 1

  return length