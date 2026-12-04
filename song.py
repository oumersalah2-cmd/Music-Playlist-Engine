class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if type(song_id) not in (int, str):
            raise ValueError("Song ID must be an integer or string")

        if type(duration) is not int or duration <= 0:
            raise ValueError("Duration must be a positive integer")

        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __str__(self):
        return (
            f"{self.song_id} | {self.title} | "
            f"{self.artist} | {self.album} | "
            f"{self.duration} seconds"
        )