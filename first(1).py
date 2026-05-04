s = input("Enter string: ")

pairs = {")": "(", "}": "{", "]": "["}
stack = []

for ch in s:
    if ch in pairs.values():  
        stack.append(ch)
    elif ch in pairs.keys():  
        if not stack or stack[-1] != pairs[ch]:
            print("not valid")
            break
        stack.pop()
else:
    if not stack:
        print("valid")
    else:
        print("not valid")