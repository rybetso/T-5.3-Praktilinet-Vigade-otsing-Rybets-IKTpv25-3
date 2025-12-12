# 💻 Ülesanne: Paranda programm ja lisa kommentaarid
# Kopeeri allolev programm ning kleebi see Visual Studio’sse (VS).

# Käivita ja otsi vead.

# Paranda kood ning lisa iga paranduse juurde kommentaar (# parandatud: ...).

# Lisa ka docstring iga funktsiooni algusesse (kolmekordsed jutumärgid """ ... """), mis selgitavad mida iga funktsioon teeb.

# Kui programm töötab korrektselt, võrdle tulemust allpool toodud piltidega, kus on näidatud õige koodiversioon.

# Kui kõik klapib, salvesta fail nimega: arvud_loendis_parandatud.py

# Antud kood: 
from random import *
from funktsioonid import*

def vahetus():
    abi=a
    a=b
    b=abi
    #a,b = b,a
    return a,b

def generaator(n,loend,a,b):
    for i in range (n):#oli vaja ()
        loend.append(randint(a,b))#loend(append(randint(a,b))),vale syntax
    

def jagamine(loend,p,n,nol):
    for el in loend:
        if el>0:
            p.append(el)#oli vaja n.append ei n(append),vale syntax
        elif el>0: #oli vaja tingimus
            n.append(el)#oli vaja n.append ei n(append),vale syntax
        else:
            nol.append(el)#oli vaja n.append ei n(append),vale syntax

def keskmine(loend): 
    n=len(loend)
    if n==0:
        kesk=0
    else:
        sum=0
        for i in loend:
            sum+=i
            kesk=round(sum/n,2)
    return kesk

def lisamine(loend,el):
    loend.append(el)
    loend.sort()
s=[]
null=[]
pos=[]
neg=[]
#Põhifunktsioon
def arvud_loendis():
    print("Andmed:")   
    try:
        n = abs(int(input("Mitu täisarvu genereerime loendisse? =>")))
        mini = int(input("Sisesta vahemiku minimaalne arv =>"))
        maxi = int(input("Sisesta vahemiku maksimaalne arv =>"))
    except ValueError:
        print("Palun sisesta ainult täisarve!")
        return
n=abs(int(input("Mitu täisarvu genereerime loendisse? => ")))
mini=int(input("Sisesta vahemiku minimaalne arv => "))
maxi=int(input("Sisesta vahemiku maksimaalne arv => "))
if mini>=maxi:
        vahetus(mini,maxi)
generaator(n,s,mini,maxi)
print()
print("Tulemused:")
print("Saadud loend alates",mini,"kuni",maxi,s)
s.sort() #oli sort(s)
print("Sorteeritud loend", s) #puudus koma
jagamine(s,pos,neg,null) #null puudus
print("Positiivsete elementide loend",pos)
print("Negatiivsete elementide loend",neg)
print("Null-elementide loend:", null)
kesk=keskmine(pos) #vale parameeter oli
lisamine(s,kesk)
print("Positiivsete keskmine:",kesk)
kesk=keskmine(neg)
lisamine(s,kesk)
print("Negatiivsete keskmine:",kesk)
print("Lisame keskmised algsesse massiivi:")
s.sort() #oli sort(s)
print(s)


#Põhifunktsiooni käivitus
arvud_loendis() #oli vaja ()

            