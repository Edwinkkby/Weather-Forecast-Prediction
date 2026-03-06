from flask import Flask, render_template, request
import flask    
# from  .Prediction import predict

app = flask.Flask("Weather Forecast Prediction")
@app.route("/")
def home():
    # return "Welcome to the Weather Forecast Prediction API Screen!"
    return render_template("home.html")  # Render the home.html template when the root URL is accessed

@app.route("/about")
def About():
    return " This is a simple Flask API to demonstrate how to deploy a machine learning model"

@app.route("/predict", methods=["POST"])
def Prediction_Page():
   if request.method == "POST":
       
       Precip_Type_encoded = request.form['Precip_Type_encoded']
       Apparent_Temperature = request.form['Apparent_Temperature']
       Daily_Summary_encoded = request.form['Daily_Summary_encoded']
       Humidity = request.form['Humidity']
       Wind_Speed  = request.form['Wind_Speed']
       Visibility = request.form['Visibility']

   return "Welcome to the Prediction Page! This is where you can make predictions using the trained model."

if __name__ == "__main__":    
    app.run(debug=True)