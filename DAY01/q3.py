def count_and_say(n: int) -> str:
  current = ["1"]
  step = 1

  while step < n:
    next_seq = []
    i = 0
    length = len(current)

    while i < length:
      char = current[i]
      count = 0
      while i < length and current[i] == char:
        count += 1
        i += 1

      digits = []
      temp = count
      if temp == 0:
        digits.append("0")
      else:
        rev_digits = []
        while temp > 0:
          digit_val = temp % 10
          rev_digits.append(chr(ord("0") + digit_val))
          temp //= 10
        idx = len(rev_digits) - 1
        while idx >= 0:
          digits.append(rev_digits[idx])
          idx -= 1

      k = 0
      while k < len(digits):
        next_seq.append(digits[k])
        k += 1

      next_seq.append(char)

    current = next_seq
    step += 1

  result = ""
  m = 0
  while m < len(current):
    result = result + current[m]
    m += 1

  return result