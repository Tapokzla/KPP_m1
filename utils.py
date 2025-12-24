import math

def calculate_distance(x, y):
    return math.sqrt(x**2 + y**2)

def get_translation(lang):
    translations = {
        "uk": {
            "lang_name": "Українська",
            "point_a": "Координати точки А (x, y)",
            "point_b": "Координати точки В (x, y)",
            "dist_a": "Відстань до точки А",
            "dist_b": "Відстань до точки В",
            "a_further": "Відстань до точки А більше!",
            "b_further": "Відстань до точки В більше!",
            "equal": "Відстані однакові!",
            "saved": "Дані збережено в файл MyData.json"
        },
        "en": {
            "lang_name": "English",
            "point_a": "Coordinates of point A (x, y)",
            "point_b": "Coordinates of point B (x, y)",
            "dist_a": "Distance to point A",
            "dist_b": "Distance to point B",
            "a_further": "Distance to point A is greater!",
            "b_further": "Distance to point B is greater!",
            "equal": "Distances are equal!",
            "saved": "Data saved to MyData.json"
        }
    }
    return translations.get(lang, translations["uk"])