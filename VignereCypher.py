def get_user_input():
    # get the message to be encrypted/decrypted
    message = input("Enter message: ")
    # get the key to use for encryption/decryption
    key = input("Enter key: ")
    # get the mode of operation (encrypt/decrypt)
    mode = input("Enter mode (encrypt/decrypt): ")
    return message, key, mode

def main():
    # get the user input
    message, key, mode = get_user_input()

    # check if the mode is valid
    if mode not in ['encrypt', 'decrypt']:
        raise ValueError("mode must be either 'encrypt' or 'decrypt'")

    # the alphabet to use for encryption/decryption
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # the cypher to build
    cypher = ''

    # offset to use for encryption/decryption
    offset = 0

    # iterate over each character in the message
    for char in message.lower():
        # check if the character is a letter
        if char.isalpha():
            # get the index of the character in the alphabet
            index = alphabet.index(char)
            # get the offset based on the key
            offset = alphabet.index(key[message.lower().index(char) % len(key)])
            # if encrypt, add the offset to the index
            # if decrypt, subtract the offset from the index
            if mode == 'encrypt':
                cypher += alphabet[(index + offset) % 26]
            elif mode == 'decrypt':
                cypher += alphabet[(index - offset) % 26]
        # if not a letter, just add it to the cypher
        else:
            cypher += char
    print(cypher)

if __name__ == '__main__':
    main()

