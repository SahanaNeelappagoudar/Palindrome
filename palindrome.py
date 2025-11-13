def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

def main():
    try:
        text = input("Enter a string: ").strip()

        # Validation
        if not text.isalpha():
            print(" Please enter alphabets only (no numbers or symbols)!!.")
            return
        if len(text) < 4:
            print("Please enter at least 4 alphabets!!.")
            return

        # Check palindrome
        if is_palindrome(text):
            print(f" '{text}' is a palindrome.")
        else:
            print(f" '{text}' is not a palindrome.")
    except Exception as e:
        print("An unexpected error occurred:", e)

if __name__== "__main__":
    main()