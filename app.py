from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/calculadora', methods=['GET', 'POST'])
def calculadora():
    resultado = None

    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operacion = request.form['operacion']

            if operacion == 'suma':
                resultado = num1 + num2
            elif operacion == 'resta':
                resultado = num1 - num2
            elif operacion == 'multiplicacion':
                resultado = num1 * num2
            elif operacion == 'division':
                if num2 != 0:
                    resultado = num1 / num2
                else:
                    resultado = "Error: División entre 0"
        except ValueError:
            resultado = "Por favor ingrese valores numéricos válidos"
    return render_template('calculadora.html', resultado=resultado)
@app.route('/imc', methods=['GET', 'POST'])
def imc():
    resultado = None
    estado = None

    if request.method == 'POST':
        peso = float(request.form['peso'])
        altura = float(request.form['altura'])
        imc_valor = peso / (altura ** 2)

        if imc_valor < 18.5:
            estado = "Bajo peso"
        elif imc_valor < 25:
            estado = "Normal"
        elif imc_valor < 30:
            estado = "Sobrepeso"
        else:
            estado = "Obesidad"

        resultado = f"Tu IMC es {imc_valor:.2f} ({estado})"

    return render_template('imc.html', resultado=resultado)

@app.route('/conversor', methods=['GET', 'POST'])
def conversor():
    resultado = None

    if request.method == 'POST':
        monto = float(request.form['monto'])
        tipo = request.form['tipo']

        if tipo == 'dolares':
            resultado = f"{monto} soles = {monto / 3.80:.2f} dólares"
        else:
            resultado = f"{monto} dólares = {monto * 3.80:.2f} soles"

    return render_template('conversor.html', resultado=resultado)

@app.route('/promedio', methods=['GET', 'POST'])
def promedio():
    resultado = None

    if request.method == 'POST':
        notas = [float(request.form['nota1']),
                 float(request.form['nota2']),
                 float(request.form['nota3'])]
        promedio = sum(notas) / len(notas)

        estado = "APROBADO" if promedio >= 14 else "DESAPROBADO"
        resultado = f"Promedio: {promedio:.2f} - Estado: {estado}"

    return render_template('promedio.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
