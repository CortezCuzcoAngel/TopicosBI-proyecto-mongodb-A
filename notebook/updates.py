from connect import db
from pymongo import UpdateOne

libros = db.libros

res = libros.update_one({'titulo': 'Don Quijote'}, {'$inc': {'stock': 1}})
print('update_one:', res.matched_count, res.modified_count)

res2 = libros.update_many({}, {'$set': {'disponible': True}})
print('update_many:', res2.matched_count, res2.modified_count)

nuevo = {'titulo': 'Don Quijote — edición nueva', 'autor': 'Cervantes', 'anio': 1605}
res3 = libros.replace_one({'titulo': 'Don Quijote'}, nuevo)
print('replace_one:', res3.matched_count, res3.modified_count)

operations = [UpdateOne({'titulo': '1984'}, {'$set': {'stock': 5}})]
res4 = libros.bulk_write(operations)
print('bulk_write modificados:', res4.modified_count)