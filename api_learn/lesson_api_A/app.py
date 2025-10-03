# save this as app.py
from flask import Flask , render_template
app = Flask(__name__)

@app.route("/")

@app.route("/hello")
def hello():
    return "Hello"

@app.route("/appinfo/appinfo")
def appinfo():
    app_info = {
        "app_name": "Lesson API A",
        "app_id": "1.0.0",
    }
    return render_template('home.html', AppInfo=app_info)

@app.route("/htmlinfo")
def show_htmlinfo():
    return render_template('home.html',text="hello wellcome to check html test.")

@app.route("/user/114514", methods=['GET'])
def user_profile_by_fixed_id():
    return f"User ID: 臭臭的ID"

@app.route("/user/<string:username>", methods=['GET'])
def user_profile(username):
    print("type:", type(username))
    return f"User: {username}"

@app.route("/user/<int:user_id>", methods=['GET'])
def user_profile_by_id(user_id):
    print("type:", type(user_id))
    return f"User ID: {user_id}"

@app.route("/user/<float:user_version>", methods=['GET'])
def user_profile_by_version(user_version):
    print("type:", type(user_version))
    return f"User Version: {user_version}"

if __name__ == "__main__":
    app.run('0.0.0.0',debug=True) # 這行才是真正啟動伺服器的指令