from conversoes import *
from collections import Counter

def cesar_enc(byte_array, deslocamento):
    res = []
    for b in byte_array:
        if (b >= 97 and b<=122):
            letra = b - 97
            nova_letra = (letra + deslocamento) % 26
            res.append(97 + nova_letra)
        else:
            res.append(b)
    return res

def cesar_dec(byte_array, deslocamento):
    return cesar_enc(byte_array, (26 - deslocamento) % 26)

def test_cesar():
    string = "um texto apenas com caracteres minusculos e sem acentos, caracteres que nao sao minusculos ou possuem acentos sao desconsiderados nas cifras de cesar e vigenere"
    bytes_cifrados = cesar_enc(string_para_ascii(string), 18)
    print(ascii_para_string(bytes_cifrados))
    print()
    bytes_originais = cesar_dec(bytes_cifrados, 18)
    print(ascii_para_string(bytes_originais))


# ex 01
def Ex01():
    txt_cifrado = "o jwro gsa ziho s ia aof acfhc bc qsbhfc rc qcfoqoc."
    bytes_cifrados = string_para_ascii(txt_cifrado) # ascii criptografado
    
    print("\nEx01")
    for chave in range(1,26):
        bytes_decifrados = cesar_dec(bytes_cifrados,deslocamento=chave)
        txt_decifrado = ascii_para_string(bytes_decifrados)
        print(f"Chave {chave}: {txt_decifrado}")


# ex 02

def Ex02():
    txt_cifrado = "r whpsr qdr dsdjd dv ohpeudqfdv, dshqdv hqvlqd d frqylyhu frp hodv."
    bytes_cifrados = string_para_ascii(txt_cifrado)
    vowel_List = string_para_ascii("aeo") # pos r - pos each key vowel list

    print("\nEx02")
    for vowel in vowel_List:
        deslocamento = ord('r') - vowel

        bytes_decifrados = cesar_dec(bytes_cifrados,deslocamento)
        txt_decifrado = ascii_para_string(bytes_decifrados)
        print(f"Chave: {vowel} -> {txt_decifrado}")
    

def Ex03():
    txt_cifrado = """
jx enwlnmxa jb kjcjcjb. nbcn yarwlryrx, zdn yjanln edupja, cnv dvj pajwmn
brpwrorljljx oruxbxorlj. n j unr mj ermj. xb oxacnb nbvjpjv xb oajlxb, xb onurinb
mnexajv xb carbcnb, xb yadmnwcnb udmrkarjv xb rwpnwdxb, n jbbrv ljvrwqj j
qdvjwrmjmn.
""" 
    cnt = Counter(c for c in txt_cifrado if 'a' <= c <= 'z')
    
    bytes_cifrados = string_para_ascii(txt_cifrado)
    mostCommon = cnt.most_common(1)[0][0]
    deslocamento = ord(mostCommon) - ord('a')
    
    print("\nEx03")

    print(f"Letra mais comum: {mostCommon}")
    print(f"Chave: {deslocamento}") 
    
    bytes_decifrados = cesar_dec(bytes_cifrados,deslocamento)
    txt_decifrado = ascii_para_string(bytes_decifrados)
    print(txt_decifrado)

if __name__ == "__main__":

    Ex01()
    Ex02()
    Ex03()
