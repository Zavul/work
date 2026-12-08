n1 = int(input("enter your first value"))
op = input("enter your operation (+,-,//,%,*,**)")
n2 = int(input("enter your second value"))

if op == "+":
  print (n1 + n2)
elif op == "-":
  print (n1 - n2)
elif op == "//":
  print (n1 // n2)
elif op == "%":
  print (n1 % n2)
elif op == "*":
  print (n1 * n2)
elif op == "**":
  print (n1 ** n2)