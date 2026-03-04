from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculadora():
    resultado = ""

    if request.method == "POST":
        vacas = int(request.form["vacas"])
        litros = float(request.form["litros"])
        precio = float(request.form["precio"])
        gastos = float(request.form["gastos"])

        produccion_total = vacas * litros
        ingresos = produccion_total * precio
        ganancia = ingresos - gastos

        resultado = f"""
        Producción Total: {produccion_total} litros<br>
        Ingresos: ${ingresos}<br>
        Ganancia Neta: ${ganancia}
        """

    return f"""
    <h1>Calculadora Ganadera 🐄</h1>
    <form method="POST">
        Número de vacas: <input type="number" name="vacas" required><br><br>
        Litros por vaca: <input type="number" step="0.1" name="litros" required><br><br>
        Precio por litro: <input type="number" step="0.1" name="precio" required><br><br>
        Gastos diarios: <input type="number" step="0.1" name="gastos" required><br><br>
        <button type="submit">Calcular</button>
    </form>
    <h2>{resultado}</h2>
    """

if __name__ == "__main__":
    app.run(debug=True)