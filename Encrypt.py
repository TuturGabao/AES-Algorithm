"""
Encryption part of the Algorithm.

Do not touch.


"""

import Constants

class AES_ENCRYPTOR:
    def __init__(self, keyGen):
        """print("Welcome to AES, Arthur Encryption Standard.")
        print("This algorithm is working efficiently and is made by a French student.")
        print("It contains method like diffusion and confusion just like in AES")
        print("------------------------------------------------------")
        print("------------------------------------------------------")
        print("------------------------------------------------------")"""

        self.keyGen = keyGen
        self.roundKeys = []

    def _key_related(self):
        self.roundKeys = self.keyGen._get_round_keys(self.keyGen.key)

        self.roundKeys = self.simplify_roundKeys(self.roundKeys)

        self.roundKeys = self._round_keys_to_binary(self.roundKeys)

    def simplify_roundKeys(self, roundKeys):
        r_roundKeys = []

        for roundKey in roundKeys:
            curr_roundKey = []

            for temp in roundKey:
                for hexa in temp:
                    curr_roundKey.append(hexa)

            r_roundKeys.append(curr_roundKey)

        return r_roundKeys

    def _round_keys_to_binary(self, roundKeys):
        r_roundKeys = []

        for roundKey in roundKeys:
            new_roundKey = []
            for hexa in roundKey:
                new_roundKey.append(format(int(hexa, 16), '08b'))

            r_roundKeys.append(new_roundKey)

        return r_roundKeys

    def show_roundKeys_simplified(self, roundKeys):
        for roundKey in roundKeys:
            print(roundKey)

    def encrypt(self, message):
        self._key_related()
        message = self._extend_to_16(message)

        blocked_msg = self._get_blocks(message)

        for turn in range(13):  # --> We will apply 14 keys but we omit the 14th step to not add the MixColumns step.
            blocked_msg = self._shift_rows(blocked_msg)
            blocked_msg = self._mix_columns(blocked_msg)
            blocked_msg = self._apply_roundKey(self.roundKeys[turn], blocked_msg)

        blocked_msg = self._shift_rows(blocked_msg)
        blocked_msg = self._apply_roundKey(self.roundKeys[13], blocked_msg)

        crypted_message = self._return_hexa_cryted_message(blocked_msg)

        return crypted_message

    def _return_hexa_cryted_message(self, message):
        crypted_hexa_message = ""
        for block in message:
            for row in block:
                for char in row:
                    crypted_hexa_message += format(int(char, 2), "02x").upper()

        return crypted_hexa_message

    def _apply_roundKey(self, roundKey, message):
        encrypted_message = []

        for block in message:
            curr_block = []

            for i,row in enumerate(block):
                curr_row = []

                for j,char in enumerate(row):
                    curr_char = ""
                    curr_roundKey_char = roundKey[i*4+j]

                    curr_char = self._XOR_Algo(char, curr_roundKey_char)

                    curr_row.append(curr_char)

                curr_block.append(curr_row)

            encrypted_message.append(curr_block)

        return encrypted_message

    def _XOR_Algo(self, bitSeq1, bitSeq2):
        if len(bitSeq1) != len(bitSeq2):
            raise Exception("Size of both bits Sequence isn't equal.\nBit Sequence 1: " + bitSeq1 + "\nBit Sequence 2: " + bitSeq2)

        XOR_sequence = ""

        for i in range(len(bitSeq1)):
            char1, char2 = bitSeq1[i], bitSeq2[i]
            if char1 == char2:
                XOR_sequence += "0"
            else:
                XOR_sequence += "1"

        return XOR_sequence

    def _shift_rows(self, message):
        encrypted_message = []

        for block in message:
            curr_block = []

            for i,row in enumerate(block):
                stock_row = row.copy()

                for j in range(i):
                    new_row = []
                    new_row.append(stock_row[1])
                    new_row.append(stock_row[2])
                    new_row.append(stock_row[3])
                    new_row.append(stock_row[0])

                    stock_row = new_row.copy()

                curr_block.append(stock_row)

            encrypted_message.append(curr_block)

        return encrypted_message


    def _mix_columns(self, message):
        encrypted_message = []

        for block in message:
            curr_block = [[], [], [], []]

            for i in range(len(block)):  # It's 4 but we tend to not use literal number in code.
                curr_col = [block[0][i], block[1][i], block[2][i], block[3][i]]

                new_row = []

                for row in range(len(block)):

                    curr_multipliers = [Constants.MIX_COLUMN_MATRIX[row][0], Constants.MIX_COLUMN_MATRIX[row][1],
                                        Constants.MIX_COLUMN_MATRIX[row][2], Constants.MIX_COLUMN_MATRIX[row][3]]

                    multiplied_chars = []

                    for j,char in enumerate(curr_col):
                        hexa_char = format(int(char, 2), '02x').upper()

                        if curr_multipliers[j] != 1:
                            multiplied_char = Constants.AES_TABLE_MIXCOLUMNS[curr_multipliers[j]][hexa_char]

                        else:
                            multiplied_char = hexa_char

                        multiplied_chars.append(format(int(multiplied_char, 16), '08b'))

                    XOR_RES = self._XOR_Algo(multiplied_chars[0], multiplied_chars[1])
                    XOR_RES = self._XOR_Algo(XOR_RES, multiplied_chars[2])
                    XOR_RES = self._XOR_Algo(XOR_RES, multiplied_chars[3])

                    #new_row.append(format(int(XOR_RES, 2), '02x'))
                    new_row.append(XOR_RES)

                for char in range(len(new_row)):
                    curr_block[char].append(new_row[char])

            encrypted_message.append(curr_block)

        return encrypted_message

    def _extend_to_16(self, message):
        while len(message) % 16 != 0:
            message += " "              # --> Add a space just to ensure a divisible by 16 size string
        return message

    def _get_blocks(self, message): #--> Make sure string is divisible by 16
        blocks = []

        num_block = len(message)//16
        for i in range(num_block):
            block = []
            for j in range(4):
                line = []
                for char in range(4):
                    binary_char = format(ord(message[i*16+j*4+char]), '08b')

                    if len(binary_char) > 8:
                        raise Exception("Invalid character, binary representation exceed 8 bits.\nChar: " + message[i*16+j*4+char] + "\nBinary representation: " + binary_char)
                        # --> Here we make sure to not exceed 8 bits in binary because our roundKeys are not made for that.

                    line.append(binary_char)

                block.append(line)
            blocks.append(block)

        return blocks

    def _show_good_blocks(self, blocks):
        for block in blocks:
            for line in block:
                print(line)
            print("")

#KeyGen = KeyRelated.KeyRelated("17b406ade69b8b628d9ab833d9dac700d01f08b8735be1342e35d48573814069")
#Encryptor = AES_ENCRYPTOR(KeyGen)

#Encryptor._show_good_blocks([[['01101011', '10000011', '00101000', '00100111'],['11010101', '10100110', '01111101', '00001110'],['00100010', '00001110', '00111010', '01011101'],['01101000', '01100001', '01011011', '00011100']]])

#Encryptor._show_good_blocks(Encryptor._shift_rows([[['01101011', '10000011', '00101000', '00100111'],['11010101', '10100110', '01111101', '00001110'],['00100010', '00001110', '00111010', '01011101'],['01101000', '01100001', '01011011', '00011100']]]))

#print(Encryptor.encrypt("Hey"))

"9D82BA8BBE2D260A5A10ADF08E49C1BD"
"9E82B997B0B02697111EE6F08EB8D34C"
"422C1A3CCC305447AE422F576C2B5A02"