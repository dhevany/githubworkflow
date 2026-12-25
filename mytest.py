
#1 input string
name = input("Enter your name: ")
print(f"Hello, {name}! Welcome to the program.")

#2 loop and list
scores = [88,92,79,95]
average_score = sum(scores) / len(scores)
print(f"The average score is: {average_score}")

# 3. for loop
for score in scores:
    print(f"Score: {score}")
    
#4. if-else statement and while loop
count = 0
while count < 5:
    number = int(input("enter number: "))
    count += 1
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
#5. List
a = []
n = int(input("Enter the number of elements you want to add to the list: "))
for i in range(n):
    element = input(f"Enter element {i+1}: ")
    a.append(element)
print(f"The list you created is: {a}")


# 6. Function
def calculate_square(num):
    return num ** 2
print("The square of 5 is:", calculate_square(5))