def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text


def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)



user_text = input("Enter text to be encrypted: ")
user_shift = int(input('Enter the shift: '))

#shift needs to add up to 26
encrypted_text = decrypt(user_text, user_shift)
#decrypted_text = decrypt(encrypted_text, 17)

for i in range(26):
    decrypted_text = decrypt(encrypted_text, i)
    if decrypted_text == user_text:
        print('User text:', user_text)
        print('The encrypted shift is', 26 - i)
        print('The decrypted shift is', i)

print('Encrypted text:', encrypted_text)
#print('Decrypted text:', decrypted_text)