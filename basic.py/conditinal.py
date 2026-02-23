# num=int(input("enter a number:  "))

# if num>18:
#     print(" congurlations !!!you are eligibal are vote")
# else:
#     print("none")
    
# num=int(input("enter a number:  "))
# if num%5==0:
#     print("the no  is divisable by 5")
# else:
#     print("the no is not divisable by 5")
    
    
### Determine the ticket price based on age and whether the person is a student.
# Ticket pricing based on age and student status

# Take user input
age = int(input("Enter your age: "))
is_student = input("Are you a student? (yes/no): ").lower()

# Determine ticket price
if age < 5:
    price = "Free"
elif age <= 12:
    price = "$10"
elif age <= 17:
    if is_student == 'yes':
        price = "$12"
    else:
        price = "$15"
elif age <= 64:
    if is_student == 'yes':
        price = "$18"
    else:
        price = "$25"
else:
    price = "$20"

print("Ticket Price:", price)