import time
import webbrowser

def reloj_despertador(hora_alarma, url):
    print(f"Alarma configurada para las {hora_alarma}. Cuando llegue la hora, se abrirá el enlace de YouTube.")
    while True:
        hora_actual = time.strftime("%H:%M")
        if hora_actual == hora_alarma:
            print("¡Despierta! Abriendo YouTube...")
            webbrowser.open(url)
            break
        time.sleep(10)  # Revisa cada 10 segundos

if __name__ == "__main__":
    hora = input("Introduce la hora de la alarma (formato HH:MM, 24h): ")
    enlace = input("Introduce la URL de YouTube para la alarma: ")
    reloj_despertador(hora, enlace)