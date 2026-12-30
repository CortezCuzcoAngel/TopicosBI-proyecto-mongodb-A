from connect import db

libros = db.libros

# delete_one
res = libros.delete_one({'titulo': 'Cumbres borrascosas'})
print('delete_one eliminados:', res.deleted_count)

# delete_many (stock = 0 o menor)
res2 = libros.delete_many({'stock': {'$lte': 0}})
print('delete_many eliminados:', res2.deleted_count)

# Vaciar colección (NO descomentar hasta el final)
# res3 = libros.delete_many({})
# print('Total eliminados:', res3.deleted_count)