from flask import Flask,session, render_template, redirect, url_for, request, flash
from mysql.connector import IntegrityError
import gameUtils, databaseRepository, otherUtils


app = Flask("blackjack")
app.secret_key = "6bd89bd4d6662388771938451d53fb3a078608ff520f591105b5b35f0b564d35"
subpath = '/gg'



@app.route('/')
def main():
    if 'name' not in session or session["name"] == "":
        return redirect(subpath + "/register")
        

    elif "deck" not in session or session['deck'] == []:
        gameUtils.newGame()
        session["lost"], session["won"], session["total"] = databaseRepository.getStats(session['idUser'])
    return redirect(subpath + "/game")

@app.route('/game')
def game():
    
    if "deck" in session:
        if session['deck'] != []:
            message = gameUtils.decideMessage()
            return render_template(
            "blackjack.html", subpath=subpath, nombre=session["name"],
            jugador=session['player'],
            crupier=session['crupier'],
            puntos_jugador=gameUtils.checkPts(session['player'])[0],
            puntos_crupier=gameUtils.checkPts(session['crupier'])[0],
            terminada=session["ended"],
            estadisticas= f"{session["lost"]}/{session["won"]}/{session["total"]}",
            mensaje="" if session["ended"] == False else message,
            antes_jugador = session["lastCardPlayer"],
            antes_crupier = session["lastCardCrupier"],
            antes_terminada = session["lastEnded"])
    return redirect(subpath)


@app.route(f'/game/draw', methods=['POST'])
def draw():

    if "deck" in session and request.method == 'POST' and session["ended"] != True:

        session["player"].append(gameUtils.getCard(session["deck"]))
        session["lastCardPlayer"] = len(session["player"]) - 1
        session["lastCardCrupier"] = 2
        if gameUtils.checkPts(session["player"])[0] > 21:
            session["lastCardCrupier"] = 1
            session["lastEnded"] = True 
            gameUtils.defeat()
            session["ended"] = True
        session.modified = True

    return redirect(subpath + "/")

@app.route(f'/game/stand', methods=['POST'])
def stand():

    if "deck" in session and request.method == 'POST' and session["ended"] != True:
        session["lastEnded"] = True 
        session["lastCardPlayer"] = len(session["player"]) 
        crupierPoints = gameUtils.checkPts(session["crupier"])
        playerPoints = gameUtils.checkPts(session["player"])

        while crupierPoints == "hit" or crupierPoints[0] <= playerPoints[0]: 
            session["crupier"].append(gameUtils.getCard(session["deck"]))
            crupierPoints = gameUtils.checkPts(session["crupier"])
            playerPoints = gameUtils.checkPts(session["player"])
        
        session["lastCardCrupier"] = 1
        session["ended"] = True
        session.modified = True
        gameUtils.checkResult(crupierPoints[0],playerPoints[0])

    return redirect(subpath + "/")



@app.route(f'/game/new', methods=['GET','POST'])
def new():
    gameUtils.newGame()
    return redirect(subpath)


@app.route(f'/register', methods=["GET","POST"])
def register():
    otherUtils.resetEverything()

    if request.method == 'POST':
        name = request.form.get('nombre')
        passw = request.form.get('password')


        if otherUtils.isValidName(name):
            if otherUtils.isValidPassword(passw):
                name = name.strip().capitalize()
                try:
                    session["idUser"] = databaseRepository.insertUser(name, otherUtils.hashPassword(passw))
                    session["name"] = name
                except IntegrityError as e:
                    return render_template("register.html", subpath=subpath, 
                            error="Ya existe ese usuario en la base de datos. Prueba con otro", 
                            nombre=name)
                except BaseException as e:
                    return render_template("register.html", subpath=subpath, 
                            error=e, 
                            nombre=name)

            else:
                return render_template("register.html", subpath=subpath, 
                                   error="La contraseña debe tener mas de 5 carácteres", 
                                   nombre=name)
        else:
            return render_template("register.html", subpath=subpath, 
                                   error="El nombre debe de ser más de 3 caracteres y menos de 15, y no puede tener caracteres especiales", 
                                   nombre=name)
        
        return redirect(subpath)
    else:
        return render_template("register.html", subpath=subpath, 
                        error="", 
                        nombre="")

@app.route(f'/inicionSesiada', methods=["POST","GET"])
def inicionSesiada():
    otherUtils.resetEverything()

    if request.method== 'GET':

        return render_template("inicionSesiada.html",
                               subpath=subpath,
                               error="",
                               nombre="")
    if request.method== 'POST':
        name = request.form.get('nombre')
        passw = request.form.get('password')

        if otherUtils.isValidName(name) and otherUtils.isValidPassword(passw):
            hashpassw = databaseRepository.getHashPassword(name)

            if hashpassw:
                if otherUtils.isPassword(passw,hashpassw[0]):
                    session["name"] = name.capitalize()
                    session["idUser"] = databaseRepository.getIdByName(name)
                    return redirect(subpath)
                else:
                    return render_template("inicionSesiada.html",
                                           subpath=subpath,
                                           error="Contraseña no correcta",
                                           nombre=name)
            else:
                return render_template("inicionSesiada.html",
                                       subpath=subpath,
                                       error="No existe el usuario",
                                       nombre="")
    return redirect(subpath)


@app.route(f'/export', methods=["POST"])
def saveStats():
    if request.method == 'POST' and 'idUser' in session and session['idUser'] != -1:
        try:
            databaseRepository.changeStats(session['idUser'], session['won'],session['lost'],session['total'])
            flash("Estadísticas exportadas correctamente", "ok")
        except BaseException as e:
            flash(e,"error")
    return redirect(subpath)

@app.route(f'/delete', methods=["POST"])
def delete():
    if request.method == 'POST' and 'name' in session:
        try:
            databaseRepository.deleteUser(session['idUser'])
            flash("Cuenta eliminada correctamente", "ok")
        except BaseException as e:
            flash(e,"error")
    return redirect(subpath + "/register")


@app.route(f'/leaderboard')
def leaderboard():
    allUsers = databaseRepository.getUsersTotalDiff0()
    nombre = request.args.get("nombre", "")
    
    posicion = -1
    if nombre != "":
        for i,user in enumerate(allUsers):
            if user[0].lower() == nombre.lower():
                posicion = i
    
    return render_template("leaderboard.html", subpath=subpath, jugadores=allUsers,  posicion=posicion,
                            registrado = 'idUser' in session or session['idUser'] != -1 and session['total'] > 0)
