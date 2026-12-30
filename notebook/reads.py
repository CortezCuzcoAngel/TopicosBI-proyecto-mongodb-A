from connect import db

libros = db.libros

print("--- Todos ---")
for doc in libros.find():
    print(doc)

print("--- Autor: Gabriel García Márquez ---")
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

print("--- Año >= 1950 ---")
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])