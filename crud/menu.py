from itertools import cycle
from random import choices
import pyfiglet
from InquirerPy import inquirer
from colorama import Fore, init
import os
from crud.tareas_jira import listar_tareas
from models.task import TareaJira


def mostrar_banner():
    banner = pyfiglet.figlet_format("JIRA CONSOLA", font="slant")
    print(Fore.CYAN + banner)
    print(Fore.YELLOW + "v0.1.0 - Gestión de Redes con Python\n")

def menu():
    mostrar_banner()

    opciones = listar_tareas()
    respuesta = inquirer.select(
        message="¿Qué acción deseas realizar?",
        choices=opciones,
        cycle=True  # Permite volver al principio al llegar al final de la lista
    ).execute()

    return respuesta