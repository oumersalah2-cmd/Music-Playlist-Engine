from song import Song
from singly_playlist import SinglyPlaylist
from doubly_playlist import DoublyPlaylist
from circular_playlist import CircularPlaylist


def demonstrate(playlist, name):
    print("\n" + "=" * 40)
    print(name)
    print("=" * 40)

    song_a = Song(1, "A", "Artist A", "Album A", 180)
    song_b = Song(2, "B", "Artist B", "Album B", 240)
    song_c = Song(3, "C", "Artist C", "Album C", 200)

    playlist.add_song(song_a)
    playlist.add_song(song_b)
    playlist.add_song(song_c)

    print("\nOriginal playlist:")
    playlist.display_playlist()

    print("\nTotal duration:", playlist.total_duration())

    print("\nCurrent:", playlist.current_song())
    print("Next:", playlist.next_song())
    print("Next:", playlist.next_song())

    if isinstance(playlist, DoublyPlaylist):
        print("Previous:", playlist.previous_song())

    elif isinstance(playlist, CircularPlaylist):
        print("Next:", playlist.next_song())
        playlist.next_song()

    else:
        print("Next:", playlist.next_song())

        # Restore B as the selected song using navigation.
        playlist.reverse_playlist()
        playlist.next_song()
        playlist.reverse_playlist()

    print("\nSelected before deletion:", playlist.current_song())

    print("\nRemoving song B:")
    playlist.remove_song(2)
    playlist.display_playlist()

    print("Current:", playlist.current_song())
    print("Total duration:", playlist.total_duration())

    print("\nReversed playlist:")
    playlist.reverse_playlist()
    playlist.display_playlist()

    print("Current:", playlist.current_song())


if __name__ == "__main__":
    demonstrate(SinglyPlaylist(), "Singly Linked Playlist")
    demonstrate(DoublyPlaylist(), "Doubly Linked Playlist")
    demonstrate(CircularPlaylist(), "Circular Singly Linked Playlist")