# <!-- To develop an algorithm that determines if a string is "valid" based on the rules of nesting and closure. A string is valid if:

# Open brackets are closed by the same type of brackets.
# Open brackets are closed in the correct order.
# Every closing bracket has a corresponding opening bracket of the same type.
# [10:51 AM](Hello)" Valid
# "(Hello()" not valid
# ")(" not valid
# "(Hello}" not valid[10:51 AM]Identify why the following examples are invalid:
# "(Hello()" → Reason: Missing a closing ).
# ")(" → Reason: Closing bracket appears before an opening bracket.
# "(Hello}" → Reason: Mismatched types (Parenthesis vs. Curly brace). -->

str1 = input("Enter string: ")


l1 = []

for char in str1:
    if not char.isalpha():
        l1.append(char)



i = 0
j = len(l1) - 1
flag =0

while i < j:
    if l1[i] == "(" and l1[i+1] == ")":
        flag = 1
        break 
    elif l1[i] == "{" and l1[i+1] == "}":
        flag = 1
        break 
    elif l1[i] == "[" and l1[i+1] == "]":
        flag = 1
        break 
    
    i+=1
    j-=1
    
if len(l1) % 2 != 0:
    print("not valid string")
else:
    if flag == 1:
       print("string is valid")
      
    else :
         print("not valid string")