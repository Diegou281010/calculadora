# Importar
from flask import Flask, render_template, request

app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variables que permiten calcular el consumo energético de los aparatos
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    return size * home_coef + lights * light_coef + device * devices_coef 

# La primera página
@app.route('/')
def index():
    return render_template('index.html')

# La segunda página
@app.route('/<size>')
def lights(size):
    return render_template(
                            'lights.html', 
                            size=size
                           )

# La tercera página
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',
                            size = size, 
                            lights = lights                           
                           )

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/submit_form', methods=['POST'])
def submit_form():
    name = request.form.get('name', 'No proporcionado')
    email = request.form.get('email', 'No proporcionado')
    address = request.form.get('address', 'No proporcionado')
    date = request.form.get('date', 'No proporcionado')

    with open('form.txt', 'a', encoding='utf-8') as file:
        file.write('Nombre: ' + name + '\n')
        file.write('Correo electrónico: ' + email + '\n')
        file.write('Dirección: ' + address + '\n')
        file.write('Fecha deseada: ' + date + '\n')
        file.write('---\n')

    return render_template('form_result.html',
                           name=name,
                           email=email,
                           address=address,
                           date=date)

# Cálculo
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template('end.html', 
                            result=result_calculate(int(size),
                                                    int(lights), 
                                                    int(device)
                                                    )
                        )
app.run(debug=True)
