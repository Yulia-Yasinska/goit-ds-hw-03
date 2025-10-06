from pymongo import MongoClient
from pymongo.server_api import ServerApi

client = MongoClient("mongodb+srv://yasinskayulia:Qwaszx_342012007@cluster0.ifdmxxh.mongodb.net/", server_api=ServerApi('1'))

db = client.test
collection = db.cats

# READ

def show_all_cats():
    try:
        for cat in collection.find():
            print(cat)
    except Exception as e:
        print("Помилка при читанні:", e)


def find_cat_by_name(name):
    cat = collection.find_one({"name": name})
    if cat:
        print(cat)
    else:
        print(f"Кіт з ім'ям {name} не знайдений.")

# UPDATE

def update_cat_age(name, new_age):
    result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
    if result.matched_count:
        print(f"Вік кота {name} оновлено до {new_age}.")
    else:
        print(f"Кіт {name} не знайдений.")


def add_feature(name, feature):
    result = collection.update_one({"name": name}, {"$push": {"features": feature}})
    if result.matched_count:
        print(f"Додано характеристику '{feature}' коту {name}.")
    else:
        print(f"Кіт {name} не знайдений.")

# DELETE 

def delete_cat(name):
    result = collection.delete_one({"name": name})
    if result.deleted_count:
        print(f"Кіт {name} видалений.")
    else:
        print(f"Кіт {name} не знайдений.")


def delete_all_cats():
    result = collection.delete_many({})
    print(f"Видалено {result.deleted_count} котів.")


if __name__ == "__main__":
    print("Підключення успішне!")

    # Приклади викликів функцій
    show_all_cats()
    find_cat_by_name("barsik")
    update_cat_age("barsik", 5)
    add_feature("Lama", "спить цілий день")
    delete_cat("Liza")
    # delete_all_cats()