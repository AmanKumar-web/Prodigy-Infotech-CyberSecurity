import re

def check_password_strength(password):
    
    length_criteria = len(password) >= 8
    uppercase_criteria = re.search(r'[A-Z]', password) is not None
    lowercase_criteria = re.search(r'[a-z]', password) is not None
    number_criteria = re.search(r'[0-9]', password) is not None
    special_criteria = re.search(r'[\W_]', password) is not None 
    
    score = sum([length_criteria, uppercase_criteria, lowercase_criteria, number_criteria, special_criteria])
    
    remarks = []
    if not length_criteria:
        remarks.append(" Increase length to at least 8 characters.")
    if not uppercase_criteria:
        remarks.append(" Add at least one uppercase letter (A-Z).")
    if not lowercase_criteria:
        remarks.append(" Add at least one lowercase letter (a-z).")
    if not number_criteria:
        remarks.append(" Add at least one numeric digit (0-9).")
    if not special_criteria:
        remarks.append(" Add at least one special character (e.g., @, #, $, %, etc.).")
        
    if score == 5:
        strength = "Very Strong "
    elif score == 4:
        strength = "Strong "
    elif score == 3:
        strength = "Medium "
    elif score == 2:
        strength = "Weak "
    else:
        strength = "Very Weak "
        
    return strength, remarks

def main():
    while True:
        print("\n" + "="*45)
        print("="*45)
        print("1. Check Password Strength")
        print("2. Exit Program")
        print("="*45)
        
        choice = input("Select an option (1-2): ").strip()
        
        if choice == '2':
            print("\nExiting program. Keep up the great work!")
            print("="*45)
            break
            
        if choice == '1':
            password = input("\nEnter the password to assess: ")
            
            strength, suggestions = check_password_strength(password)
            
            print("\n" + "-"*40)
            print(f" Password Assessment: {strength}")
            print("-"*40)
            
            if suggestions:
                print("Suggestions for improvement:")
                for suggestion in suggestions:
                    print(suggestion)
            else:
                print(" Excellent! Your password meets all security criteria.")
            print("-"*40)
        else:
            print("\n Invalid choice! Please enter 1 or 2.")

if __name__ == "__main__":
    main()