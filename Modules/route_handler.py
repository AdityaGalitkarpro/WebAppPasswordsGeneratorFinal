from flask import Flask, template_rendered
from flask import render_template
from flask import request
from flask import redirect
from flask import jsonify
from flask import session

app = Flask(__name__, template_folder="./../template",
            static_folder="./../static")

app.secret_key = "password"


@app.route("/")
def index():
    if "user_id" in session:
        return render_template("index.html")
    else:
        return redirect("/login")


@app.route("/login")
def login():
    return render_template("./login.html")


@app.route("/register")
def register():
    return render_template("./register.html")


@app.route("/user/register", methods=["POST"])
def user_register():

    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    address = request.form.get("address")
    password = request.form.get("password")
    confirm_password = request.form.get("confirm_password")

    if name == "":
        return "Name is required"
    elif email == "":
        return "Email is required"
    elif phone == "":
        return "Phone is required"
    elif address == "":
        return "Address is required"
    elif password == "":
        return "Password is required"
    elif confirm_password == "":
        return "Confirm Password is required"
    elif password != confirm_password:
        return "Passwords do not match"

    from Modules.DataBaseOperation import CRUDOperation

    try:
        sql = "INSERT INTO `user` (`id`, `username`, `password`, `email`, `phone`, `address`, `register_date`) VALUES (NULL, '{}', '{}', '{}', '{}', '{}', CURRENT_TIMESTAMP);".format(
            name, password, email, phone, address)
        result = CRUDOperation.query_fire_insert(sql, val=None)
        print(result)
        if not result:
            return template_rendered("./register.html", message="User registered successfully")
        else:
            return "User not registered"
    except Exception as e:
        print(e)
        return "User not registered"


@app.route("/user/login", methods=["POST"])
def user_login():

    email = request.form.get("email")
    password = request.form.get("password")

    if email == "":
        return "Email is required"
    elif password == "":
        return "Password is required"

    from Modules.DataBaseOperation import CRUDOperation
    sql = "SELECT * FROM `user` WHERE `email` = '{}' AND `password` = '{}'".format(
        email, password)
    result = CRUDOperation.query_fire_read(sql)
    print(result)
    if not result:
        return "User not found"
    else:
        session["user_id"] = result[0]["id"]
        session["user_name"] = result[0]["username"]
        return redirect("/")
    return "User Login"


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/user/save/password", methods=["POST"])
def user_save_password():
    password = request.form.get("password")
    passwordName = request.form.get("passwordName")
    user_id = session["user_id"]

    if password == "":
        return jsonify({"message": "Password is required", "status": "fail"})
    elif passwordName == "":
        return jsonify({"message": "Password Name is required", "status": "fail"})

    from Modules.DataBaseOperation import CRUDOperation
    sql = "INSERT INTO `logData` (`id`, `user_id`, `passwordName`, `password`, `create_date`) VALUES (NULL, '{}', '{}', '{}', CURRENT_TIMESTAMP);".format(
        user_id, passwordName, password)
    try:
        result = CRUDOperation.query_fire_insert(sql, val=None)
        print(result)
        if not result:
            return jsonify({"message": "Password saved successfully", "status": "success"})
        else:
            return jsonify({"message": "Password not saved", "status": "fail"})
    except Exception as e:
        print(e)
        return jsonify({"message": "Password not saved", "status": "fail"})


@app.route("/user/log")
def user_view_data_log():
    print("User View Data Log")
    user_id = session["user_id"]
    from Modules.DataBaseOperation import CRUDOperation
    sql = "SELECT * FROM `logData` WHERE `user_id` = '{}'".format(user_id)
    result = CRUDOperation.query_fire_read(sql)
    print(result)
    if not result:
        return "No data found"
    else:
        return render_template("./data_log.html", data_log=result)
