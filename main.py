import sqlite3
import pandas as p
database = "basketball.sqlite"
c = sqlite3.connect(database)
tables = p.read_sql(""" SELECT name FROM sqlite_master WHERE type='table'; """, c)
print(tables)
player = p.read_sql(""" SELECT * FROM Player; """, c)
print(player)
player_columns = p.read_sql("""PRAGMA table_info(Player); """, c)
print(player_columns)
salary = p.read_sql(""" SELECT * FROM Player_Salary; """, c)
print(salary)
salary_columns = p.read_sql(""" PRAGMA table_info(Player_Salary); """, c)
print(salary_columns)
result = p.read_sql(""" SELECT DISTINCT
       PS.nameTeam,
       P.full_name,
       PS.value,
       P.is_active
FROM Player P INNER JOIN Player_Salary PS ON P.full_name = PS.namePlayer ORDER BY PS.nameTeam; """, c)
print(result)