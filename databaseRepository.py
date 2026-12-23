import databaseConnection

def getUsersTotalDiff0() -> tuple:
	connection = databaseConnection.connect()
	cursor = connection.cursor()

	cursor.execute("SELECT namus,won,lost,total, round(won*100/total,1) as winrate, round((0.4*won*100/total) + 0.6*(total*100/(total+20)),1) FROM users WHERE total != 0 ORDER BY 6 DESC")

	users = cursor.fetchall()

	cursor.close()
	connection.close()
	return users


def insertUser(name:str, password:str) -> None:
	connection = databaseConnection.connect()
	cursor = connection.cursor()
	sql = "INSERT INTO users (namus, password) VALUES (%s, %s)"

	cursor.execute(sql, (name,password))
	connection.commit()

	idUser = cursor.lastrowid
	
	cursor.close()
	connection.close()
	return idUser

def deleteUser(idUser:int) -> None:
	connection = databaseConnection.connect()
	cursor = connection.cursor()
	sql = "DELETE FROM users WHERE id = %s"

	cursor.execute(sql, (idUser,))
	connection.commit()

	cursor.close()
	connection.close()
	return None



def getHashPassword(name:str) -> str:
	connection = databaseConnection.connect()
	cursor = connection.cursor()
	
	sql = "SELECT password FROM users WHERE namus = %s"
	
	cursor.execute(sql,(name,))
	password = cursor.fetchone()

	cursor.close()
	connection.close()
	return password

def getStats(idUser:int) -> tuple:
	connection = databaseConnection.connect()
	cursor = connection.cursor()

	sql = "SELECT won,lost,total FROM users WHERE id = %s"

	cursor.execute(sql,(idUser,))
	stats = cursor.fetchone()

	cursor.close()
	connection.close()
	return stats



def changeStats(idUser:int, won:int, lost:int, total:int) -> None:
	print(idUser, won, lost, total)
	connection = databaseConnection.connect()
	cursor = connection.cursor()

	sql = "UPDATE users SET won = %s, lost = %s, total = %s WHERE id = %s"

	cursor.execute(sql,(won,lost,total,idUser))
	connection.commit()

	cursor.close()
	connection.close()

def getIdByName(name:str) -> int:
	connection = databaseConnection.connect()
	cursor = connection.cursor()

	sql = "SELECT id FROM users WHERE namus = %s"

	cursor.execute(sql,(name,))

	idUser = cursor.fetchone()
	
	cursor.close()
	connection.close()

	return idUser[0]