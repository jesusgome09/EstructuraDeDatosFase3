from flask import Flask, render_template, request, redirect, url_for
from EstructuraDatosUsuario import EstructuraDatosUsuario
from collections import deque

app = Flask(__name__)

pila = []
cola = deque()
lista = []

@app.route('/')
def login():
    return render_template('login.html', isError=False)

@app.route('/login', methods=['POST'])
def validar_login():
    password = request.form['password']
    if password == 'unad':
        return redirect(url_for('home'))
    return render_template('login.html', isError=True)

@app.route('/home')
def home():
    return render_template('home.html', pila=pila, cola=cola, lista=lista)

def calcular_copago(estrato, atencion):
    estrato = int(estrato)
    if atencion == "medicina":
        valores = {1:0, 2:0, 3:10000, 4:15000, 5:20000, 6:30000}
    else:
        valores = {1:0, 2:0, 3:0, 4:5000, 5:10000, 6:20000}
    return valores.get(estrato, 0)

@app.route('/registrar', methods=['POST'])
def registrar():
    tipo_doc = request.form['tipo_doc']
    doc = request.form['doc']
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    estrato = int(request.form['estrato'])
    atencion = request.form['atencion']
    fecha = request.form['fecha']
    estructura = request.form['estructura']

    copago = calcular_copago(estrato, atencion)

    usuario = EstructuraDatosUsuario(tipo_doc, doc, nombre, edad, estrato, atencion, copago, fecha)

    if estructura == "pila":
        pila.append(usuario)
    elif estructura == "cola":
        cola.append(usuario)
    else:
        lista.append(usuario)

    return redirect(url_for('home'))

@app.route('/eliminar/<estructura>')
def eliminar(estructura):
    if estructura == "pila" and pila:
        pila.pop()
    elif estructura == "cola" and cola:
        cola.popleft()
    elif estructura == "lista" and lista:
        if lista:
            lista.pop()
    return redirect(url_for('home'))

@app.context_processor
def inject_reportes():
    total_pila = sum(u.copago for u in pila)
    total_cola = len(cola)
    promedio_lista = round(sum(u.edad for u in lista) / len(lista), 2) if lista else 0
    return dict(total_pila=total_pila, total_cola=total_cola, promedio_lista=promedio_lista)

if __name__ == '__main__':
    app.run(debug=True)
