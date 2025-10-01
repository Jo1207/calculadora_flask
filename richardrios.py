from flask import Flask

app= Flask(__name__)


#CALCULADORA
@app.route('/calculadora/soma/<int:n10>/<int:n5>') # definindo uma rota
def soma(n10,n5) :
    # resultado = n10 + n5
    return f'somando os valores {n10} e {n5}= {n10 + n5}'

@app.route('/calculadora/divisao/<int:n10>/<int:n5>') # definindo uma rota
def divisao(n10,n5) :
    if n5 == 0 :
       return f'Esta invalido'
    else:
       return f'dividindo os valores {n10} e {n5} = {n10 / n5}'

@app.route('/calculadora/multiplicacao/<int:n10>/<int:n5>') # definindo uma rota
def multiplicacao(n10,n5) :
    return f'multiplicando os valores {n10} e {n5} = {n10 * n5}'

@app.route('/calculadora/subtracao/<int:n10>/<int:n5>') # definindo uma rota
def subtracao(n10,n5) :
    return f'subtraindo os valores {n10} e {n5}= {n10 - n5}'

if __name__ == "__main__":
    app.run()