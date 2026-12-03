import requests

url = "http://127.0.0.1:8000/movies/"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Token 43d928914d6d3c8b377a9f12c999e49305161d73"
}

movies = [
    {"title": "KGF: Chapter 1", "year": 2018, "run_time": 156, "rating": 8, "director": "Prashanth Neel"},
    {"title": "KGF: Chapter 2", "year": 2022, "run_time": 168, "rating": 8, "director": "Prashanth Neel"},
    {"title": "Manjummel Boys", "year": 2024, "run_time": 135, "rating": 8, "director": "Chidambaram"},
    {"title": "Aavesham", "year": 2024, "run_time": 158, "rating": 8, "director": "Jithu Madhavan"},
    {"title": "Premalu", "year": 2024, "run_time": 156, "rating": 8, "director": "Girish A.D."},
    {"title": "Bramayugam", "year": 2024, "run_time": 139, "rating": 8, "director": "Rahul Sadasivan"},
    {"title": "Kumbalangi Nights", "year": 2019, "run_time": 135, "rating": 9, "director": "Madhu C. Narayanan"},
    {"title": "Drishyam", "year": 2013, "run_time": 160, "rating": 8, "director": "Jeethu Joseph"},
    {"title": "Vikram", "year": 2022, "run_time": 175, "rating": 8, "director": "Lokesh Kanagaraj"},
    {"title": "Kaithi", "year": 2019, "run_time": 145, "rating": 8, "director": "Lokesh Kanagaraj"},
    {"title": "RRR", "year": 2022, "run_time": 187, "rating": 8, "director": "S.S. Rajamouli"},
    {"title": "Kantara", "year": 2022, "run_time": 148, "rating": 8, "director": "Rishab Shetty"},
    {"title": "Inception", "year": 2010, "run_time": 148, "rating": 9, "director": "Christopher Nolan"},
    {"title": "Interstellar", "year": 2014, "run_time": 169, "rating": 9, "director": "Christopher Nolan"}
]

for movie in movies:
    response = requests.post(url, json=movie, headers=headers)
    if response.status_code == 201:
        print(f"Added: {movie['title']}")
    else:
        print(f"Failed ({response.status_code}): {movie['title']} -> {response.text}")
