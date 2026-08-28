dish_cat = input("Выберите категорию (напиток, суп, десерт) :")

match dish_cat.lower():
    case "напиток":
        dish = input("Выберите чай, кофе, сок :")
        match dish.lower():
            case "чай":
                print (f"Цена напитка {dish.lower()} равна 1.5")
            case "кофе":
                print (f"Цена напитка {dish.lower()} равна 3.15")
            case "сок":
                print (f"Цена напитка {dish.lower()} равна 2.0")
            case _:
                print(f"Напиток {dish.lower()} не найден")
    case "суп":
        dish = input("Выберите борщ, щи, суп-пюре :")
        match dish.lower():
            case "борщ":
                print (f"Цена супа {dish.lower()} равна 5.75")
            case "щи":
                print (f"Цена супа {dish.lower()} равна 4.0")
            case "суп-пюре":
                print (f"Цена супа {dish.lower()} равна 3.70")
            case _:
                print(f"Суп {dish.lower()} не найден")
    case "десерт":
        dish = input("Выберите торт, мороженое, фрукты :")
        match dish.lower():
            case "торт":
                print (f"Цена десерта {dish.lower()} равна 7.2")
            case "мороженое":
                print (f"Цена десерта {dish.lower()} равна 3.4")
            case "фрукты":
                print (f"Цена десерта {dish.lower()} равна 5.0")
            case _:
                print(f"Десерт {dish.lower()} не найден")
    case _:
        print("Категория не найдена")

