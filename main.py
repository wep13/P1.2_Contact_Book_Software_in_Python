import os
import json

from functions import(
    show_help,
    add,
    search,
    modify,
    visualize,
    delete,
    Rubrica
)

rubrica = Rubrica()

print('Type a command to execute an action. To see all the possible commands try with "help" \n')

#Verifica se il file della rubrica è presente nella cartella, altrimenti lo crea
if os.path.isfile("rubrica.json"):
    pass

else:
    with open("rubrica.json", mode='w', encoding='utf-8') as file:
        json.dump([], file)

#Se il file non è leggibile chiudiamo il programma, per non sovrascriverlo al primo salvataggio
try:
    rubrica.load()
except (KeyError, TypeError, ValueError) as e:
    print(f'Cannot read rubrica.json: {e}')
    raise SystemExit

while True:
    command = input('Insert a command: ')
    command = command.strip().lower()

    if command == 'help':
        print(show_help())

    elif command =='add':
        print(add(rubrica))
        rubrica.save()

    elif command =='search':
        print(search(rubrica))

    elif command =='modify':
        print(modify(rubrica))
        rubrica.save()

    elif command =='visualize':
        visualize(rubrica)

    elif command =='delete':
        print(delete(rubrica))
        rubrica.save()

    elif command =='close':
        print('Closing the program')
        break

    else:
        print('Invalid command')
        print(show_help())
