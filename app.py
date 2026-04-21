# Programa para jugar el juego del ahorcado
import random

# Definir funcion que obtiene palabra
def get_word(categoria):
    archivo = ""

    if categoria == "1":
        archivo = "comidas.txt"
    elif categoria == "2":
        archivo = "videojuegos.txt"
    elif categoria == "3":
        archivo = "paises.txt"
    elif categoria == "4":
        archivo = "marcas.txt"
    else:
        archivo = "personajes.txt"


    with open(archivo, "r", encoding="utf-8") as f:
        words = f.read().split("\n")

    index = random.randint(0, len(words) - 1)
    return words[index].lower()


# Definir funcion que pinte el ahorcado
def draw(errors):
    match(errors):
        case 0:
            ahorcado = '''
            |----------
            |          
            |                  
            |          
            |         
            |          
            |__________
            '''
        case 1:
            ahorcado = '''
            |----------
            |    |         
            |    O              
            |          
            |         
            |          
            |__________
            '''
        case 2:
            ahorcado = '''
            |----------
            |    |        
            |    O             
            |    |          
            |         
            |          
            |__________
            '''
        case 3:
            ahorcado = '''
            |----------
            |    |      
            |    O             
            |   /|\\     
            |         
            |          
            |__________
            '''
        case 4:
            ahorcado = '''
            |----------
            |    |      
            |    O             
            |   /|\\     
            |    |     
            |          
            |__________
            '''
        case 5:
            ahorcado = '''
            |----------
            |    |      
            |    O             
            |   /|\\     
            |    |   
            |   / \\      
            |__________
            '''
        case _:
            ahorcado = ""

    print(ahorcado)


# Escribe palabra con guiones y letras
def write_word(word, chars=""):
    dashed_word = "_ " * len(word)

    for char in chars:
        new_word = ""
        for i in range(len(word)):
            if char == word[i]:
                new_word += char + " "
            else:
                new_word += dashed_word[i * 2 : i * 2 + 2]
        dashed_word = new_word

    return dashed_word


# Definir funcion juego
def game():

    # menu
    while True:
        print("-------MENU--------")
        print("1. Comidas")
        print("2. Videojuegos")
        print("3. Países")
        print("4. Marcas")
        print("5. Personajes")
        print("-------------------")

        categoria = input("Elige una opción: ")

        if categoria in ["1", "2", "3", "4", "5"]:
            break
        else:
            print("Opción inválida\n")

    # obtener palabra
    word = get_word(categoria)

    print("\n¡Juego del ahorcado!")
    print("Adivina la palabra:\n")

    errors = 0
    chars = ""

    print(write_word(word))

    while True:
        print("\nLetras usadas:", chars)

        char = input("Escribe una letra o la palabra completa: ").lower()

        # Evitar repetir letras
        if char in chars:
            print("Ya usaste esa letra")
            continue

        # Validar entrada
        if len(char) > 1 and char != word:
            print("Ingresa solo una letra o intenta adivinar la palabra completa")
            continue

        # Acierto
        if (len(char) == 1 and char in word) or char == word:
            chars += char
            result = write_word(word, chars)
            print(result)

            if result.replace(" ","") == word:
                print("\n¡Ganaste! 🎉")
                break

        else:
            errors += 1
            draw(errors)

            if errors == 6:
                print("\nBuuuuu Perdiste 😢")
                print("La palabra era:", word)
                break


# Inicio de programa
if __name__ == '__main__':
    game()