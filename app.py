from flask import Flask, render_template, request
from logic.mcd import calcular_mcd
from logic.mcm import calcular_mcm
from logic.euclides import euclides

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultados = None
    analisis_pares = []

    if request.method == "POST":
        dientes = request.form.getlist("diente[]")
        mant = request.form.getlist("mant[]")

        dientes = list(map(int, dientes))
        mant = list(map(int, mant))

        # MCM global para mantenimiento simultáneo
        mantenimiento_global = mant[0]
        for m in mant[1:]:
            mantenimiento_global = calcular_mcm(mantenimiento_global, m)

        # Análisis entre pares
        for i in range(len(dientes)):
            for j in range(i+1, len(dientes)):
                A_d = dientes[i]
                B_d = dientes[j]

                # Coincidencia de dientes (ciclo)
                mcd_d = calcular_mcd(A_d, B_d)
                rep_dientes = f"Cada {mcd_d} dientes"

                ciclo = "Parcial" if mcd_d < min(A_d, B_d) else "Completo"

                # Coincidencia mantenimiento entre este par
                A_m = mant[i]
                B_m = mant[j]
                rep_mant = calcular_mcm(A_m, B_m)

                analisis_pares.append({
                    "par": f"{i+1} ↔ {j+1}",
                    "A_d": A_d,
                    "B_d": B_d,
                    "ciclo": ciclo,
                    "rep_dientes": rep_dientes,
                    "A_m": A_m,
                    "B_m": B_m,
                    "rep_mant": f"Cada {rep_mant} horas"
                })

        resultados = {
            "dientes": dientes,
            "mant": mant,
            "mantenimiento_global": mantenimiento_global
        }

    return render_template("index.html",
                           resultados=resultados,
                           analisis_pares=analisis_pares)


if __name__ == "__main__":
    app.run(debug=True)
