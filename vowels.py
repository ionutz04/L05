def count_vowels(t):
    return sum(1 for c in t if c in "aeiouAEIOU")
