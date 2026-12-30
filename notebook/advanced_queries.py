from connect import db

libros = db.libros

print("--- $and implícito: Cervantes y anio <= 1615 ---")
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc['titulo'], doc['anio'])

print("--- $or: Cervantes o anio >= 1900 ---")
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc['titulo'], doc['anio'])

print("--- $not: anio NO >= 2000 ---")
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc['titulo'], doc['anio'])

print("--- $nor: ni anio < 1500 ni stock 0 ---")
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}):
    print(doc['titulo'])

print("--- Arrays: generos con $all ---")
for doc in libros.find({'generos': {'$all': ['ciencia ficción', 'distopía']}}):
    print(doc['titulo'])

print("--- Arrays: generos con $size 3 ---")
for doc in libros.find({'generos': {'$size': 3}}):
    print(doc['titulo'])

print("--- Documento embebido: editorial.pais ---")
for doc in libros.find({'editorial.pais': 'EE.UU.'}):
    print(doc['titulo'], doc['editorial'])

print("--- Regex: titulo empieza con La/El ---")
for doc in libros.find({'titulo': {'$regex': '^(La|El)', '$options': 'i'}}):
    print(doc['titulo'])

print("--- Sort anio desc, skip 2, limit 5 ---")
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

print("Cantidad anio >= 1900:", libros.count_documents({'anio': {'$gte': 1900}}))