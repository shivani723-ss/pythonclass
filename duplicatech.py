strs = input("Enter a string: ")
for ch in set(strs):
    if strs.count(ch) > 1:
        print(ch, "is repeated", strs.count(ch), "times")
    else:
        print("no duplicate characters")
