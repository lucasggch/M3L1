from flask import Flask
import random
import string

app = Flask(__name__)

facts_list = [
    "Uso en el Aula: El 97% de los jóvenes entre 11 y 17 años utiliza su teléfono durante la jornada escolar",
    "Ansiedad por Desconexión: Un estudio en América Latina reveló que el 71% de las personas experimenta ansiedad ante la idea de estar incomunicados.",
    "Vivimos conectados todo el tiempo, pero cada vez cuesta más conectar con lo que realmente importa.",
    "La dependencia digital no empieza cuando usás mucho el celular, sino cuando no podés dejar de usarlo.",
    "Pasamos más tiempo mirando pantallas que mirando a las personas que tenemos al lado."
]

motivation_list = [
    "Desconectarte un rato también es cuidarte.",
    "La tecnología ayuda, pero el equilibrio importa.",
    "A veces el mejor momento ocurre lejos de la pantalla.",
    "No todo necesita una notificación.",
    "La vida real también merece tu atención."
]

riddles = [
    "🧙 ¿Qué tiene muchas teclas pero no puede abrir puertas?<br><br>Respuesta: Un teclado.",
    "🧙 ¿Qué sube y baja pero nunca se mueve?<br><br>Respuesta: La temperatura.",
    "🧙 ¿Qué tiene ojos pero no puede ver?<br><br>Respuesta: Una papa."
]

@app.route("/")
def home():
    return '''
    <html>
        <head>
            <title>Adicción a la Tecnología</title>
        </head>

        <body style="font-family: Arial; background-color: #111; color: white; text-align: center; padding-top: 50px;">

            <h1>📱 Adicción a la Tecnología</h1>

            <p>Bienvenido a nuestro sitio sobre la adicción a la tecnología.</p>

            <br>

            <a href="/facts">
                <button style="padding: 10px 20px; font-size: 16px;">
                    📚 Ver un dato aleatorio
                </button>
            </a>

            <br><br>

            <a href="/motivation">
                <button style="padding: 10px 20px; font-size: 16px;">
                    💡 Ver frase motivadora
                </button>
            </a>

        </body>
    </html>
    '''

@app.route("/facts")
def facts():
    return f'''
    <html>
        <body style="font-family: Arial; background-color: #222; color: white; text-align: center; padding-top: 50px;">

            <h1>📚 Dato Aleatorio</h1>

            <p>{random.choice(facts_list)}</p>

            <br>

            <a href="/facts">
                <button style="padding: 10px 20px; font-size: 16px;">
                    🔄 Otro dato
                </button>
            </a>

            <br><br>

            <a href="/">
                <button style="padding: 10px 20px; font-size: 16px;">
                    ⬅ Volver al inicio
                </button>
            </a>

        </body>
    </html>
    '''

@app.route("/motivation")
def motivation():
    return f'''
    <html>
        <body style="font-family: Arial; background-color: #1a1a1a; color: white; text-align: center; padding-top: 50px;">

            <h1>💡 Frase Motivadora</h1>

            <h2>{random.choice(motivation_list)}</h2>

            <br>

            <a href="/motivation">
                <button style="padding: 10px 20px; font-size: 16px;">
                    🔄 Otra frase
                </button>
            </a>

            <br><br>

            <a href="/">
                <button style="padding: 10px 20px; font-size: 16px;">
                    ⬅ Volver al inicio
                </button>
            </a>

        </body>
    </html>
    '''

@app.route("/secret")
def secret():

    moneda = random.choice(["Cara 🪙", "Cruz 🪙"])

    caracteres = string.ascii_letters + string.digits
    password = ''.join(random.choice(caracteres) for i in range(10))

    adivinanza = random.choice(riddles)

    return f'''
    <html>
        <body style="font-family: Arial; background-color: black; color: white; text-align: center; padding-top: 30px;">

            <h1>🔐 Página Secreta</h1>

            <h2>🪙 Lanzamiento de moneda</h2>
            <p>{moneda}</p>

            <hr>

            <h2>🔐 Generador de contraseñas</h2>
            <p>{password}</p>

            <hr>

            <h2>🧙 Adivinanza</h2>
            <p>{adivinanza}</p>

            <br>

            <a href="/secret">
                <button style="padding: 10px 20px; font-size: 16px;">
                    🔄 Generar nuevas cosas
                </button>
            </a>

            <br><br>

            <a href="/">
                <button style="padding: 10px 20px; font-size: 16px;">
                    ⬅ Volver al inicio
                </button>
            </a>

        </body>
    </html>
    '''

app.run(debug=True)
