meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso🤢🤮😳",
            "LOL": "Una respuesta común a algo gracioso😂",
            "ROFL": "Una respuesta a una broma😊",
            "SHEESH": "Ligera desaprobacion😒",
            "CREEPY": "Atterrador, siniestro😱",
            "AGGRO": "Ponerse agresivo/enojado😡",
            "SKIBIDI TOILET": "Una cabeza en un inodoro🚽😀"
            }

while True:
    
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("¡palabra no encontrada!")
