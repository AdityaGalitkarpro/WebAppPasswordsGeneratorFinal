
import mysql.connector as mysql
from mysql.connector import errorcode
import re
import hashlib


class Database:

    db_host = '127.0.0.1'
    db_user = 'root'
    db_pass = 'root'
    db_name = 'pgs_database'
    db_port = '8889'
    con = False
    result = []
    myQuery = ['SHOW DATABASES', 'SHOW TABLES', 'SHOW COLUMNS FROM ']
    numResults = ""
    myconn = ""
    escapeStringData = ""

    def __init__(self):
        print('from mysql_crud')
        print(type(self.result))

    def connect(self):
        try:
            self.myconn = mysql.connect(host=self.db_host, port=self.db_port, user=self.db_user, password=self.db_pass,
                                        database=self.db_name)
            self.con = True
            return self.con
        except mysql.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print('Something is wrong with your user name or password')
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print('Database does not exist')
            else:
                print(err)
        else:
            self.myconn.close()

    def disconnect(self):
        try:
            self.myconn.close()
            self.con = False
            return self.con
        except mysql.Error as err:
            print(err)

    def sql(self, sql):
        self.connect()
        query = self.myconn.cursor(buffered=True, dictionary=True, )
        query.execute(sql)
        result = query.fetchall()
        self.disconnect()
        return result

    def sql_Insert(self, sql, val):
        self.connect()
        query = self.myconn.cursor(buffered=True, dictionary=True, )
        query.execute(sql, val)
        self.myconn.commit()
        self.disconnect()

    def sql_Update(self, sql, val):
        self.connect()
        query = self.myconn.cursor(buffered=True, dictionary=True, )
        query.execute(sql, val)
        self.myconn.commit()
        self.disconnect()

    def sql_Delete(self, sql):
        self.connect()
        query = self.myconn.cursor(buffered=True, dictionary=True, )
        query.execute(sql)
        self.myconn.commit()
        self.disconnect()

    def escapeString(self, data):
        self.escapeStringData = re.escape(data)
        return self.escapeStringData

    def ListOfDatabases(self):
        result = self.sql(self.myQuery[0])
        return result

    def ListOfTables(self):
        result = self.sql(self.myQuery[1])
        return result

    def ListOfColumns(self, table_name):
        result = self.sql(self.myQuery[2] + table_name)
        return result


class Encode:
    result = []

    def md5(self, data):
        self.result = hashlib.md5(data.encode()).hexdigest()
        return self.result

    def sha1(self, data):
        self.result = hashlib.sha1(data.encode()).hexdigest()
        return self.result

    def sha224(self, data):
        self.result = hashlib.sha224(data.encode()).hexdigest()
        return self.result

    def sha384(self, data):
        self.result = hashlib.sha384(data.encode()).hexdigest()
        return self.result

    def sha256(self, data):
        self.result = hashlib.sha256(data.encode()).hexdigest()
        return self.result

    def sha512(self, data):
        self.result = hashlib.sha512(data.encode()).hexdigest()
        return self.result
