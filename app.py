from flask import Flask, render_template, request, redirect
import uuid

app = Flask(__name__)

envios = []

@app.route('/')
def home():
    return render_template('index.html', envios=envios)

@app.route('/crear', methods=['POST'])
def crear():
    envio = {
        "tracking": str(uuid.uuid4())[:8],
        "cliente": request.form['cliente'],
        "destino": request.form['destino'],
        "estado": "RECIBIDO 📦"
    }
    envios.append(envio)
    return redirect('/')

@app.route('/tracking', methods=['POST'])
def tracking():
    code = request.form['tracking']
    resultado = None

    for e in envios:
        if e['tracking'] == code:
            resultado = e

    return render_template('index.html', envios=envios, resultado=resultado)

iimport os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)