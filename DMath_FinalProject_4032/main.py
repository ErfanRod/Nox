import random

# faster Power Mod 
def fastPowMod(paye, tavan, mod):
    result= 1
    paye %=  mod
    while tavan >0:
        if tavan %2== 1:
            result=(result *paye)% mod
        paye =(paye* paye) %mod
        tavan//= 2
    return result

# test miller
#k => tekrarr
def MillerRabin(n,k=10): 
    if n in  (2, 3):
        return  True
    if n <=1 or n%2== 0:
        return False
    
    # make a metod to find 1000 first prime number later
    small_primes =[3 ,5,7,11,13,17,19,23,29,31,37,41,43,47,53]
    for p in small_primes :
        if n%p==0 and n!=p:
            return False


    # n-1 = 2^r * d
    r, d= 0,n - 1
    while d%2== 0:
        d //=  2
        r +=1

    # bigger k safer resualt
    for _ in range(k):
        a= random.randrange(2, n - 1)
        x= fastPowMod(a, d, n)
        if x== 1 or x ==n - 1:
            continue
        for _ in range(r-1):
            x = fastPowMod(x ,2, n)
            if x == n-1:
                break
        else:
            return False
    return True

# big prime number
def gen_Big_Prim(bits=512):
    while True:
        temp_prime =random.getrandbits(bits)| 1 # odds only
        if MillerRabin(temp_prime ,20): # 20 => safer result
            return  temp_prime
        
def gcd(a, b):
    while  b:
        a,b =b,a % b
    return a

# revesre oglidos
def egcd(a ,b):
    if b==0:
        return (a,1,0)
    g, x1, y1 = egcd(b,a%b)
    x = y1
    y = x1-(a // b) * y1
    return (g ,x, y)

def findD(a ,m):
    g, x, y= egcd(a, m)
    if g !=1:
        raise ValueError("gcc is not 1.")
    return x % m

def buildRSA(p, q, e_pref=65537):
    if p== q:
        raise ValueError("p cant eqal to q")
    n = p*q
    phi =(p - 1)*(q - 1)

    #e_pref=65537
    e = e_pref
    if gcd(e, phi)!=1:
        # look for another e
        for candidate in range(3, 65537, 2):
            if gcd(candidate, phi) == 1:
                e =candidate
                break
        else:
            raise ValueError("we coudent find a e ")

    d = findD(e,phi)
    return (n,e),(n, d), phi



def text_to_int(text):
    return int.from_bytes(text.encode('utf-8'), byteorder='big')

def int_to_text(number):
    length = (number.bit_length() + 7) // 8 #neded byte
    return number.to_bytes(length, byteorder='big').decode('utf-8')

def encrypt(m_int, public_key):
    n, e = public_key
    if m_int >= n:
        raise ValueError("m_int >= n")
    return fastPowMod(m_int, e, n)

def decrypt(c_int, private_key):
    n, d = private_key
    return fastPowMod(c_int, d, n)

#test
p =gen_Big_Prim(128) 
q =gen_Big_Prim(128)
pub,priv,phi = buildRSA(p, q)
n, e =pub
n, d =priv
message=input("input your massage :")


print("p =", p)
print("q =", q)
print("n =", n)
print("phi(n) =", phi)
print("public (n, e) =", pub)
print("private (n, d) =", priv)

print("massage", message)

m_int = text_to_int(message)
print("text_to_int", m_int)

c_int = encrypt(m_int, pub)
print("encrypt", c_int)

m2_int = decrypt(c_int, priv)
print("decrypt", m2_int)

recovered = int_to_text(m2_int)
print("recovered", recovered)



