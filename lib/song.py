from __future__ import annotations

from typing import ClassVar


class Song:
    """A song in the music library.

    Each Song stores its own name, artist and genre. The class also keeps
    library-wide statistics (total songs, unique artists/genres and how many
    songs each genre/artist has) that are updated every time a Song is created.
    """

    # --- Class attributes (shared by every Song) ---
    count: ClassVar[int] = 0              # total number of Song objects created
    genres: ClassVar[list[str]] = []            # unique genres, e.g. ["Rap", "Pop"]
    artists: ClassVar[list[str]] = []           # unique artists, e.g. ["Jay Z", "Beyonce"]
    genre_count: ClassVar[dict[str, int]] = {}       # songs per genre, e.g. {"Rap": 5, "Rock": 1}
    artists_count: ClassVar[dict[str, int]] = {}     # songs per artist, e.g. {"Beyonce": 17}
    # The lab's test file reads/resets `Song.artist_count` (singular), while the
    # instructions call it `artists_count`. We support both names.
    artist_count: ClassVar[dict[str, int]] = {}

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Every new song updates the class-level statistics
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total song count by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the genres list only if it is not already there."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the artists list only if not already there."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increase the song count for a genre (starting at 1 for new genres)."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increase the song count for an artist (starting at 1 for new artists).

        Both `artists_count` and its alias `artist_count` are updated so the
        lab's tests and the written instructions both work.
        """
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1