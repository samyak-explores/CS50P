def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    if (req_len(s) == True
     and
     misc(s) == True
     and
     f2_letters(s) == True
     and
     nformat(s) == True):
        return True
    return False

def nformat(w):
     if (num_purity(w) == True
         and
         notlead_zero(w) == True):
         return True
     return False

def num_purity(code):
    ck = ""
    ck1 = ""


    for c in range(2,len(code)):
        if code[c].isdigit() :
            ck = ck  + code[c]
            st = c
            break

    if ck == "":
         return True
    else:
         for c1 in range(st,len(code)):
               ck1 = ck1  + code[c1]



    if ck1.isdigit():
        return True
    elif ck == "":
        return True
    else:
        return False


def notlead_zero(code):
    ck2 = ""
    ck3 = ""


    for c2 in range(2,len(code)):
        if code[c2].isdigit() :
            ck2 = ck2  + code[c2]
            st1 = c2
            break

    if ck2 == "":
             return True
    else:
        for c3 in range(st1,len(code)):
                ck3 = ck3  + code[c3]


    if ck3.startswith('0'):
         return False
    return True



def f2_letters(ftwo):
    ft = ftwo[0:2]
    if ft.isalpha() == True:
        return True
    else:
        return False

def misc(sign):
    if sign.isalnum() == True:
        return True
    else:
        return False

def req_len(l):
    n = len(l)
    if 2 <= n <= 6:
        return True
    else:
        return False
main()
