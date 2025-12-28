def is_prime(num):
  if num % 1 == 0:
    if num <= 1:
      return False
    elif num == 2:
      return True
    else:
      for x in range(2, num):
        if num % x == 0:
          return False
        else:
          pass
      return True
  else:
    return False

def main():
    print("Prime Number Checker")
    print("Type 'quit' to exit")
    
    while True:
        user_input = input("Enter a number: ")
    
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        elif float(user_input) % 1 != 0:
            print("Please enter a valid whole number.")
        elif int(user_input) < 1:
            print("Please enter a valid whole number")
        else:
            number = int(user_input)
            if is_prime(number):
                print(str(number) + " is a prime number.")
            else:
                print(str(number) + " is not a prime number.")

main()
