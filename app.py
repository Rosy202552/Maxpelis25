#JOSE MAXIMILIANO RODRIGUEZ LOPEZ 306
from flask import Flask, render_template

# Corrección de la inicialización de Flask
app = Flask(__name__)

# Diccionario completo de películas
peliculas = {
    'suspenso': [
        {
            'Titulo': 'El resplandor',
            'Sinopsis': 'Narra la historia de la familia Torrance, que se traslada al aislado Hotel Overlook durante el invierno para que Jack, el padre, pueda trabajar como cuidador. Allí, la soledad y una siniestra presencia comienzan a afectar a Jack, volviéndolo cada vez más violento y perturbado'
        },
        {
            'Titulo': 'La Sustancia',
            'Sinopsis': 'Elisabeth Sparkle se enfrenta a un golpe devastador el día de su cumpleaños cuando su jefe la despide. En medio de su angustia, un laboratorio le ofrece una sustancia que promete transformarla en una versión mejorada de sí misma.'
        }
    ],
    'infantil': [
        {
            'Titulo': 'Toy Story',
            'Sinopsis': 'Un vaquero de juguete llamado Woody se siente amenazado y celoso cuando un nuevo y moderno juguete, el guardián espacial Buzz Lightyear, se convierte en el favorito de su dueño, Andy.'
        },
        {
            'Titulo': 'Buscando a Nemo',
            'Sinopsis': 'Un pez payaso sobreprotector llamado Marlin, junto a un pez cirujano con pérdida de memoria a corto plazo llamado Dory, se embarcan en una búsqueda épica para encontrar a su hijo secuestrado, Nemo.'
        }
    ],
    'romance': [
        {
            'Titulo': 'Diario de una Pasión',
            'Sinopsis': 'La historia de Noah Calhoun y Allie Hamilton, una pareja separada por la guerra y las diferencias sociales que luchan por mantener viva una pasión que desafía el tiempo y la distancia.'
        },
        {
            'Titulo': 'La La Land',
            'Sinopsis': 'Un pianista de jazz y una aspirante a actriz se enamoran en Los Ángeles mientras intentan hacer realidad sus sueños, enfrentándose a las decisiones que deben tomar para lograr el éxito.'
        }
    ],
    'terror': [
        {
            'Titulo': 'El Exorcista',
            'Sinopsis': 'Una madre desesperada busca ayuda médica y luego recurre a dos sacerdotes para liberar a su hija de una posesión demoníaca que la atormenta en su casa.'
        },
        {
            'Titulo': 'Hereditary',
            'Sinopsis': 'Tras la muerte de su abuela, la familia Graham comienza a desentrañar secretos aterradores y funestos, lo que los lleva a un destino escalofriante que heredaron.'
        }
    ]
}

# La ruta principal que sirve como índice/navegación
@app.route('/')
def index():
    return render_template('index.html', generos=peliculas.keys())

# Ruta para el género Infantil
@app.route('/infantil')
def mostrar_infantil():
    return render_template('infantil.html', peliculas=peliculas['infantil'], genero='Infantil')

# Ruta para el género Romance
@app.route('/romance')
def mostrar_romance():
    return render_template('romance.html', peliculas=peliculas['romance'], genero='Romance')

# Ruta para el género Suspenso
@app.route('/suspenso')
def mostrar_suspenso():
    return render_template('suspenso.html', peliculas=peliculas['suspenso'], genero='Suspenso')

# Ruta para el género Terror
@app.route('/terror')
def mostrar_terror():
    return render_template('terror.html', peliculas=peliculas['terror'], genero='Terror')

if __name__ == '__main__':
    # Es mejor usar host='0.0.0.0' para entornos contenedores/cloud,
    # pero mantendremos la ejecución simple.
    app.run(debug=True)
