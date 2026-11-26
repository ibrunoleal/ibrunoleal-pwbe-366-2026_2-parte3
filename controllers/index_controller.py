from flask import render_template, session

def exibir_home():
    if 'username' in session:
        contexto = {
            'username': session['username']
        }
    else:
        contexto = {
            'username': None
        }
    return render_template('index.html', context=contexto)