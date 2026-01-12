from atlassian import Jira
from dotenv import load_dotenv
import os
from models.task import TareaJira

load_dotenv()


# Configuración de acceso
JIRA_URL = os.getenv("JIRA_URL")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_TOKEN")

# Inicializar el cliente
jira = Jira(
    url=JIRA_URL,
    username=EMAIL,
    password=API_TOKEN,
    cloud=True
)

def listar_tareas():
    tareas = jira.jql('project = "PB" AND issuetype = "Task"')

    tareas_opcion = []

    for tarea in tareas['issues']:
        tareas_opcion.append({"name": f"{tarea['key']} - {tarea['fields']['summary']}", "value": tarea['key']})

    return tareas_opcion

if __name__ == "__main__":
    # Para listar solo Epics
    epics = jira.jql('project = "PB" AND issuetype = "Epic"')

    # Para listar solo Tareas
    tareas = jira.jql('project = "PB" AND issuetype = "Task"')

    tareas_jira = []

    print("Tareas:")
    for issue in tareas.get('issues', []):
        assignee = issue['fields'].get('assignee')
        tarea = TareaJira(
            key=issue['key'],
            titulo=issue['fields']['summary'],
            descripcion=issue['fields'].get('description'),
            asignado=assignee['displayName'] if assignee else "Sin Asignar",
            estado=issue['fields']['status']['name'],
        )
        tareas_jira.append(tarea)

    for tarea in tareas_jira:
        print(tarea)