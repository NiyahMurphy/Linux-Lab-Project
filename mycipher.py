import sys

def caesar_cipher(shift):
    # Read the input message from stdin
    for line in sys.stdin:
        # Convert to uppercase
        text = line.upper()
        encoded_chars = []
        
        for char in text:
            # Only handle letters A thru Z
            if 'A' <= char <= 'Z':
                # Shift the character and wrap around using modulus
                # ord('A') is 65
                shifted = (ord(char) - ord('A') + shift) % 26
                encoded_chars.append(chr(shifted + ord('A')))
        
        # Join characters and group into blocks of five
        encoded_string = "".join(encoded_chars)
        blocks = [encoded_string[i:i+5] for i in range(0, len(encoded_string), 5)]
        
        # Print 10 blocks per line
        for i in range(0, len(blocks), 10):
            print(" ".join(blocks[i:i+10]))

if __name__ == "__main__":
    # Check if a shift key was provided in the command line arguments
    if len(sys.argv) > 1:
        key = int(sys.argv[1])
        caesar_cipher(key)
