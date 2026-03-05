import Constants

class AES_DECRYPTOR:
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

    def decrypt(self, message):
        self._key_related()
        blocked_msg = self._get_blocks(message)

        blocked_msg = self._apply_roundKey(self.roundKeys[13], blocked_msg)
        blocked_msg = self._inv_shift_rows(blocked_msg)

        for turn in range(12, -1, -1):  # --> We will apply 14 keys but we omit the 14th step to not add the MixColumns step.
            blocked_msg = self._apply_roundKey(self.roundKeys[turn], blocked_msg)
            blocked_msg = self._inv_mix_columns(blocked_msg)
            blocked_msg = self._inv_shift_rows(blocked_msg)

        decrypted_message = self._return_decryted_message(blocked_msg)

        return decrypted_message

    def _return_decryted_message(self, message):
        decrypted_message = ""
        for block in message:
            for row in block:
                for char in row:
                    decrypted_message += chr(int(char, 2))

        return decrypted_message

    def _inv_shift_rows(self, message):
        encrypted_message = []

        for block in message:
            curr_block = []

            for i,row in enumerate(block):
                stock_row = row.copy()

                for j in range(i):
                    new_row = []
                    new_row.append(stock_row[3])
                    new_row.append(stock_row[0])
                    new_row.append(stock_row[1])
                    new_row.append(stock_row[2])

                    stock_row = new_row.copy()

                curr_block.append(stock_row)

            encrypted_message.append(curr_block)

        return encrypted_message


    def _inv_mix_columns(self, message):
        encrypted_message = []

        for block in message:
            curr_block = [[], [], [], []]

            for i in range(len(block)):  # It's 4 but we tend to not use literal number in code.
                curr_col = [block[0][i], block[1][i], block[2][i], block[3][i]]

                new_row = []

                for row in range(len(block)):

                    curr_multipliers = [Constants.INV_MIX_COLUMN_MATRIX[row][0], Constants.INV_MIX_COLUMN_MATRIX[row][1],
                                        Constants.INV_MIX_COLUMN_MATRIX[row][2], Constants.INV_MIX_COLUMN_MATRIX[row][3]]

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

    def _get_blocks(self, message):
        blocked_msg = []

        binary_char_list = []
        for i in range(0,len(message)-1,2):
            curr_char = message[i] + message[i+1]
            binary_char_list.append(format(int(curr_char, 16), "08b"))

        nb_blocks = len(binary_char_list)//16

        for block in range(nb_blocks):
            curr_block = []

            for row in range(4):
                curr_row = []

                for char in range(4):
                    curr_row.append(binary_char_list[block*16+row*4+char])

                curr_block.append(curr_row)

            blocked_msg.append(curr_block)

        return blocked_msg

    def _show_good_blocks(self, blocks):
        for block in blocks:
            for line in block:
                print(line)
            print("")

#KeyGen = KeyRelated.KeyRelated("17b406ade69b8b628d9ab833d9dac700d01f08b8735be1342e35d48573814069")
#Decryptor = AES_DECRYPTOR(KeyGen)

#print(Decryptor.decrypt("E496F3CD631C2E23D72E38C3B49B7C47"))