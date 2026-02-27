from flask import Flask, render_template, request, flash
import requests
from datetime import datetime

app = Flask(__name__)
app.secret_key = "liturgia_secret_key"

API_BASE_URL = "https://liturgia.up.railway.app/v2/"



def buscar_liturgia(params=None):
    try:
        response = requests.get(API_BASE_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.ConnectionError:
        flash("Erro de conexão com a API, tente novamente.")
    except requests.Timeout:
        flash("Erro de latência com a API, tente novamente.")
    except requests.RequestException:
        flash("Identificamos um erro inesperado, tente novamente.")
    return None


@app.route('/', methods=['GET', 'POST'])
def index():
    dados_liturgia = None
    data_selecionada = datetime.now().strftime('%Y-%m-%d')

    if request.method == 'POST':
        data_input = request.form.get('data')
        if data_input:
            data_selecionada = data_input
            dt = datetime.strptime(data_input, '%Y-%m-%d')
            params = {
                'dia': dt.strftime('%d'),
                'mes': dt.strftime('%m'),
                'ano': dt.strftime('%Y')
            }
            dados_liturgia = buscar_liturgia(params)
    else:
        dados_liturgia = buscar_liturgia()

    return render_template(
        'index.html',
        liturgia=dados_liturgia,
        data_atual=data_selecionada
    )


if __name__ == '__main__':
    app.run(debug=True)