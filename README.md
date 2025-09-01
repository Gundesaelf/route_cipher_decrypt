# Union Route Cipher Decrypter

Decrypts Union Route Ciphers, a whole-word transposition cipher with variable rows, columns, and directional keys.

## Features:

Handles negative keys (bottom → top) and positive keys (top → bottom).

Works with any rows × columns that match the ciphertext length.

Outputs decrypted plaintext.

## Usage:

Set your inputs in the script:

cipher_text = your message

COLS = number of columns

ROWS = number of rows

key = column order with direction (negative = up, positive = down)

Run the script:

python cipher_text.py


The plaintext is printed to the console.

## Example:

Plain text = 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19


## Notes:

Key numbers cannot be 0.

Rows × columns must match the ciphertext length.

Educational example from Impractical Python Projects, No Starch Press.

``` 🔗 Connect with me https://www.linkedin.com/in/chris-gundes ```
