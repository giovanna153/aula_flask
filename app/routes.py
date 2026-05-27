

from app import app

@app.route("/")
def home():
    return "Página Inicial"

@app.route("/sobre")
def sobre():
    return "Página Sobre"

@app.route("/endereço")
def endereco():
    return "Rua Orlando Maximiliano Oliveira, 99"

@app.route("/preferidos")
def preferidos():
    return """<h1>Hobbies</h1>
    <ul>
        <li>Ler</li>
        <li>Escutar música</li>
        <li>Estudar</li>
    </ul>"""

@app.route("/contatos")
def contatos():
    return """<h1>Contatos</h1>
    <ul>
        <li>Whatsapp: +55 84 99461 1428</li>
        <li>Instagram: @jovana.ozz</li>
        <li>Discord: Gioosouza28</li>
    </ul>"""