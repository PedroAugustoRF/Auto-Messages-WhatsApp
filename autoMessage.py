import pywhatkit
import datetime
import time
tempo = datetime.datetime.now()
horario = tempo.strftime("%H:%M")
hora = input("Digite as horas do compromisso: \n")
comp = str(input(f"Agora diga o que você vai fazer as {hora}: \n")).upper()
numb = input("Digite seu numero (Formato: +55(ddd)(9xxxx-xxxx) \n")
while True:
    tempo = datetime.datetime.now()
    horario = tempo.strftime("%H:%M")
    if horario == (hora):
        print(f"Você tem {comp} agora as {hora}")
        pywhatkit.sendwhatmsg_instantly(f"{numb}", f"{comp} as {hora}!!!")
        time.sleep(5)
    else:
        time.sleep(5)