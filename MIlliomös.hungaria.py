kerdes = []
talalat = True
darabok = []
nyeremeny  = 5000
f = open("kérdések.txt", "r", encoding="utf-8")
sorok = f.readlines()
f.close()


print("Üdvözöljük a 'Legyen Ön is Milliomos' játékunkban.")
print("Köszönjük, hogy játszol a játékunkkal. Tisztelettel : Szabó Júlia, Faragó Dávid és Némedi-Varga Máté")

class kerdesek:
    def __init__(self, kerdes, av, bv, cv, dv, jo):
        self.kerdes = kerdes
        self.av = av
        self.bv = bv
        self.cv = cv
        self.dv = dv
        self.jo = jo

for  i in range(0, len(sorok), 5):
        darabok1 = sorok[i].replace("\n", "")
        darabok2 = sorok[i+1].replace("\n", "")
        darabok3 = sorok[i+2].replace("\n", "")
        darabok4 = sorok[i+3].replace("\n", "")
        darabok5 = sorok[i+4].replace("\n", "")
        if "!" in darabok2:
            darabok2 = darabok2.replace("!", "")
            darabok6 = "a"
        if "!" in darabok3:
            darabok3 = darabok3.replace("!", "")
            darabok6 = "b"
        if "!" in darabok4:
            darabok4 = darabok4.replace("!", "")
            darabok6 = "c"
        if "!" in darabok5:
            darabok5 = darabok5.replace("!", "")
            darabok6 = "d"
        m = kerdesek(darabok1, darabok2, darabok3, darabok4, darabok5, darabok6)
        kerdes.append(m)


for i in range(15):
        print(kerdes[i].kerdes)
        print(kerdes[i].av)
        print(kerdes[i].bv)
        print(kerdes[i].cv)
        print(kerdes[i].dv)
        megoldas = input("Melyik a helyes válasz: ")
        megoldas = megoldas.lower()
        if megoldas == kerdes[i].jo:
            print("helyes válasz")
            nyeremeny *= 2
            talalat = True
            print(f"Jelenleg ennyit nyernél: {nyeremeny}")
        elif megoldas != kerdes[i].jo:
            print ("nem talált")
            talalat = False
            break