import json
import os
from utils import calculate_distance, get_translation

FILENAME = "MyData.json"

def save_data():
    try:
        a_coords = input("Введіть координати точки А (x, y): ").split()
        b_coords = input("Введіть координати точки В (x, y): ").split()
        lang = input("Введіть мову інтерфейсу (uk/en): ").strip().lower()

        data = {
            "x0": float(a_coords[0]), "y0": float(a_coords[1]),
            "x1": float(b_coords[0]), "y1": float(b_coords[1]),
            "lang": lang
        }

        with open(FILENAME, 'w', encoding='utf-16') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        print(f"Дані збережено в файл {FILENAME}")
    except (ValueError, IndexError):
        print("Помилка введення даних. Спробуйте ще раз.")

def main():
    if not os.path.exists(FILENAME):
        save_data()
        return

    try:
        with open(FILENAME, 'r', encoding='utf-16') as f:
            data = json.load(f)

        required_keys = ["x0", "y0", "x1", "y1", "lang"]
        if not all(key in data for key in required_keys):
            raise ValueError("Некоректні дані")

        t = get_translation(data["lang"])
        
        dist_a = calculate_distance(data["x0"], data["y0"])
        dist_b = calculate_distance(data["x1"], data["y1"])

        print(f"Мова: {t['lang_name']}")
        print(f"{t['point_a']}: {data['x0']} {data['y0']}")
        print(f"{t['point_b']}: {data['x1']} {data['y1']}")
        print(f"{t['dist_a']}: {dist_a:.3f}")
        print(f"{t['dist_b']}: {dist_b:.3f}")

        if dist_a > dist_b:
            print(t['a_further'])
        elif dist_b > dist_a:
            print(t['b_further'])
        else:
            print(t['equal'])

    except (ValueError, json.JSONDecodeError):
        save_data()

if __name__ == "__main__":
    main()