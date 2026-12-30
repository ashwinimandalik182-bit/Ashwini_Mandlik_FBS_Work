# create a generator that yields only vowels from a given string.

s = input("Enter String:")
v="aeiouAEIOU"
def Vowels(s,v):
    for ch in s:
        if ch in v:
            yield ch
vo=Vowels(s,v)
for c in vo:
    print(c)
