import re

# assuming only 1 "?" exists
def decode_bitstream(bit_string: str, to_print=False) -> dict:
    # init result dict
    result_dict = {
        "type": "",
        "length": "",
        "data": "",
        "parity_valid": False,
        "recovered": False
    }

    missing_bits = re.findall(r"\?", bit_string)
    if len(missing_bits) > 1:
        return { "status" : "Unrecoverable"}


    # get parity bit
    parity_bit = bit_string[-1]
    if to_print: print(f"parity_bit = {parity_bit}")
    fixed_bit_string = bit_string[:] #copy
    if to_print: print(f"copy of bit_string = {fixed_bit_string}")

    if len(missing_bits) == 1:
        if parity_bit == "?": # fix by determining number of 1s
            # determine parity
            num_1s = 0
            for i in range(len(bit_string)):
                if bit_string[i] == "1":
                    num_1s += 1
            fixed_parity_bit = "0" if num_1s % 2 == 0 else "1"
            # fix missing bit
            fixed_bit_string = re.sub(r"\?", fixed_parity_bit, bit_string)
            if to_print: print(f"fixed bit_string = {fixed_bit_string}")
            parity_bit = fixed_parity_bit
            if to_print: print(f"fixed parity_bit = {parity_bit}")
        else:
            # determine missing bit
            isEven = True if parity_bit == "0" else False
            if to_print: print(f"isEven = {isEven}")
            num_1s = 0
            for i in range(len(bit_string)):
                if bit_string[i] == "1":
                    num_1s += 1

            missing_bit = "0" if isEven and num_1s % 2 == 0 else "1"
            if to_print: print(f"missing_bit = {missing_bit}")

            # fix missing bit
            fixed_bit_string = re.sub(r"\?", missing_bit, bit_string)
            # fixed_bit_string = bit_string.replace("?", missing_bit) # using string func
            if to_print: print(f"fixed bit_string = {fixed_bit_string}")

    # get type bits
    type_bit = bit_string[0:2]
    if to_print: print(f"type_bit = {type_bit}")
    type_res = ""

    # determine type
    if type_bit == "00":
        type_res = "Boolean"
    elif type_bit == "01":
        type_res = "Int"
    elif type_bit == "10":
        type_res = "ASCII"
    elif type_bit == "11":
        type_res = "Raw"

    # update dict type
    result_dict["type"] = type_res

    # get length bit
    length_bit = bit_string[2:5]
    if to_print: print(f"length_bit = {length_bit}")

    # update dict length
    length_res = int(length_bit,2)
    if to_print: print(f"length_res = {length_res}")
    result_dict["length"] = str(length_res)

    # update dict parity_valid
    parity_valid_res = None
    if len(re.findall(r"1", fixed_bit_string)) %2 == 0:
        parity_valid_res = True
    else:
        parity_valid_res = False
    # parity_valid_res = True if "?" not in fixed_bit_string else False
    result_dict["parity_valid"] = parity_valid_res

    # update dict recovered
    if len(missing_bits) == 0:
        result_dict["recovered"] = False
    else:
        recovered_res = True if "?" not in fixed_bit_string else False
        result_dict["recovered"] = recovered_res

    # get data bit
    data_bit = fixed_bit_string[-1-length_res : -1]
    if to_print: print(f"data_bit = {data_bit}")
    # update dict data
    data_result = ""
    if type_bit == "00":
        pass
    elif type_bit == "01":
        data_result = int("0b"+data_bit,2)
    elif type_bit == "10":
        data_result = chr(int("0b"+data_bit, 2))
    elif type_bit == "11":
        pass
    result_dict["data"] = str(data_result)

    return result_dict


if __name__ == "__main__":
    # 01 010 01?10101 0
    #                       01010010101010
    #                       01010010101010
    # print(decode_bitstream("0101001?101010", to_print=True))
    # print(decode_bitstream("0101001?10101?", to_print=True))
    # print(decode_bitstream("01010011101011", to_print=True))
    # print(decode_bitstream("01100011010001", to_print=True))
    print(decode_bitstream("1011101?000011", to_print=True))

    # print(re.findall(r"1", "01010011101011"))