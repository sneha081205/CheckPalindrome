def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

if __name__ == "__main__":
    user_input = input("Enter a string to check if it's a palindrome: ")
    if len(user_input.replace(" ", "")) < 4:
        print("⚠ Please enter a string with at least 4 non-space characters.")
    elif is_palindrome(user_input):
        print(f"✅ '{user_input}' is a palindrome.")
    else:
        print(f"❌ '{user_input}' is not a palindrome.")