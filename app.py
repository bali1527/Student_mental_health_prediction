from flask import Flask, render_template, request
import pickle
import numpy as np

# Load the model
model1 = pickle.load(open(r'C:\Users\Mush1\OneDrive\Desktop\balaji\Miniproject\Miniproject\model\mentalhealth.pkl', 'rb'))

# Initialize Flask app
app = Flask(__name__)

@app.route("/", methods=['GET'])
def hello():
    return render_template('minpro.html')

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST': 
        # Retrieve form data
        gender = request.form['Gender']
        age = int(request.form['Age'])
        year = int(request.form['year'])
        cgpa = float(request.form['CGPA'])
        marital_status = request.form['Marital_status']
        depression = request.form['Depression']
        anxiety = request.form['Anxiety']
        panic_attack = request.form['Panic_attack']
        treatment = request.form['treatment']

        # Prepare the data for prediction
        data = np.array([[gender, age, year, cgpa, marital_status, depression, anxiety, panic_attack, treatment]])
        
        # Make prediction
        prediction = model1.predict(data)
        
        # Render result page
        return render_template('result.html', prediction_text1=prediction)

if __name__ == '__main__':
    app.run(debug=True)
