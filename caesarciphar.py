print("Welcome to Caesar Cipher Program")
print("""
╔══════════════════════════════════════════════╗
║              🏛  CAESAR CIPHER 🏛             ║
╠══════════════════════════════════════════════╣
║  Encrypt and Decrypt your secret messages!   ║
║     A simple shift-based substitution        ║
║     cipher used by Julius Caesar himself!    ║
╚══════════════════════════════════════════════╝
""")

alphabet =['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

direction=input("Type 'encode' to encode the message and 'decode' for decoding:-").lower()
text=input("Enter the text to be encrypt or decode:").lower()
shift=int(input("Enter the Shift value:"))

## Create a function called as encrypt() that takes 'original text' and 'shift amount' as 2 inputs
## Encoding the Text 
# def encrypt(original_text,shift_amount):
#     cipher_text = ""

#     for letter in original_text:
#         shifted_position= (alphabet.index(letter)+ shift_amount)% len(alphabet)
#         cipher_text += alphabet[shifted_position]
#     print(f"The encrypted text is: {cipher_text}")
# ## Problem arrived as if we type shift =9 any alphabet greater than r will throw an error
# #So we have 25 Cycles in between 2 alphabets to repeat 

# ## Decoding the Text
# def decrypt(original_text,shift_amount):
#     decrypt_text=""

#     for letter in original_text:
#         shifted_position=(alphabet.index(letter)-shift_amount)% len(alphabet)
#         decrypt_text +=alphabet[shifted_position]
#     print(f"The decrypted text is: {decrypt_text}")


# ##encrypt(original_text=a,shift_amount=shift)
# decrypt(original_text=a,shift_amount=shift)
  
def caesar(original_text,shift_amount,encode_or_decode):
    output_text=""
    for letter in original_text:
        if encode_or_decode == "decode" :
            shift_amount *= -1

        if letter in alphabet:
            shifted_position=(alphabet.index(letter)+shift_amount)
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]

        else:
            output_text +=letter

        
    
    print(f"The encoded result is: {output_text}")



caesar(original_text=text,shift_amount=shift,encode_or_decode=direction)



should_continue =input("Do you want to continue(yes or no)? ").lower()

while should_continue == "yes":
    direction=input("Type 'encode' to encode the message and 'decode' for decoding:-").lower()
    text=input("Enter the text to be encrypt or decode:").lower()
    shift=int(input("Enter the Shift value:"))
    caesar(original_text=text,shift_amount=shift,encode_or_decode=direction)
    should_continue = input("Do you want to continue (yes or no)? ").lower()

restart = input("Do you want to restart(yes or no)?").lower()
if restart == "no":
    print("Thank You for using Caesar Cipher Program")




