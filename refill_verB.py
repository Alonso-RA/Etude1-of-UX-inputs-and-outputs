item = {
    "zana": 5,
    "choc": 5
}
display_name = {
    "zana": "zanahoria",
    "choc": "chocolate"
}

MIN_STOCK = 3
MAX_STOCK = 8

import sys

try:
    import msvcrt  # Windows

    def _read_one_char():
        ch = msvcrt.getch()
        try:
            ch = ch.decode("utf-8", errors="ignore")
        except Exception:
            ch = ""
        return ch

except ImportError:
    import termios
    import tty  # Mac / Linux

    def _read_one_char():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch


def get_choice(prompt, valid_words):
    """
    Lee tecla por tecla (sin Enter) y va acumulando hasta que el buffer
    coincide EXACTAMENTE con una de las palabras/valores válidos en
    valid_words (por ejemplo ['1','2','3','*/'] o ['zana','choc','*/']).
    Soporta borrar con Backspace/Delete antes de completar la palabra.
    """
    print(prompt, end="", flush=True)
    buffer = ""
    max_len = max(len(w) for w in valid_words)
    while True:
        ch = _read_one_char()

        if ch in ("\x03",):  # Ctrl+C
            raise KeyboardInterrupt

        if ch in ("\x08", "\x7f"):  # Backspace (Windows) / Delete (Mac-Linux)
            if buffer:
                buffer = buffer[:-1]
                print("\b \b", end="", flush=True)  # borra el último caracter en pantalla
            continue

        if not ch or ch in ("\r", "\n"):
            # ignoramos Enter u otras lecturas vacías
            continue

        buffer += ch
        print(ch, end="", flush=True)  # eco en pantalla

        if buffer in valid_words:
            print()  # salto de línea tras completar la selección
            return buffer

        if len(buffer) >= max_len:
            # no coincide con nada válido -> se reinicia el buffer
            print(f"  ***  '{buffer}' no es válido, intenta de nuevo.")
            buffer = ""
            print(prompt, end="", flush=True)


def show_item():
    for product, qty in item.items():
        name = display_name[product]
        if qty <= MIN_STOCK:
            print(f"We have {name} + {qty}, kinda low (min {MIN_STOCK}). Order request sent to provider(s)")
        elif qty >= MAX_STOCK:
            print(f"We have {name} + {qty} : At Max cap ({MAX_STOCK}).")
        else:
            print(f"We have {name} + {qty}: We're good!")


def add_item():
    while True:
        add = get_choice(
            "Type zana or choc to add an unit, or */ to exit: ",
            ["zana", "choc", "*/"],
        )

        if add == "*/":
            break

        if item[add] >= MAX_STOCK:
            print(f"{display_name[add]} is already at max cap ({MAX_STOCK}), can't add more.")
            continue

        item[add] += 1
        print(f"{display_name[add]} stock is now {item[add]}")


def remove_item():
    while True:
        remove = get_choice(
            "Type zana or choc to remove an unit, or */ to exit: ",
            ["zana", "choc", "*/"],
        )

        if remove == "*/":
            break

        if item[remove] <= MIN_STOCK:
            print(f"{display_name[remove]} is already at min stock ({MIN_STOCK}), can't remove more.")
            continue

        item[remove] -= 1
        print(f"{display_name[remove]} stock is now {item[remove]}")


is_running = True
while is_running:
    print("Nancy Rae's Groceries and Liquor. Press the number")
    print("1- Show Inventory")
    print("2- Add item")
    print("3- Remove item")
    print("*/- Good-bye")
    choice = get_choice("Select an option: ", ["1", "2", "3", "*/"])
    if choice == '1':
        show_item()
    elif choice == '2':
        add_item()
    elif choice == '3':
        remove_item()
    elif choice == '*/':
        is_running = False
    else:
        print("Get serious!")

