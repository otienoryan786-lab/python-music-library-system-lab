# Music Library System

A Python `Song` class for MusicTech Innovations' music library. Each song stores its own details, and the class keeps library-wide statistics that update automatically whenever a new song is created.

## Features

- Create a song with a `name`, `artist` and `genre`
- Track the total number of songs (`Song.count`)
- List all unique genres (`Song.genres`) and artists (`Song.artists`)
- Count songs per genre (`Song.genre_count`) and per artist (`Song.artists_count`)

## Installation

```bash
git clone https://github.com/<your-username>/python-music-library-system-lab.git
cd python-music-library-system-lab
pipenv install
pipenv shell
```

## Usage

```python
from song import Song

Song("99 Problems", "Jay Z", "Rap")
Song("Halo", "Beyonce", "Pop")
Song("Crazy in Love", "Beyonce", "Pop")

print(Song.count)          # 3
print(Song.genres)         # ['Rap', 'Pop']
print(Song.artists)        # ['Jay Z', 'Beyonce']
print(Song.genre_count)    # {'Rap': 1, 'Pop': 2}
print(Song.artists_count)  # {'Jay Z': 1, 'Beyonce': 2}
```

## Class design

| Type | Name | Purpose |
|------|------|---------|
| Attribute | `name`, `artist`, `genre` | Details of one song |
| Class attribute | `count` | Total songs created |
| Class attribute | `genres`, `artists` | Unique genres / artists |
| Class attribute | `genre_count`, `artists_count` | Songs per genre / artist |
| Class method | `add_song_to_count` | Adds 1 to `count` |
| Class method | `add_to_genres`, `add_to_artists` | Adds to the lists without duplicates |
| Class method | `add_to_genre_count`, `add_to_artists_count` | Adds 1 to a key, or creates it at 1 |

All class methods are called from `__init__`, so they run every time a song is created.

## Running the tests

```bash
pytest
```

## Screenshot

![Pytest output showing all 6 tests passing](screenshots/tests-passing.png)

## Author

Ryan Otieno