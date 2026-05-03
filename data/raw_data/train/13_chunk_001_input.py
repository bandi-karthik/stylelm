import sys
import time
import binascii
from blackbox import BlackBox

BIT_ARRAY_SIZE = 69997
HASH_PARAMETERS = [
    (1, 3, 104729),
    (2, 5, 104743),
    (3, 7, 104759),
    (5, 11, 104761),
    (7, 13, 104773),
    (11, 17, 104779),
    (13, 19, 104789),
]


def user_to_integer(user_id):
    encoded_user = user_id.encode('utf8')
    return int(binascii.hexlify(encoded_user), 16)


def bloom_filter_hashes(user_id):
    user_value = user_to_integer(user_id)
    return [((a * user_value + b) % prime) % BIT_ARRAY_SIZE for a, b, prime in HASH_PARAMETERS]
