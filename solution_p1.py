import random

def encode_bitstream(type:str , value):
    bit_store = "" # store result

    # determine type
    type_bin = ""
    if type.lower() == "boolean" or type.lower() == "bool":
        type_bin= "00"
    elif type.lower() == "int" or type.lower() == "integer":
        type_bin= "01"
    elif type.lower() == "ascii" :
        type_bin= "10"
    elif type.lower() == "raw":
        type_bin= "11"
    else:
        print("Invalid type - type should be 'bool', 'boolean', 'int', 'integer', 'ascii', 'raw'")
        return
    print(f"type_bit = {type_bin}")
    bit_store += type_bin

    # convert value to binary
    value_bin = ""
    if type_bin == "00": # handle bool
        if value == True or int(value) > 0:
            value_bin = "1"
        else:
            value_bin = "0"
    if type_bin == "01": # handle int
        value_bin = bin(int(value))[2:]
    if type_bin == "10": # handle ascii assuming single char input
        value_bin = bin(ord(value))[2:]
    if type_bin == "11": # handle raw
        if value.isdigit(): # assuming only digits entered
            value_bin = bin(int(value))[2:]
        else:
            value_bin = bin(ord(value))[2:]
    print(f"value_bin = {value_bin}")


    # determine binary length
    length = len(str(value_bin))
    print(f"length = {length}")
    length_bin = bin(length)[2:]
    print(f"length_bin = {length_bin}")
    # concat length_bin
    bit_store += length_bin

    # determine noise #length 13 + 1 parity
    current_len = len(bit_store + value_bin)
    for i in range(13-current_len):
        bit_store +=  str(random.randint(0,1))

    # concat cleaned value_bin
    bit_store += value_bin

    # determine parity
    num_1s = 0
    for i in range(len(bit_store)):
        if bit_store[i] == "1":
            num_1s += 1
    parity = "0" if num_1s % 2 == 0 else "1"

    # concat parity
    bit_store += parity

    return bit_store


if __name__ == "__main__":
    # print(encode_bitstream("int", "8"))
    print(encode_bitstream("ascii", "a"))
    # print(encode_bitstream("raw", "a"))

    # print()
    # print(bin(ord("a")))