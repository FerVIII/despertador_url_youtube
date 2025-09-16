# Reloj Despertador con YouTube

Este proyecto es un **reloj despertador en Python** que permite abrir automáticamente un enlace de YouTube a la hora configurada.  
Ideal para despertarse con música, vídeos o cualquier contenido en YouTube.

---

## Características

- Configura la hora de la alarma en formato 24h (HH:MM).
- Abre automáticamente un enlace de YouTube cuando llegue la hora.
- Revisa la hora cada 10 segundos para no consumir muchos recursos.
- Fácil de usar y personalizable.

---

## Captura de pantalla

![Reloj Despertador](images/imagen_1.png)
![Reloj Despertador](images/imagen_2.png)

---

## Requisitos

- Python 3.8 o superior
- Bibliotecas estándar de Python (`time`, `webbrowser`)
  > No requiere instalación adicional.

---

## Estructura del proyecto

reloj_despertador/
│
├── reloj_despertador.py # Script principal
├── README.md # Este archivo
└── images/
└── imagen_1.png # Captura de pantalla del proyecto

---

## Cómo ejecutar

1. Clona el repositorio:

```bash
git clone git@github.com:TU_USUARIO/reloj_despertador.git
cd reloj_despertador


2. Ejecuta el script:

python reloj_despertador.py


3. Introduce la hora de la alarma y la URL de YouTube cuando se te solicite.
El programa esperará hasta que llegue la hora y abrirá automáticamente el vídeo.

## Personalización

Puedes cambiar el tiempo de espera entre comprobaciones modificando el parámetro en time.sleep(10) del script.

Puedes usar cualquier URL de YouTube para despertar con la música o vídeo que prefieras.

Licencia

Proyecto open-source, libre para usar, modificar y redistribuir.
```
