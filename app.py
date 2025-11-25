from flask import Flask, render_template, request, redirect, url_for, jsonify
from bst import ArbolBST

app = Flask(__name__)
arbol = ArbolBST()


@app.route("/")
def login():
    return render_template("login.html", isError=False)


@app.route("/login", methods=["POST"])
def validar_login():
    password = request.form["password"]
    if password.lower() == "unad":
        return redirect(url_for("arbol_ui"))
    return render_template("login.html", isError=True)


@app.route("/home")
def home():
    return render_template("home.html")



@app.route("/arbol")
def arbol_ui():
    return render_template(
        "arbol.html",
        error=None,
        preorden=arbol.preorden(),
        inorden=arbol.inorden(),
        posorden=arbol.posorden()
    )


@app.route("/arbol/agregar", methods=["POST"])
def agregar_nodo():
    valor = request.form["valor"]
    try:
        arbol.insertar(valor)
        return redirect(url_for("arbol_ui"))
    except Exception as e:
        return render_template(
            "arbol.html",
            error=str(e),
            preorden=arbol.preorden(),
            inorden=arbol.inorden(),
            posorden=arbol.posorden()
        )


@app.route("/arbol/buscar", methods=["POST"])
def buscar_nodo():
    valor = request.form["valor"]
    try:
        encontrado = arbol.buscar(valor)
        if encontrado:
            error = f"El nodo {valor} SÍ existe en el árbol."
        else:
            error = f"El nodo {valor} NO existe en el árbol."

        return render_template(
            "arbol.html",
            error=error,
            preorden=arbol.preorden(),
            inorden=arbol.inorden(),
            posorden=arbol.posorden()
        )
    except Exception as e:
        return render_template(
            "arbol.html",
            error=str(e),
            preorden=arbol.preorden(),
            inorden=arbol.inorden(),
            posorden=arbol.posorden()
        )


@app.route("/arbol/limpiar")
def limpiar_arbol():
    global arbol
    arbol = ArbolBST()
    return redirect(url_for("arbol_ui"))


@app.route("/arbol/data")
def arbol_data():
    return jsonify(arbol.to_dict())


if __name__ == "__main__":
    app.run(debug=True)
