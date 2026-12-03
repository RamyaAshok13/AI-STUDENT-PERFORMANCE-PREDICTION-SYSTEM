from flask import Flask, render_template, request, redirect, url_for
import pickle
import numpy as np
import sqlite3

app = Flask(__name__)


# ==========================
# Load Trained Model
# ==========================

with open("models/student_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/encoder.pkl", "rb") as f:
    encoders = pickle.load(f)



# ==========================
# HOME
# ==========================

@app.route("/")
def home():
    return render_template("index.html")



# ==========================
# LOGIN
# ==========================

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login_post():

    username = request.form["username"]
    role = request.form["role"]

    return render_template(
        "welcome.html",
        username=username,
        role=role
    )



# ==========================
# REGISTER
# ==========================

@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/register", methods=["POST"])
def register_post():

    return redirect(url_for("login"))



# ==========================
# PREDICTION PAGE
# ==========================

@app.route("/prediction")
def prediction():
    return render_template("prediction.html")



# ==========================
# HISTORY PAGE
# ==========================

@app.route("/history")
def history():

    connection = sqlite3.connect("student_predictions.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM predictions")

    predictions = cursor.fetchall()

    connection.close()

    return render_template(
        "history.html",
        predictions=predictions
    )
# ==========================
# DELETE PREDICTION
# ==========================

@app.route("/delete_prediction/<int:id>")
def delete_prediction(id):

    connection = sqlite3.connect("student_predictions.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM predictions WHERE id=?", (id,))

    connection.commit()
    connection.close()

    return redirect(url_for("history"))



# ==========================
# DASHBOARD
# ==========================

@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("student_predictions.db")
    cursor = connection.cursor()


    cursor.execute("SELECT COUNT(*) FROM predictions")
    total = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE result='Pass'")
    passed = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE risk='Low Risk'")
    low_risk = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE risk='Medium Risk'")
    medium_risk = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE risk='High Risk'")
    high_risk = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE grade='A'")
    grade_a = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE grade='B'")
    grade_b = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE grade='C'")
    grade_c = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM predictions WHERE grade='D'")
    grade_d = cursor.fetchone()[0]


    connection.close()


    return render_template(
        "dashboard.html",
        total=total,
        passed=passed,
        low_risk=low_risk,
        medium_risk=medium_risk,
        high_risk=high_risk,
        grade_a=grade_a,
        grade_b=grade_b,
        grade_c=grade_c,
        grade_d=grade_d
    )



# ==========================
# PREDICTION RESULT
# ==========================

@app.route("/predict", methods=["POST"])
def predict():

    department = encoders["Department"].transform(
        [request.form["department"]]
    )[0]

    year = int(request.form["year"])
    semester = int(request.form["semester"])
    age = int(request.form["age"])

    gender = encoders["Gender"].transform(
        [request.form["gender"]]
    )[0]


    attendance = float(request.form["attendance"])
    assignment = float(request.form["assignment"])
    internal = float(request.form["internal"])
    practical = float(request.form["practical"])
    gpa = float(request.form["gpa"])
    hours = float(request.form["hours"])


    internet = encoders["Internet_Access"].transform(
        [request.form["internet"]]
    )[0]


    family = encoders["Family_Support"].transform(
        [request.form["family"]]
    )[0]



    features = np.array([[
        department,
        year,
        semester,
        age,
        gender,
        attendance,
        assignment,
        internal,
        practical,
        gpa,
        hours,
        internet,
        family
    ]])


    prediction = model.predict(features)

    grade = encoders["Final_Grade"].inverse_transform(prediction)[0]



    if grade in ["A", "B"]:

        percentage = 85
        result = "Pass"
        risk = "Low Risk"
        recommendation = "Good performance. Continue your current study routine."


    elif grade == "C":

        percentage = 70
        result = "Pass"
        risk = "Medium Risk"
        recommendation = "Increase study hours and focus on weak subjects."


    else:

        percentage = 50
        result = "Needs Improvement"
        risk = "High Risk"
        recommendation = "Need more practice and regular study."



    # Save Prediction

    student_name = request.form.get("name", "Unknown")


    connection = sqlite3.connect("student_predictions.db")
    cursor = connection.cursor()


    cursor.execute("""
    INSERT INTO predictions
    (student_name, department, grade, percentage, result, risk, recommendation)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        student_name,
        request.form["department"],
        grade,
        f"{percentage}%",
        result,
        risk,
        recommendation
    ))


    connection.commit()
    connection.close()



    return render_template(
    "result.html",
    prediction_text=f"Predicted Final Grade : {grade}",
    percentage=f"Expected Percentage : {percentage}%",
    result=f"Pass/Fail : {result}",
    risk=f"Academic Risk Level : {risk}",
    recommendation=f"Study Recommendation : {recommendation}"
)



# ==========================
# RUN APPLICATION
# ==========================

if __name__ == "__main__":
    app.run(debug=True)