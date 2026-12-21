from flask import Flask, request, redirect, session, render_template_string

app = Flask(__name__)
app.secret_key = "ai_resume"

users = {}

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>AI Resume Analyzer</title>
<style>
body{
font-family:Arial;
background:#f2f2f2;
padding:30px;
}
.container{
background:white;
padding:20px;
border-radius:10px;
max-width:500px;
margin:auto;
}
input,textarea{
width:100%;
padding:10px;
margin:5px 0;
}
button{
padding:10px;
width:100%;
}
</style>
</head>
<body>
<div class="container">
{{content|safe}}
</div>
</body>
</html>
"""

@app.route("/")
def home():
    if "user" in session:
        return redirect("/dashboard")
    return redirect("/login")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        users[request.form["username"]] = request.form["password"]
        return redirect("/login")

    content = """
    <h2>Register</h2>
    <form method="post">
    <input name="username" placeholder="Username">
    <input name="password" type="password" placeholder="Password">
    <button>Register</button>
    </form>
    <a href='/login'>Login</a>
    """
    return render_template_string(HTML, content=content)

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        if u in users and users[u] == p:
            session["user"] = u
            return redirect("/dashboard")

    content = """
    <h2>Login</h2>
    <form method="post">
    <input name="username" placeholder="Username">
    <input name="password" type="password" placeholder="Password">
    <button>Login</button>
    </form>
    <a href='/register'>Register</a>
    """
    return render_template_string(HTML, content=content)

@app.route("/dashboard", methods=["GET","POST"])
def dashboard():
    if "user" not in session:
        return redirect("/login")

    result = ""

    if request.method == "POST":
        resume = request.form["resume"].lower()

        keywords = [
            "python",
            "java",
            "html",
            "css",
            "javascript",
            "sql",
            "machine learning"
        ]

        found = 0

        for k in keywords:
            if k in resume:
                found += 1

        score = round((found / len(keywords))*100)

        result = f"""
        <h3>ATS Score: {score}%</h3>
        """

    content = f"""
    <h2>Welcome {session['user']}</h2>

    <form method="post">
    <textarea name="resume"
    rows="10"
    placeholder="Paste Resume Here"></textarea>

    <button>Analyze Resume</button>
    </form>

    {result}

    <br>
    <a href='/logout'>Logout</a>
    """

    return render_template_string(HTML, content=content)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

app.run(host="0.0.0.0", port=5000)