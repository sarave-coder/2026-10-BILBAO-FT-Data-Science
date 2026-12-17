# 1. crear la api
from flask import Flask
import os
import pickle
from flask import request, jsonify
from sklearn.linear_model import LinearRegression # cargar el modelo que se necesita

# ejecuta en la ruta en la que está el archivo
os.chdir(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
app.config["DEBUG"] = True

#  paso 1: landing (lanzar y comprobar en postman)

@app.route('/', methods=['GET'])
def home():
    return "<h1>My API</h1><p>Nuestra API práctica.</p>"

# paso 2: meterle el modelo o lo que queramos que tenga esa API 
@app.route('/v1/predict', methods=['GET'])
def predict():
    model = pickle.load(open('housing_model.pkl','rb')) # cómo se llama el modelo de pickle
    # variables (X)
    v1 = request.args.get('v1', None)
    v2 = request.args.get('v2', None)
    v3 = request.args.get('v3', None)
    v4 = request.args.get('v4', None)
    v5 = request.args.get('v5', None)

    print(v1,v2,v3,v4,v5)

    prediction = model.predict([[float(v1),float(v2),float(v3),float(v4),float(v5)]])
    # [[float(tv),float(radio),float(newspaper)]]
    # [pred1]
    return jsonify({'predictions': prediction[0]})

# falta retrain

app.run() # imprescindible

# X = USA_Housing[['Avg. Area Income', 'Avg. Area House Age', 'Avg. Area Number of Rooms',
# 'Avg. Area Number of Bedrooms', 'Area Population']]