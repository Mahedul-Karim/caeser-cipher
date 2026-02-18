from utils import logo,alphabet,inputPrompts

print(logo)





def caeser(original_text,shift_amount,type):
    output_text = ""

    if type == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter not in alphabet:
            output_text += letter
        else:
            shifted_index = alphabet.index(letter) + shift_amount
            shifted_index %= len(alphabet)
            shifted_letter = alphabet[shifted_index]
            output_text += shifted_letter

    print(f"Here's the {type}'d result: {output_text}")


should_continue= True

while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caeser(original_text=text,shift_amount=shift,type=direction)

    restart =input("Type 'yes' if you want to go again. Otherwise, type 'no'.\n").lower()

    if restart == "no":
        should_continue = False

