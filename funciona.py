import pyautogui
import time

pyautogui.FAILSAFE = True

# Abrir menu iniciar
pyautogui.press("win")
time.sleep(1)

# Procurar navegador
pyautogui.write("Google Chrome")
time.sleep(1)
pyautogui.press("enter")
time.sleep(2)

# Ir para a barra de endereço
pyautogui.hotkey("ctrl", "l")
time.sleep(0.5)

# Digitar o link
pyautogui.write("https://padlet.com/biancacarolina/copa-da-escola-ure-leste-4-ycsjzktim98bh2kh")

# Entrar no site
pyautogui.press("enter")
time.sleep(3)

pyautogui.click(x=62, y=179)
time.sleep(3)

pyautogui.click(x=763, y=168)
time.sleep(3)

pyautogui.write("Orestes Rosolia")
time.sleep(2)
pyautogui.moveTo(x=686, y=662)
time.sleep(2)
pyautogui.scroll(-100000)
time.sleep(2)
pyautogui.click(x=545, y=516)
time.sleep(2)
pyautogui.click(x=976, y=614)
time.sleep(2)
pyautogui.click(x=1879, y=174)
time.sleep(2)
pyautogui.click(x=1704, y=439)
time.sleep(1)
pyautogui.write("e")

#comentario para loop

for i in range(28):
    time.sleep(3.5)
    pyautogui.click(x=1717, y=525)
    time.sleep(3.5)
    pyautogui.click(x=545, y=516)
    time.sleep(3.5)
    pyautogui.click(x=976, y=614)
    time.sleep(3.5)
    pyautogui.click(x=1879, y=174)
    time.sleep(3.5)
    pyautogui.click(x=1704, y=439)
    time.sleep(3.5)
    pyautogui.press("right")
    pyautogui.write("1")
pyautogui.click(x=1880, y=29)

for rodada in range(5):
    print(f"Rodando ciclo {rodada+1}")

    pyautogui.press("win")
    time.sleep(3)

    # Procurar navegador
    pyautogui.write("Google Chrome")
    time.sleep(1)
    pyautogui.press("enter")
    time.sleep(2)

    # Ir para a barra de endereço
    pyautogui.hotkey("ctrl", "l")
    time.sleep(0.5)

    # Digitar o link
    pyautogui.write("https://padlet.com/biancacarolina/copa-da-escola-ure-leste-4-ycsjzktim98bh2kh")

    # Entrar no site
    pyautogui.press("enter")
    time.sleep(3)

    pyautogui.click(x=62, y=179)
    time.sleep(3)

    pyautogui.click(x=763, y=168)
    time.sleep(3)

    pyautogui.write("Orestes Rosolia")
    time.sleep(3)
    pyautogui.moveTo(x=686, y=662)
    time.sleep(3)
    pyautogui.scroll(-100000)
    time.sleep(3)
    pyautogui.click(x=545, y=516)
    time.sleep(3)
    pyautogui.click(x=976, y=614)
    time.sleep(3)
    pyautogui.click(x=1879, y=174)
    time.sleep(3)
    pyautogui.click(x=1704, y=439)
    time.sleep(6)
    pyautogui.write("v")

    # loop interno (28 vezes)
    for i in range(28):
        time.sleep(3.5)
        pyautogui.click(x=1717, y=525)
        time.sleep(3.5)
        pyautogui.click(x=545, y=516)
        time.sleep(3.5)
        pyautogui.click(x=976, y=614)
        time.sleep(3.5)
        pyautogui.click(x=1879, y=174)
        time.sleep(3.5)
        pyautogui.click(x=1704, y=439)
        time.sleep(3.5)
        pyautogui.press("right")
        pyautogui.write("1")

    # fechar aba/janela
    pyautogui.click(x=1880, y=29)
    time.sleep(3)