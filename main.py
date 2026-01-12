from crud.menu import menu
from crud.tareas_jira import listar_tareas

opcion = menu()

match opcion:
    case "":
