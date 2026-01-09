import mysql.connector as connector


class DBHelper:
    def __init__(self):
        self.con = connector.connect(host='localhost', port='3306', user='root',
                                     password='Dhathu@26', database='pythontest')
        query = 'create table if not exists user(userId int primary key, userName varchar(200),phone varchar(12))'
        cur = self.con.cursor()
        cur.execute(query)
        print("created")

    # insert
    def insert_user(self, userid, username, phone):
        query = "insert into user(userId,userName,phone) values({},'{}','{}')".format(
            userid, username, phone)
        print(query)
        cur = self.con.cursor()
        cur.execute(query)
        self.con.commit()
        print("user saved in db")

    # fetch all
    def fetch_all(self):
        query = "select * from user"
        cur = self.con.cursor()
        cur.execute(query)
        for row in cur:
            print("UserID: ", row[0])
            print("User Name: ", row[1])
            print("Phone: ", row[2])
            print()
            print()

    # fetch one
    def fetch_one(self, userid):
        query = "select * from user where userId ={}".format(userid)
        cur = self.con.cursor()
        cur.execute(query)
        for row in cur:
            print("UserID: ", row[0])
            print("User Name: ", row[1])
            print("Phone: ", row[2])
            print()

    # delete_user
    def delete_user(self, userid):
        query = "delete from user where userId = {}".format(userid)
        cur = self.con.cursor()
        cur.execute(query)
        self.con.commit()
        print("deleted {}".format(userid))
        print()

    # update
    def update_user(self, userid, newName, newPhone):
        query = "update user set userName='{}',phone='{}' where userId ={}".format(
            newName, newPhone, userid)
        cur = self.con.cursor()
        cur.execute(query)
        self.con.commit()
        print("user {} updated".format(userid))
        print()
