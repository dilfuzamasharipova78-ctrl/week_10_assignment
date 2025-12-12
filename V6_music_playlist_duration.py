def categorize_music(track_list):
    music_dictionary = {}
    for a in track_list:
        artist, songname, seconds_new = a.split("-")
        seconds = int(seconds_new)
        if artist in music_dictionary:
            music_dictionary[artist].append((songname, seconds))
        else:
            music_dictionary[artist] = [(songname, seconds)]
    return music_dictionary

def report_artist_time(music_dictionary):
    for artist, tracks in music_dictionary.items():
        total_seconds = 0
        for tracks, seconds in tracks:
            total_seconds += seconds
        print(f"{artist}: {total_seconds} seconds total")

track_list = [
    "Taylor Swift-Shake it Off-240",
    "Queen-Bohemian Rhapsody-355",
    "Taylor Swift-Love Story-235",
    "Drake-God's Plan-200",
    "Queen-We Will Rock You-120",
    "Drake-Hotline Bling-260"
]

music_dictionary = categorize_music(track_list)
report_artist_time(music_dictionary)
