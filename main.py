import selenium
import math

# 1. Program to create 2 lists : one with even and one with odd

# Take one list
numbers= [10,501,22,37,100,999,87,351]

# initialise duplicate sets for odd and even
odd= []
even= []

#check each number in list whether it is even or odd
for num in numbers:
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
print("Even Numbers=",even)
print("Odd Numbers=",odd)
print("\n")



# 2. Program to create prime numbers only list from a single given list

numbers= [10,501,22,37,100,999,87,351]
prime_list= [] #empty set to store prime numbers
count= 0 # variable to store prime count


# Loop through each number in the list
for num in numbers:

    # Numbers <=1 are not prime
    if num <= 1:
        continue

    # Check divisibility from 2 to sqrt(num)
    m = 2
    is_prime = True
    while m * m <= num:
        if num % m == 0:
            is_prime = False
            break
        m += 1

    # If prime, add to list and count
    if is_prime:
        prime_list.append(num)
        count += 1

print("Prime numbers:", prime_list)
print("Prime Count:", count)
print("\n")





# 3. Program to find happy numbers in the integer array

#Get list of integers
numbers=(10,501,22,37,100,999,87,351)

#initialise counter variable
count_happy = 0

for n in numbers:
    seen = set()
    x = n

    # Process until it becomes 1 (happy) or enters a cycle (unhappy)
    while x != 1 and x not in seen:
        seen.add(x)

        # Compute sum of squares of digits (definition from sources) [InlineCitation-1-Check Happy Number in Python (4 Programs)](https://www.wscubetech.com/resources/python/programs/happy-number) [InlineCitation-2-Happy Number in Python](https://www.tutorialspoint.com/article/happy-number-in-python) [InlineCitation-3-Happy Number](https://www.tutorialspoint.com/practice/happy-number.htm) [InlineCitation-4-Python program to check if the given number is Happy Number - GeeksforGeeks](https://www.geeksforgeeks.org/python/python-program-to-check-if-the-given-number-is-happy-number/)
        total = 0
        temp = x
        while temp > 0:
            digit = temp % 10
            total += digit * digit
            temp //= 10

        x = total

    if x == 1:
        count_happy += 1

print("Count of happy numbers in list:", count_happy)
print("\n")




# 4.program to find sum of first and last digits of an integer

# Get an integer input
integer_number = int(input("Enter a number : "))

#check whether the integer contains more than 10
if integer_number <10:
    print("Sum of First and Last Digits=",integer_number)
else:
    # convert the number string of digits
    number_string = str(integer_number)
    #store first and last digit to a variable
    first_digit = int(number_string[0])
    last_digit = int(number_string[-1])
    #store and print the sum
    sum_of_digits = first_digit + last_digit
    print("Sum of First and Last Digits=",sum_of_digits)
print("\n")




# 5. Program to find all combinations of coins to make Rs.10
# Coins available Rs 1, Rs. 2, Rs. 5, Rs. 10

print("Combination of Coins to make Rs.10")
#checking combinations within loops
for rs1 in range(11):      # one rupee coins 0 to 10 because 10 one rupee make rs10
    for rs2 in range(6):   # two rupees coins 0 to 5 because 5 two rupees make rs10
        for rs5 in range(3): # Five rupees coins 0 to 2 because 2 five rupees make rs10
            for rs10 in range(2): # Ten rupees coins 0 or 1 because 1 ten rupees gives rs10
                total= rs1*1+ rs2*2+ rs5*5+ rs10*10
                if total==10:
                    print("Rs.1:", rs1, "Rs.2:", rs2, "Rs.5:", rs5, "Rs10:", rs10)

print("\n")





# 6. Program to find duplicates in the three lists

# intialise 3 lists
first_list= [1,2,3]
second_list= [3,4,5]
third_list= [5,6,7]

# sets to track seen elements and duplicates
seen=set()
duplicates=set()

#process each list
for lst in [first_list, second_list, third_list]:
    for item in set(lst):        # use set(lst) to avoid false positives from internal duplicates [InlineCitation-1-Python: Find identical items in multiple lists - Stack Overflow](https://stackoverflow.com/questions/2116286/python-find-identical-items-in-multiple-lists)
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

print("Duplicates across the three lists:", list(duplicates))
print("\n")



# 7. Program to find first non repeating element in an integer array

#Get list of integers
integer_array= [1,2,1,2,3]
print("Array of Integers=",integer_array)
# calculate array length
length = len(integer_array)

#iterate through each element of array
for i in range(length):
    count=0
    #to check how many times integer repeat
    for j in range(length):
        if integer_array[i]==integer_array[j]:
            count+=1

    # check whether count is 1 then it is first non-repeating element
    if count==1:
        print("First Non-repeating element=",integer_array[i])
        break

print("\n")

#8. Program to find minimum element in a rated and sorted list
array_list=(6,1,5,3)
sorted_list=sorted(array_list)
print("Sorted List=",sorted_list)

#store minimum element i.e first element to a variable
minimum=sorted_list[0]

#print minimum element
print("Minimum Element=",minimum)
print("\n")



# 9.Program to find triplet in the list

# Get array list
triple_list=[10,20,30,9]

# Initialise target sum value
target= 59

# Sort the array
triple_list.sort()

# Store the length of the sorted list to a variable
sort_len= len(triple_list)

# Using two pointer method
found = False

    # Iterate through array fixing one element
for i in range(sort_len - 2):
    left = i + 1
    right = sort_len - 1

        # Two‑pointer search for remaining pair
    while left < right:
         current_sum = triple_list[i] + triple_list[left] + triple_list[right]

         if current_sum == target:
            print("Triplet found:", triple_list[i], triple_list[left], triple_list[right])
            found = True
            left += 1
            right -= 1
         elif current_sum < target:
             left += 1
         else:
              right -= 1

if not found:
  print("No triplet found for the given sum.")

print("\n")



# Program to find if there is a sublist whose sum is equal to zero

# Given list
array = [4, 2, -3, 1, 6]


#Initialise counter and empty set
prefix_sum = 0
seen_sums = set()
found_zero_sum = False

# Iterate through the list
for num in array:
    prefix_sum += num

    # Check if prefix sum is zero or already seen
    if prefix_sum == 0 or prefix_sum in seen_sums:
        found_zero_sum = True
        break

    seen_sums.add(prefix_sum)

print(found_zero_sum,"There is a sub list")
