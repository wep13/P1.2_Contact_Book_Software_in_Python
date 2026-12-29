> **Project of the Master in AI Engineering — Module “Python Programming”**  
> Student: Michele Assirelli

# Rubrica

A command-line contact book written in Python ("rubrica" is Italian for "address book"). It lets you add, search, modify and delete contacts, which are saved to a JSON file and reloaded every time the program starts.

## Requirements

- Python 3.6 or higher
- No external libraries: it only uses the standard modules `re`, `json` and `os`

## Getting started

```bash
git clone <repository-url>
cd <repository-folder>
python main.py
```

On first launch, the program creates the `rubrica.json` file in the folder it is run from.

## Commands

| Command | Description |
|---|---|
| `visualize` | Shows all the contacts |
| `search` | Searches for a contact by name and surname |
| `add` | Adds a contact |
| `modify` | Modifies an existing contact |
| `delete` | Deletes a contact |
| `help` | Shows the available commands |
| `close` | Closes the program |

## Example

```text
Insert a command: add
Input the name of the contact to add
mario
Input the surname of the contact to add
rossi
Input the phone of the contact to add
+393331234567
Input the email of the contact to add (press enter if unknown)
mario.rossi@example.com
Added to the rubrica the contact Mario, Rossi

Insert a command: visualize
Name: Mario, Surname: Rossi, Phone: +393331234567, e-mail: mario.rossi@example.com
```

## Data rules

- **Name and surname:** required. Letters, spaces, hyphens and apostrophes are allowed; initials are capitalized automatically.
- **Phone:** required. Only digits and the `+` symbol are allowed, without spaces.
- **Email:** optional. If provided, it must contain an `@` and a domain with a dot.
- **Duplicates:** two contacts cannot share the same name and surname.

When modifying a contact, press Enter to keep the current value of a field.

## Project structure

```text
├── main.py         # Program entry point and command loop
├── functions.py    # Rubrica and Contact classes, command functions
├── README.md
└── .gitignore
```

- `Rubrica` manages the contact list, saving and loading.
- `Contact` represents a single contact and validates its data.

## Data storage

Contacts are saved to `rubrica.json` after every addition, change or deletion. The file is excluded from the repository through `.gitignore`, because it may contain personal data.
