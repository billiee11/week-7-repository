my_list=[10,20,88]
# my_list.append([1,2,3])
my_list.extend([1,2,3])
# my_list.insert(0,99)
print(my_list)

def char_count(s):
    result = {}
    
    for ch in s:
        if ch in result:
            result[ch] += 1
        else:
            result[ch] = 1
            
    return result

# Example
text = "hello"
print(char_count(text))

list=[1,2,3,3,4,5,5,6,7]
result=[]
for item  in list:
        if item not in result:
            result.append(item)
print(result)


lst = [4,2,4,5,2,6,4]
result = []

for item in lst:
    if item not in result:
        result.append(item)
result.sort()
print(result)


def sum_squares_even(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num ** 2
    return total

print(sum_squares_even([1,2,3,4,5]))

