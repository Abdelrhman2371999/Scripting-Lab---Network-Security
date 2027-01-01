import webbrowser
from pathlib import Path

# Function to open a web page in the default browser
def open_website():
    url = input("URL to open [https://github.com]: ").strip() or "https://github.com"
    webbrowser.open(url)
    print(f"Opened {url}")

# Function to create a directory and write to a file
def create_directory_and_file():
    folder = Path(input("Folder to create [demo_folder]: ").strip() or "demo_folder")
    folder.mkdir(parents=True, exist_ok=True)
    file_path = folder / "hello.txt"
    file_path.write_text("hi python\n", encoding="utf-8")
    print(f"File created: {file_path}")

# Function to print a star pattern
def print_star_pattern():
    number = int(input("Please enter the number of rows for the star pattern: "))
    
    # Print the decreasing pattern
    for i in range(number, 0, -1):
        print('*' * i)
    
    # Print the increasing pattern
    for i in range(2, number + 1):
        print('*' * i)

# Function to check if a number is prime
def check_prime():
    number = int(input("Enter a number: "))
    
    # Check if the number is valid
    if number < 2:
        print("The number is not prime. Prime numbers start at 2.")
    else:
        # Check if the number is prime
        is_prime = True
        for i in range(2, int(number**0.5) + 1):
            if number % i == 0:
                is_prime = False
                break
        # Print the result
        if is_prime:
            print("The number is prime.")
        else:
            print("The number is not prime.")

# Function for string formatting and list/tuple manipulation
def string_and_list_operations():
    # Define first and last names
    first_name = "abdelrhman"
    last_name = "hamed"
    
    # Format the full name using f-strings
    full_name = f"Hello {first_name}, your full name is {first_name} {last_name}."
    print(full_name)
    
    # Manipulate a list
    My_list = [1, 2, 3, 4]
    My_list.append(5)
    print("Updated List:", My_list)
    
    # Convert a tuple to a list, remove an element, and convert it back to a tuple
    y = (1, 3, 5)
    x = list(y)
    x.remove(5)
    print("List after removal:", x)
    z = tuple(x)
    print("Tuple after conversion:", z)

# Main function to run all tasks
def main():
    while True:
        print("\nChoose an option:")
        print("1. Open a website")
        print("2. Create a directory and write to a file")
        print("3. Print a star pattern")
        print("4. Check if a number is prime")
        print("5. Perform string and list operations")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            open_website()
        elif choice == '2':
            create_directory_and_file()
        elif choice == '3':
            print_star_pattern()
        elif choice == '4':
            check_prime()
        elif choice == '5':
            string_and_list_operations()
        elif choice == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the main function
if __name__ == "__main__":
    main()
