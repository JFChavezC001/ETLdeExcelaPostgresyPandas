#con este código agregaremos una tabla a una base de datos de postgres
import pandas as pd
import sqlalchemy as sqla
import psycopg2 as psg

#print("SQLalchemy version: ", sqlalchemy.__version__)

#agregamos los parametros de conexion
dbname = 'postgres'#nombre de la base de datos
user = 'postgres'#usuario
password = 'postgres'#contrasena
host = 'localhost'#servidor en este caso es un servidor local
port = '5432'#puerto que ocupa pgadmin y postgresql
table = "crimen"#nombre de la tabla que crearemos 

#creamos el motor
#le pasamos el driver de la db (postgresql+psycopg2)
#pasamos los parametros
engine= sqla.create_engine('postgresql+psycopg2://' +user+':'+password+'@'+host+':'+port+'/'+dbname+'')

#con ayuda de pandas (pd) leeremos el dataset que cargaremos en postgresl
df=pd.read_csv(r'C:\DataSets\mexico_crime.csv\mexico_crime.csv')

#a traves del metodo to_sql podremos cargar el dataset 
# pasamos el nombre de la tabla que será creada (crimen)
#pasamos el motor que hemos creado con anterioridad(engine)
#evitamos que nos cree un incice a travez de "index= False"
#en caso de que ya exista esta tabla la podremos remplasar 
df.to_sql(table, engine, index=False, if_exists='replace')