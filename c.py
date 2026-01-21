n = int(input("Ārmstronga skaitlis\n"))
t = n
summ = 0
while n>0:
    cipars = n % 10
    summ += cipars**3
    n //= 10

if summ == t:
    print("Ir") 

else:
    print("Nav")

