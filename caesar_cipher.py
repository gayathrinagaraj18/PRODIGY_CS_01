def caesar_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

def main():
    print("Caesar Cipher Tool")
    print("=" * 20)
    
    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        
        choice = input("\nChoose option (1-3): ")
        
        if choice == '3':
            print("Goodbye!")
            break
            
        if choice not in ['1', '2']:
            print("Invalid choice!")
            continue
            
        text = input("Enter message: ")
        if not text:
            print("Message cannot be empty!")
            continue
            
        try:
            shift = int(input("Enter shift value: "))
        except ValueError:
            print("Shift must be a number!")
            continue
            
        if choice == '2':  # Decrypt
            shift = -shift
            
        result = caesar_cipher(text, shift)
        print(f"\nResult: {result}")

if __name__ == "__main__":
    main()