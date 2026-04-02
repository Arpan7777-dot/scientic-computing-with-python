import string as s

def get_user_input():
    # get the message to be encrypted/decrypted
    message = input("Enter message: ")
    # get the key to use for encryption/decryption
    key = input("Enter key: ")
    # get the mode of operation (encrypt/decrypt)
    mode = input("Enter mode:\n 1. encrypt\n 2. decrypt\n> ")
    return message, key, mode

def main():
    # get the user input
    message, key, mode = get_user_input()

    # check if the mode is valid
    if mode not in ['1', '2']:
        raise ValueError("You must enter a valid mode (1 or 2)")

    # the alphabet to use for encryption/decryption
    alphabet = s.ascii_uppercase + s.ascii_lowercase + s.digits + s.punctuation

    # the cypher to build
    cypher = ''
    index = 0
    # offset to use for encryption/decryption
    offset = 0

    # iterate over each character in the message
    for char in message:
        # check if the character is a letter
        if char in alphabet:
            offset = alphabet.find(key[index % len(key)])
            
            if mode == '1':
                cypher += alphabet[(alphabet.find(char) + offset) % len(alphabet)]    
            elif mode == '2':
                cypher += alphabet[(alphabet.find(char) - offset) % len(alphabet)] 
        # if not a letter, just add it to the cypher
        else:
            cypher += char
        index += 1
    print(cypher)

if __name__ == '__main__':
    main()

