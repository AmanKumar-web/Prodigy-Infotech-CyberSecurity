def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
    # If decrypting, we reverse the shift direction
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        # Process uppercase characters
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        
        # Process lowercase characters
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        
        # Leave spaces, punctuation, and numbers untouched
        else:
            result += char

    return result

def main():
    while True:
        # Displaying the Menu Banner
        print("\n" + "="*45)
        print("="*45)
        print("1. Encrypt a Message")
        print("2. Decrypt a Message")
        print("3. Exit Program")
        print("="*45)
        
        choice = input("Select an option (1-3): ").strip()
        
        if choice == '3':
            print("\nExiting program. Best of luck with your internship submission!")
            print("="*45)
            break
            
        if choice not in ['1', '2']:
            print("\n Invalid choice! Please enter 1, 2, or 3.")
            continue
            
        message = input("\nEnter your message: ")
        
        # Validating the shift value to ensure it's an integer
        try:
            shift = int(input("Enter the shift value (integer key): "))
        except ValueError:
            print("\n Error: Shift value must be a whole number. Try again.")
            continue
            
        # Determine mode based on menu selection
        if choice == '1':
            mode = 'encrypt'
            output = caesar_cipher(message, shift, mode='encrypt')
        else:
            mode = 'decrypt'
            output = caesar_cipher(message, shift, mode='decrypt')
            
        # Displaying the final result
        print("\n" + "-"*40)
        print(f" Original Message: {message}")
        print(f" Shift Key      : {shift}")
        print(f" Result ({mode}ed): {output}")
        print("-"*40)

if __name__ == "__main__":
    main()