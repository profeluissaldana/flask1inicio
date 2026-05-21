from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template ('inicio.html')

@app.route('/Framework')
def framework():
    return render_template('framework.html')

if __name__=='__main__':
    """ app.run(debug=True) """
    app.run(host='0.0.0.0', port=10000)