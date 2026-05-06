#100,50,20,10,5,1
number=int(input("Please enter a non decimal number"))
notes100=number//100
number=number%100
notes50=number//50
number=number%50
notes20=number//20
number=number%20
notes10=number//10
number=number%10
notes5=number//5
number=number%5
notes1=number//1
number=number%1
print(f"For £100 you need to pay {notes100}")
print(f"For £50 you need to pay {notes50}")
print(f"For £20 you need to pay {notes20}")
print(f"For £10 you need to pay {notes10}")
print(f"For £5 you need to pay {notes5}")
print(f"For £1 you need to pay {notes1}")