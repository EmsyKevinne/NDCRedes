import re
from flask import session
from werkzeug.security import generate_password_hash, check_password_hash

def isValidName(name:str) -> bool:
	"""
	Valida el nombre antes de meterlo en la base sql
	"""
	patron = r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:[ '-][A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*$"

	if len(name) < 2 or len(name) > 15:
		return False

	if not bool(re.fullmatch(patron, name.strip())):
		return False

	return True

def isValidPassword(password:str) -> bool:
	if len(password) < 5 or len(password) > 200:
		return False

	return True

def hashPassword(password:str) -> str:	
	return generate_password_hash(password)

def isPassword(password:str, hashPassword:str) -> bool:
	return check_password_hash(hashPassword, password) 

def resetEverything() -> None:
	session["name"] = ""
	session["idUser"] = -1
	session["deck"] = []
	session["wins"] = 0
	session["losses"] = 0
	session["total"] = 0