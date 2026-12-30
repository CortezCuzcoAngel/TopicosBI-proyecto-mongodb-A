from connect import db

libros = db.libros

libros.create_index('titulo')
libros.create_index([('autor', 1), ('anio', -1)])
libros.create_index('generos')
libros.create_index('isbn', unique=True, sparse=True)

print("Índices creados:")
print(libros.index_information())

# Plan de consulta con explain
plan = libros.find({'autor': 'George Orwell'}).explain()
print("Etapa ganadora:", plan['queryPlanner']['winningPlan'])

libros.drop_index('titulo_1')
print("Índices tras eliminar titulo_1:")
print(list(libros.index_information().keys()))