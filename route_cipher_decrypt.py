# |---------------------------------OUTLINE---------------------------------|

'''
Decrypt a path through a Union Route Cipher.

Designed for whole-word transposition ciphers with variable rows & columns.
Assumes encryption began at either top or bottom of a column.
Key indicates the order to read columns and the direction to traverse.
Negative column numbers mean start at bottom and read up.
Positive column numbers means start at top & read down.

Example below is for 4x4 matrix with key -1 2 -3 4.
Note '0' is not allowed.
Arrows show encryption route; for negative key values read UP.

  1   2   3   4
 ___ ___ ___ ___
|   ^   |    |   |    ^   |    |    |    MESSAGE IS WRITTEN
|_|_|_v_|_|_|_v_|
|   ^   |    |     |  ^   |    |    |    ACROSS EACH ROW
|_|_|_v_|_|_|_v_|
|   ^   |    |    |   ^    |   |    |    IN THIS MANNER
|_|_|_v_|_|_|_v_|
|   ^   |    |    |   ^   |    |    |    LAST ROW IS FILLED WITH DUMMY WORDS
|_|_|_v_|_|_|_v_|
START               END

Required inputs - a text message, # of columns, # of rows, key string

Prints translated plaintext
'''

# |---------------------------------IMPORTS---------------------------------|

import sys

# |---------------------------------USER_INPUT---------------------------------|

# the string to be decrypted (type or paste between the triple quotes)
cipher_text ='''16 12 8 4 0 1 5 9 13 17 18 14 10 6 2 3 7 11 15 19'''

# number of columns in the transposition matrix
COLS = 4

# number of rows in the transposition matrix
ROWS = 5

# key with spaces between numbers; negative to read UP column (ex: -1 2 -3 4)
key = '''-1 2 -3 4'''

# END OF USER INPUT - DO NOT EDIT BELOW THIS LINE

# |---------------------------------FUNCTIONS---------------------------------|

def main():
    cipher_list = list(cipher_text.split())    

    print(f'\nCiphertext = {cipher_text}\n')
    print(f'Trying {COLS} columns...')
    print(f'Trying {ROWS} rows...')
    print(f'Key = {key}')

    validate_col_row(cipher_list)
    key_list = key_to_int(key)
    translation_matrix = build_matrix(key_list, cipher_list)
    plain_text = decrypt(translation_matrix)

    print(f'\nPlain text = {plain_text}')
    print()

def validate_col_row(cipher_list):
    factors = []
    len_cipher = len(cipher_list)

    for i in range(2, len_cipher):
        if len_cipher % i == 0:
            factors.append(i)

    print(f'\nCipher length: {len_cipher}')
    print(f'Acceptable col/row values include: {factors}')
    print()

    if ROWS * COLS != len_cipher:
        print('\nError - Input columns & rows not factors of length of cipher. ' \
        'Terminating program.', file= sys.stderr)

        sys.exit(1)

def key_to_int(key):
    key_list = [int(i) for i in key.split()]

    key_min = min(key_list)
    key_max = max(key_list)

    if len(key_list) != COLS or key_min < -COLS or key_max > COLS or 0 in key_list:
        print('\nError - Problem with key. Terminating program...', file= sys.stderr)
        sys.exit(1)
    else:
        return key_list

def  build_matrix(key_list, cipher_list):
    start = 0
    stop = ROWS

    translation_matrix = [None] * COLS

    for k in key_list:
        if k < 0:
            col_items = cipher_list[start : stop]
        elif k > 0:
            col_items = list(reversed(cipher_list[start : stop]))
        translation_matrix[abs(k) - 1 ] = col_items

        start += ROWS
        stop += ROWS

    return translation_matrix

def decrypt(translation_matrix):
    plain_text = ''

    for _ in range(ROWS):
        for col_items in translation_matrix:
            word = str(col_items.pop())
            plain_text += word + ' '
    
    return plain_text.strip()

# |---------------------------------MAIN_LOOP---------------------------------|

if __name__ == '__main__':
    main()
