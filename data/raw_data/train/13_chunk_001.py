import sys 
import time 
import binascii
from blackbox import BlackBox

# using global filter bit array of length as given in the homrwork
M = 69997

# using the hash function hin given in the homework 
# f(x) = ((a*x + b)%p)%m

hash_params = [(1,3,104729),
               (2,5,104743),
               (3,7,104759),
               (5,11,104761),
               (7,13,104773),
               (11,17,104779),
               (13,19,104789)]

def myhashs(s):
    # conveeting the strng bytes to hex 

    user_int = int(binascii.hexlify(s.encode('utf8')),16)
    result = []
    for a,b,p in hash_params:
        h = ((a*user_int + b)%p)%M 
        result.append(h)
    return result
