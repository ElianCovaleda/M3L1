import random
from flask import Flask

app = Flask(__name__)

lista = [
    "La mayoría de las personas con adicción tecnológica sienten estrés cuando no tienen acceso a sus dispositivos.",
    "Más del 50% de personas entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "Más del 60% de las personas responde mensajes de trabajo en menos de 15 minutos fuera del horario laboral.",
    "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación moderna.",
    "Una forma de combatir la dependencia tecnológica es realizar actividades que mejoren el estado de ánimo.",
    "Elon Musk afirma que las redes sociales están diseñadas para mantenernos enganchados.",
    "Las redes sociales recopilan datos que pueden influir en nuestro comportamiento.",
    "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos."
]

@app.route("/")
def hello_world():
    return f'''<h1>Página de inicio</h1>
    <p><a href="/random_fact">Datos interesantes</a><br />
    <a href="/moneda">lanza la moneda</a><br />
    <a href="//www.google.com">Ir a google</a>
    </p'''
    #return f'<h1>Dato interesante</h1><p>{random.choice(lista)}</p>'

@app.route("/random_fact")
def random_fact():
    return f'''
        <h1>Dato interesante</h1>
        <p>{random.choice(lista)}</p>
        <a href="/">Volver al inicio</a>
    '''
@app.route("/moneda")
def tirar_moneda():
    return f'''
        <h1>Salió</h1>
        <p>{random.choice(["cara","cruz"])}</p>
        <a href="/">Volver al inicio</a>
    '''

app.run(debug=True)
