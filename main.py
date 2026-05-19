import sqlite3

# 连接到你刚才重命名的数据库文件
conn = sqlite3.connect('salary.db')
cursor = conn.cursor()

# 执行查询
cursor.execute("SELECT * FROM Wage")

# 打印结果
print("读取到的工资数据如下：")
for row in cursor.fetchall():
    print(row)

conn.close()