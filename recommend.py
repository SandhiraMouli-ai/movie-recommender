movies = [
    {"title": "Space Beyond", "genre": "Sci-Fi"},
    {"title": "Laughing Days", "genre": "Comedy"},
    {"title": "The Last Forest", "genre": "Adventure"},
    {"title": "Robot Tomorrow", "genre": "Sci-Fi"},
    {"title": "Weekend Friends", "genre": "Comedy"},
]
choice = input("Your favourite genre: ").strip().lower()
matches = [m["title"] for m in movies if m["genre"].lower() == choice]
print("Recommendations:")
print("\n".join(matches) if matches else "No matches. Try Sci-Fi, Comedy or Adventure.")
