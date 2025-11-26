from flask import Flask, redirect, render_template, flash, session, request
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from cs50 import SQL
from datetime import timedelta

app = Flask(__name__)

app.config['SECRET_KEY'] = "note" # secret key
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=1) # session only store for 1 day 
app.config['DEBUG'] = True
db = SQL("sqlite:///note.db") # sql
Session(app)

# a decoreter for cheking user log info
def log():
    def decoreter(f):
        def wrapper(*args, **kwrgs):
            if not "user_id" in session:
                return redirect("/signin")
            return f(*args, **kwrgs)
        wrapper.__name__ = f.__name__
        return wrapper
    return decoreter



@app.route("/editor", methods=["GET", "POST"])
@log()
def editor():   
    """ EDITOR """
    
    if request.method == "GET":
        return render_template("editor.html")
    else:
        id = request.form.get("id")
        head = request.form.get("head")
        content = request.form.get("content")
    
        if not id:
            db.execute("""INSERT INTO notes(user_id, head, note) 
                           VALUES(?, ?, ?)""", 
                           session["user_id"], head, content
                           )
            return redirect("/")
        else:
            db.execute("""UPDATE notes 
                       SET head = ?, note = ? 
                       WHERE id = ? AND user_id = ?""", 
                           head, content, id, session["user_id"]
                       )
        return redirect("/")

 
 
@app.route("/account")
@log()
def account():
    """ ACCOUNT """
    
    user = db.execute("""SELECT * FROM users 
                      WHERE id = ?""", 
                      session["user_id"]
                      )
    return render_template("account.html", account=user)        
         
         
         
@app.route("/", methods=["GET", "POST"])
@log()
def index():
    """ MAIN """
    
    if request.method == "GET":
        note = db.execute("""SELECT id, head FROM notes 
                          WHERE user_id = ?""", 
                          session["user_id"]
                          )
        return render_template("index.html", notes=note)  
    else:
        note_id = request.form.get("note_id")
        action = request.form.get("action")
        
        if action == "view":  
            note = db.execute("""SELECT * FROM notes 
                              WHERE id = ? AND user_id = ?""", 
                              note_id, session["user_id"]
                              )[0]  
            return render_template("view.html", note=note)
        elif action == "delete":
            db.execute("""DELETE FROM notes 
                       WHERE id = ? AND user_id = ?""", 
                       note_id, session["user_id"]
                       )
            return redirect("/")
        elif action == "edit":
            note = db.execute("""SELECT * FROM notes 
                              WHERE id = ? AND user_id = ?""", 
                              note_id, session["user_id"]
                              )[0]  
            return render_template("editor.html", note=note)
        else:
            return redirect("/")



@app.route("/signout")
def signout():
    """ SIGN OUT """
    
    session.clear()
    return redirect("/signin")



@app.route("/signin", methods=["GET", "POST"])
def signin():
    """ SIGN IN """
    
    if request.method == "POST":
        if not request.form.get("username") and not request.form.get("password"):
            flash("All fields are blank.", "error")
            return render_template("signin.html")
            
        if not request.form.get("username"):
            flash("Please provide username.", "error")
            return render_template("signin.html")
            
        if not request.form.get("password"):
            flash("Please provide password.", "error")
            return render_template("signin.html")
            
        try:
            user = db.execute("""SELECT * FROM users 
                              WHERE username = ?""", 
                              request.form.get("username")
                              )
        except:
            flash("user not found.", "error")
            return render_template("signin.html")
        
        if not user:
            flash("user not found.", "error")
            return render_template("signin.html")
        
        if not check_password_hash(user[0]["password"], f"{request.form.get("password")}"):
            flash("Incorrect Password.", "error")
            return render_template("signin.html")
        
        session.clear()    
        session["user_id"] = user[0]["id"]
        
        return redirect("/")
    else:
        return render_template("signin.html")
   
   
          
@app.route("/signup", methods=["GET", "POST"])
def signup():
    """ SIGN UP """
    
    if request.method == "POST":
        if not request.form.get("username") and not request.form.get("password") and request.form.get("confirmation"):
            flash("All fields are blank.")
            return redirect("/signup")
            
        if not request.form.get("username"):
            flash("Please provide username.")
            return redirect("/signup")
            
        if not request.form.get("password"):
            flash("Please provide password.")
            return redirect("/signup")
            
        if not request.form.get("confirmation"):
            flash("Please confirm password.")
            return redirect("/signup")
            
        if request.form.get("password") != request.form.get("confirmation"):
            flash("Password confirmation failed.")
            return redirect("/signup")
            
        users = db.execute("SELECT username FROM users")
    
        if request.form.get("username") in [d["username"] for d in users]:
            flash("User already exist.")
            return redirect("/signup")
        
        pass_hash = generate_password_hash(f"{request.form.get("password")}")
        db.execute("""INSERT INTO users(username, password) 
                   VALUES(?, ?)""", 
                   request.form.get("username"), pass_hash
                   )
            
        id = db.execute("""SELECT id FROM users 
                        WHERE username = ?""", 
                        request.form.get("username")
                        )
        
        session.clear()
        session["user_id"] = id[0]["id"]
        
        return redirect("/")
    else:
        return render_template("signup.html")