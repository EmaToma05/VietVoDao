import random, os
from IPython.display import display, Image, clear_output


principi = {
    1: "Raggiungere il più alto livello dell'arte per servire l'umanità",
    2: "Essere fedele all'ideale del Viet Vo Dao ed essere devoto alla sua causa",
    3: "Essere sempre uniti, rispettare maestri e anziani e amare i condiscepoli",
    4: "Rispettare rigorosamente la disciplina, porre l'onore al di sopra di tutto",
    5: "Rispettare le altre arti, non usare il viet vo dao che per legittima difesa",
    6: "Coltivare la conoscenza, forgiare lo spirito, progredire nella Via",
    7: "Vivere con probità, semplicità, fedeltà e nobiltà d'animo",
    8: "Sviluppare una volontà d'acciaio, vincere le difficoltà",
    9: "Essere lucido, perseverante, attivo",
    10: "Essere maestro di sé stesso, modesto, rispettoso, tollerante e progredire giudicando sé stesso"
}
leggi = [
    "legge dei tre principi",
    "tre elementi creatori",
    "evoluzione permanente",
    "eterna ripetizione"
]
meridiani = {
    "polmoni": 11,
    "intestino crasso": 20,
    "stomaco": 45,
    "milza - pancreas": 21,
    "cuore": 9,
    "intestino tenue": 19,
    "vescica": 67,
    "reni": 27,
    "maestro del cuore": 9,
    "triplice riscaldatore": 23,
    "vescicola biliare": 44,
    "fegato": 14,
    "vaso governatore": 27,
    "vaso di concezione": 24
}

bat_quai = [
    "cielo_anteriore", 
    "cielo_posteriore"
]

def ripasso_principi():
    l = [_ for _ in range(1, 11)]
    random.shuffle(l)
    for i in l:
        print(f"Principio {i}")
        input()
        print(principi[i] + "\n")
    pass

def ripasso_meridiani():
    l = list(meridiani.keys())
    random.shuffle(l)
    for i in l:
        clear_output()
        print(f"Meridiano: {i}")
        input()
        print(f"{meridiani[i]} punti")
        input()
        display(Image(f"{i}.png"))
    pass
def ripasso_bat_quai():
    clear_output()
    display(Image("bat_quai.png"))
    input()
    for i in bat_quai:
        clear_output()
        print(i)
        input()
        display(Image(f"{i}.png"))
        
    pass
def ripasso_leggi():
    for i in leggi:
        print(leggi[i])
        input()
    pass
        
argomento = " "
while argomento != "":
    print("(1): principi\n(2): leggi\n(3): meridiani\n(4): bat quai")
    argomento = input("Che argomento vuoi ripassare? ")
    if argomento == "1":
        ripasso_principi()
    elif argomento == "2":
        ripasso_leggi()
    elif argomento == "3":
        ripasso_meridiani()
    elif argomento == "4":
        ripasso_bat_quai()
    else:
        break
    
    