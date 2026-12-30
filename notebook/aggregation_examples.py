from connect import db

libros = db.libros

print("--- Libros por autor ---")
for doc in libros.aggregate([
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]):
    print(doc)

print("--- Libros por género ($unwind) ---")
for doc in libros.aggregate([
    {'$unwind': '$generos'},
    {'$group': {'_id': '$generos', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]):
    print(doc)

print("--- $lookup con editores ---")
editores = db.editores
editores.delete_many({})
ids = editores.insert_many([
    {'nombre': 'Secker & Warburg', 'pais': 'Reino Unido'},
    {'nombre': 'Ballantine Books', 'pais': 'EE.UU.'},
]).inserted_ids
libros.update_one({'titulo': '1984'}, {'$set': {'editor_id': ids[0]}})
libros.update_one({'titulo': 'Fahrenheit 451'}, {'$set': {'editor_id': ids[1]}})

for doc in libros.aggregate([
    {'$match': {'editor_id': {'$exists': True}}},
    {'$lookup': {'from': 'editores', 'localField': 'editor_id',
                 'foreignField': '_id', 'as': 'editor_info'}},
    {'$unwind': {'path': '$editor_info', 'preserveNullAndEmptyArrays': True}},
    {'$project': {'_id': 0, 'titulo': 1, 'editor_info.nombre': 1}}
]):
    print(doc)