import math
import numpy as np
import time
import random




Alph=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z","",' ']
e=len(Alph)
def num(s):
    e=[]
    p=0
    for i in range(len(s)):
        l=s[i].upper()
        for z in range(len(Alph)):
            if(l==Alph[z]):
                e.append(z)
    return e
def vector(s):
    e=[[]]
    z=True
    i=0
    p=0
    c=1
    a=[]
    while(len(s)%3!=0):
        s.append(26)
    for i in range(len(s)):
        a.append(s[i])
        if((len(a)%3)==0):
            e.append(a)
            a=[]
    del e[0]
    return e
def Matrixe(s):
    z=[[1,3,-2],[2,5,-9],[-3,-5,25]]
    s=np.array(s)
    z=np.array(z)
    return s@z
def encrpytletter(s):
    e=Matrixe(vector(num(s)))
    print(e)
    o=e.tolist()
    return o
def decrypt(s):
    z=[[80,-65,-17],[-23,19,5],[5,-4,-1]]
    s=np.array(s)
    z=np.array(z)
    p=s@z
    o=p.tolist()
    a=[]
    q=''
    for i in range(len(o)):
        r=o[i]
        for z in range(len(r)):
            a.append(r[z])
    for i in range(len(a)):
        l=round(a[i])
        for z in range(len(Alph)):
            if(l==z):
                q=q+Alph[z]
    return q

"""
__=input("Enter Text")
word=encrpytletter(__)
print(word)
print(decrypt(word))

"""

"""
#Test
## test_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
massive_text = "".join(random.choice(test_chars) for _ in range(30000))
print("Generated text length:"+str({len(massive_text)})+"characters.")
print("Starting benchmark")
start_encrypt=time.time()
encrypted_data = encrpytletter(massive_text)
end_encrypt = time.time()
start_decrypt = time.time()
decrypted_data = decrypt(encrypted_data)
end_decrypt = time.time()
is_successful = (massive_text == decrypted_data)
print("--- Benchmark Results ---")
print(f"Encryption Time: {end_encrypt - start_encrypt:.4f} seconds")
print(f"Decryption Time: {end_decrypt - start_decrypt:.4f} seconds")
print(f"Total Roundtrip: {(end_decrypt - start_encrypt):.4f} seconds")
print(f"Success Verification: {is_successful}") 
"""

