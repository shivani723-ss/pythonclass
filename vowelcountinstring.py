n=input("ENTER STRING:")
count=0
for ch in n.lower():
    if ch in "aeiou":
        count+=1
print("vowel count:",count)
