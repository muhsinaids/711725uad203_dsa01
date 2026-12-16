def is_anagram(s, t):
    counts = {}
    for ch in s :
      counts[ch] = counts.get(ch, 0) + 1

    for ch in t :
      counts[ch] = counts.get(ch, 0) - 1

    for key in counts:
      if counts[key] != 0:
       return False
      
    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
