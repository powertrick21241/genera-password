import random
password=0
moltiplicatore=1
gen = int(input("scrivi il numero di caratteri che avrà la password"))
for i in range(gen):
    carattere=random.randint(0,9)
    carattere*=moltiplicatore
    password+=carattere
    moltiplicatore*=10
moltiplicatore -= moltiplicatore
moltiplicatore += 1
print("la password generata è:",password)


