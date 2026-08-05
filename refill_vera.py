import os
import sys
import msvcrt

RANGE_MIN = 0
RANGE_MAX = 10
INITIAL = 5
DEFAULT_LO = 3
DEFAULT_HI = 6

current = INITIAL
lo = DEFAULT_LO
hi = DEFAULT_HI
submenu = False
sel = 0


def clear():
    os.system("cls")


def status():
    if current == 0:
        return "No item in stock"
    if current == RANGE_MAX:
        return "Item qty. At full"
    if current <= lo:
        if current < lo:
            return "A second event can be actioned here"
        return "We’re kinda low"
    if current >= hi:
        if current > hi:
            return " A second event can be actioned here "
        return " We’re kinda high"
    return ""


def show():
    clear()
    if not submenu:
        print("")
        print("==================================")
        print("Nancy Rae´s liquor and grocery")
        print("===============")
        print("")
        print(f"We have: {current}")
        msg = status()
        if msg:
            print(f">> {msg}")
        print()
        print("Push + add,  - remove,  * config thresh,  / exit,  . reset")
    else:
        print("")
        print("=== Config. Threshold ===")
        lo_mark = "*" if sel == 0 else " "
        hi_mark = "*" if sel == 1 else " "
        print(f"  {lo_mark} Lo thresh [{lo}]")
        print(f"  {hi_mark} Hi thresh  [{hi}]")
        print()
        print("Push + adjust value,  * switch,  / exit submenu")


show()

while True:
    if msvcrt.kbhit():
        k = msvcrt.getch()
        if k == b"\xe0":
            msvcrt.getch()
            continue
        try:
            c = k.decode("ascii").lower()
        except Exception:
            continue

        if not submenu:
            if c == "+" and current < RANGE_MAX:
                current += 1
            elif c == "-" and current > RANGE_MIN:
                current -= 1
            elif c == "*":
                submenu = True
                sel = 0
            elif c == "/":
                clear()
                print("Saliendo...")
                break
            elif c == ".":
                current = INITIAL
        else:
            if c == "+":
                if sel == 0 and lo < hi - 1:
                    lo += 1
                elif sel == 1 and hi < RANGE_MAX:
                    hi += 1
            elif c == "-":
                if sel == 0 and lo > RANGE_MIN:
                    lo -= 1
                elif sel == 1 and hi > lo + 1:
                    hi -= 1
            elif c == "*":
                sel = (sel + 1) % 2
            elif c == "/":
                submenu = False

        show()

