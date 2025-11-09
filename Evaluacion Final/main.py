from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = ""
    total_sin_desc = 0
    descuento = 0
    total_final = 0

    if request.method == 'POST':
        nombre = str(request.form['nombre'])
        edad = int(request.form['edad'])
        numTarros = int(request.form['numTarros'])

        precio_tarro = 9000
        total_sin_desc = numTarros * precio_tarro

        if edad < 18:
            descuento_porcentaje = 0
        elif 18 <= edad <= 30:
            descuento_porcentaje = 0.15
        else:
            descuento_porcentaje = 0.25

        descuento = total_sin_desc * descuento_porcentaje
        total_final = total_sin_desc - descuento

        descuento = int(descuento)
        total_final = int(total_final)

    return render_template('ejercicio1.html',
                           nombre=nombre,
                           total_sin_desc=total_sin_desc,
                           descuento=descuento,
                           total_final=total_final)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    if request.method == 'POST':
        user = str(request.form['user'])
        password = str(request.form['password'])

        if user == "juan" and password == "admin":
            mensaje = "Bienvenido Administrador juan"
        elif user == "pepe" and password == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)

