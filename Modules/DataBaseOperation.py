from Modules.db_connection import Database


class CRUDOperation:
    def __init__(self):
        print("ClassName: CRUDOperation")

    def query_fire_read(sql):
        try:
            db = Database()
            return db.sql(sql)
        except Exception as e:
            print(e)
            return False

    def query_fire_insert(sql, val):
        try:
            db = Database()
            return db.sql_Insert(sql, val)

        except Exception as e:
            print(e)
            return False

    def query_fire_update(sql, val):
        try:
            db = Database()
            db.sql_Update(sql, val)
            return True

        except Exception as e:
            print(e)
            return False

    def query_fire_delete(sql):
        try:
            db = Database()
            db.sql_Delete(sql)
            return True

        except Exception as e:
            print(e)
            return False
