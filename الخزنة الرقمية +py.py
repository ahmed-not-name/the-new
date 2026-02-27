import random

attempts = []
password = '123'
user_name = 'ahmed'
pin_number = random.randint(1, 10)

input_user_name = input('Enter the user name: ')
input_password = input('Enter the password: ')

if input_user_name == user_name and input_password == password:
    success = False
    for attempt in range(3):
        try:
            input_pin_number = int(input("Enter the pin number: "))
            attempts.append(str(input_pin_number))

            if input_pin_number == pin_number:
                print("Congratulations! You guessed correctly.")
                success = True
                break
            elif input_pin_number > pin_number:
                print("Not right, it is smaller.")
            else:
                print("Not right, it is bigger.")
        except ValueError:
            print("Please enter numbers only.")

    if not success:
        print("The three rounds are finished. The right number was", pin_number)

    print("Number of your rounds:", len(attempts))
    print("\n".join(attempts))
else:
    print("Invalid username or password.")
