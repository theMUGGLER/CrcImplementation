def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)

def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(b, 2)) for b in chars)

def xor(a, b):
    result = []
    for i in range(1, len(b)):
        result.append('0' if a[i] == b[i] else '1')
    return ''.join(result)

def mod2div(dividend, divisor):
    pick = len(divisor)
    tmp = dividend[0:pick]
    while pick < len(dividend):
        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0'*pick, tmp) + dividend[pick]
        pick += 1
    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0'*pick, tmp)
    return tmp

def compute_crc(data, polynomial='100000111'):
    appended = data + '0'*(len(polynomial)-1)
    remainder = mod2div(appended, polynomial)
    return remainder

def segment_data(data, chunk_size=32):
    padding = (chunk_size - len(data) % chunk_size) % chunk_size
    data_padded = data + '0' * padding
    return [data_padded[i:i+chunk_size] for i in range(0, len(data_padded), chunk_size)]