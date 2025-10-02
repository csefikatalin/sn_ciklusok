
def szamok_1_10_ig():
    """ írjuk ki a számokat 1-től 10 ig """
    """ valamiylen utasítások ismétlésére ciklusokat """
    """ kell egy ciklusváltozó """
    cv=1
    while (cv<=10):
        """ ciklusmag """
        if (cv==9):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv+=2
    print("\n")
    print('itt a ciklus vége')


szamok_1_10_ig()

def visszafele_10_tol_minusz2():
    cv=10
    while (cv>=-2):
        """ ciklusmag """
        if (cv==-2):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv-=1
    print("\n")
    print('itt a ciklus vége')


visszafele_10_tol_minusz2()

def szamok_a_b_ig_egyesevel(a:int,b:int):
    cv=a
    while (cv<=b):
        """ ciklusmag """
        if (cv==b):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv+=1
    print("\n")
    print('itt a ciklus vége')

szamok_a_b_ig_egyesevel(3,8)

""" írj metódust, amelyik:
1. kiírja két szám között az  páros számokat!
2. kiírja két szám között a négyzetszámokat!
3. Bekér a felhasználótól egy egész számot és kiírja a szám osztóit!
4. Egy számról eldönti, hoyg prímszám-e? 
5. Kiírja egy adott számig a prímszámokat!

"""

def paros_szamok(a:int, b:int):
    """ írjuk ki a számokat 1-től 10 ig """
    """ valamiylen utasítások ismétlésére ciklusokat """
    """ kell egy ciklusváltozó """
    print("Páros számok")
    cv=a
    while (cv<=b):
        """ ciklusmag """
        if (cv%2==0):
            if (cv>=b-1):
                print(cv,end=" ")
            else:
                print(cv,end=", ")                    
        cv+=1
    print("\n")
    print('itt a ciklus vége')

#paros_szamok(1, 15)

def szam_osztoi():
    print("szám osztói")
    szam=int(input("egész szám: "))
    cv=1
    while (cv<=szam):
        if(szam%cv==0):
            print(cv, end=", ")
        cv+=1
    
    print("szám osztói")

#szam_osztoi()

def prime_e(szam:int):
    print("prím-e")  
    """itt ellenőrizni kell, hogy a szam értéke csak pozitív lehet, szam>1"""
    oszto_db=0 
    cv=1
    while (cv<=szam):
        if(szam%cv==0):
            oszto_db+=1
        cv+=1
    print("az osztók száma", oszto_db)
    if oszto_db==2:
        return True
    else:
        return False

eredmeny=prime_e(0)
print(eredmeny)

def primek(n:int):
    cv=1
    while cv<n:
        if (prime_e(cv)):
            print(cv, end=", ")
        cv+=1


