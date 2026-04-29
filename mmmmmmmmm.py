# a=int(input("enter a number"))
# if a%2==0:
#     print("even")
# else:
#     print("Odd")

number=[4,7,10,12,20,23]
prime_list = []

for num in number:
    if num > 1:
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            prime_list.append(num)

print(prime_list)


Day=input("enter a number:")
if day==1:
    print("")