import Constants
import random

class KeyRelated:
    def __init__(self, key):
        self.key = key

        if self.key == None:
            self.key = self.generate_new_key()

        self.number_to_order = {
            1: self.TurnRows,
            2: self.InvertBytes,
            3: self.SubBytes
        }

        self.ORDER_ROUND_KEY = {
            1: [1, 2, 3, 1, 3],
            2: [3, 1, 2, 3, 3],
            3: [3, 1, 1, 2, 3],
            4: [3, 1, 3, 1, 2],
            5: [3, 1, 3, 2, 1],
            6: [3, 3, 2, 1, 3],
            7: [3, 2, 1, 1, 3],
            8: [3, 1, 3, 2, 1],
            9: [3, 3, 2, 1, 3],
            10: [3, 2, 1, 1, 3],
            11: [2, 1, 3, 1, 3],
            12: [1, 2, 3, 1, 3],
            13: [3, 1, 2, 3, 3],
            14: [3, 1, 1, 2, 3]
        }

    def generate_new_key(self):
        curr_key = ""
        for i in range(32):
            curr_key += format(random.randint(0, 255), "02x")

        return curr_key

    def divide_block(self, key, block_size=4):
        if (len(key)/2)%block_size != 0:
            raise Exception("Size of key isn't appropriate, isn't divisible by " + str(block_size)) # --> Make sure key is divisible by 4
                                                                                                    #     To put it in the blocks of 4 hexadecimal char.

        block_key = []
        for i in range(len(key)//block_size//2):
            curr_block = []
            for j in range(block_size):
                curr_char = key[i*8+j*2] + key[i*8+j*2+1]
                curr_block.append(curr_char)
            block_key.append(curr_block)

        return block_key

    def reductKey(self, key):
        return key[:4], key[-4:]

    def TurnRows(self, roundKey):
        char = roundKey.pop(0)
        roundKey.append(char)
        return roundKey

    def InvertBytes(self, roundKey):
        r_key = roundKey.copy()
        for i in range(len(roundKey)):
            r_key[i] = roundKey[i][1] + roundKey[i][0]

        return r_key

    def SubBytes(self, roundKey):
        for i in range(len(roundKey)):
            roundKey[i] = roundKey[i].upper()  # --> Make all char uppercase to make sure we can get the value correctly

        r_key = roundKey.copy()
        for i in range(len(roundKey)):
            r_key[i] = Constants.AES_SBOX.get(roundKey[i])

        return r_key

    def _get_round_keys(self, key):
        key = self.divide_block(key)
        first_block, second_block = self.reductKey(key)

        roundKeys = []

        for i in range(1, 8):
            currRoundKey = first_block.copy()

            for instruction in self.ORDER_ROUND_KEY.get(i): # type: ignore

                for i,block in enumerate(currRoundKey):
                    currRoundKey[i] =  self.number_to_order.get(instruction)(block) # type: ignore

            roundKeys.append(currRoundKey)

        for i in range(8, 15):
            currRoundKey = second_block.copy()

            for instruction in self.ORDER_ROUND_KEY.get(i): # type: ignore

                for i,block in enumerate(currRoundKey):
                    currRoundKey[i] =  self.number_to_order.get(instruction)(block) # type: ignore

            roundKeys.append(currRoundKey)

        return roundKeys
    
#keygen = KeyRelated(None)

#print(keygen.generate_new_key())

"""
4f9060e21fd01a01266ea0004289bd14d2b30aea5e288a694c9efa5156edba12
97533fdd925277c5c86a1c6f68fd54540e5dd468193abf85616399ac105911a3
8e4eabfdc4b2f9578b9a344389afd2995222c59dd7f0a20903f2991f92c88324
a015d6c1dec6a3b7cb8b31fef01822de4c1bbccd40566e120074271b0e3011e7
401cd008eeb91bdafd75c97ef2d270078afcd12985a34c9f7036d4389ce09e79

459d6227c7148ee87f265770a78478eacae5aa9606cc97b19fe3bd9b69022e82





"""