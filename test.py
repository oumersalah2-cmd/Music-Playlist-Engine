import unittest
import io

from contextlib import redirect_stdout
from song import Song
from singly_playlist import SinglyPlaylist
from doubly_playlist import DoublyPlaylist
from circular_playlist import CircularPlaylist


class TestPlaylists(unittest.TestCase):

    def setUp(self):
        self.variants = (
            SinglyPlaylist,
            DoublyPlaylist,
            CircularPlaylist
        )

        self.a = Song(1, "A", "Artist A", "Album A", 180)
        self.b = Song(2, "B", "Artist B", "Album B", 240)
        self.c = Song(3, "C", "Artist C", "Album C", 200)

    def create_playlist(self, variant):
        playlist = variant()

        playlist.add_song(self.a)
        playlist.add_song(self.b)
        playlist.add_song(self.c)

        return playlist

    def check_integrity(self, playlist, expected):
        node = playlist.head
        previous = None
        current_found = False

        self.assertEqual(playlist.size, len(expected))

        for song in expected:
            self.assertIsNotNone(node)
            self.assertIs(node.song, song)

            if isinstance(playlist, DoublyPlaylist):
                self.assertIs(node.previous, previous)

            if node is playlist.current:
                current_found = True

            previous = node
            node = node.next

        self.assertIs(playlist.tail, previous)

        if not expected:
            self.assertIsNone(playlist.head)
            self.assertIsNone(playlist.tail)
            self.assertIsNone(playlist.current)

        elif isinstance(playlist, CircularPlaylist):
            self.assertIs(node, playlist.head)
            self.assertTrue(current_found)

        else:
            self.assertIsNone(node)
            self.assertTrue(current_found)

    def test_add_song(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            self.check_integrity(
                playlist, [self.a, self.b, self.c]
            )

            self.assertIs(playlist.current_song(), self.a)

    def test_total_duration(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            self.assertEqual(playlist.total_duration(), 620)

    def test_insert_song(self):
        for variant in self.variants:
            playlist = variant()

            playlist.insert_song(0, self.b)
            playlist.insert_song(0, self.a)
            playlist.insert_song(2, self.c)

            middle = Song(4, "D", "Artist D", "Album D", 100)
            playlist.insert_song(1, middle)

            self.check_integrity(
                playlist, [self.a, middle, self.b, self.c]
            )

            self.assertIs(playlist.current_song(), self.b)

    def test_duplicate_id(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            with self.assertRaises(ValueError):
                playlist.add_song(self.a)

            self.check_integrity(
                playlist, [self.a, self.b, self.c]
            )

    def test_invalid_duration(self):
        for duration in (-10, 0, 1.5, "180", True):
            with self.assertRaises(ValueError):
                Song(5, "Invalid", "Artist", "Album", duration)

        for variant in self.variants:
            playlist = self.create_playlist(variant)

            invalid = Song(5, "Invalid", "Artist", "Album", 100)
            invalid.duration = -1

            with self.assertRaises(ValueError):
                playlist.add_song(invalid)

            self.check_integrity(
                playlist, [self.a, self.b, self.c]
            )

    def test_invalid_position(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            new_song = Song(4, "D", "Artist", "Album", 100)

            for position in (-1, 4, 1.5):
                with self.assertRaises(ValueError):
                    playlist.insert_song(position, new_song)

            self.check_integrity(
                playlist, [self.a, self.b, self.c]
            )

    def test_search_song(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            duplicate_title = Song(
                4, "a", "Other Artist", "Other Album", 100
            )

            playlist.add_song(duplicate_title)

            self.assertEqual(
                playlist.search_song("A"),
                [self.a, duplicate_title]
            )

            self.assertEqual(playlist.search_song("Missing"), [])

    def test_next_song(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            self.assertIs(playlist.next_song(), self.b)
            self.assertIs(playlist.next_song(), self.c)

            if variant is CircularPlaylist:
                self.assertIs(playlist.next_song(), self.a)
            else:
                self.assertIs(playlist.next_song(), self.c)

    def test_previous_song(self):
        playlist = self.create_playlist(DoublyPlaylist)

        self.assertIs(playlist.previous_song(), self.a)

        playlist.next_song()
        playlist.next_song()

        self.assertIs(playlist.previous_song(), self.b)

    def test_remove_current_song(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            playlist.next_song()
            self.assertTrue(playlist.remove_song(2))

            self.assertIs(playlist.current_song(), self.c)
            self.assertEqual(playlist.total_duration(), 380)

            self.check_integrity(
                playlist, [self.a, self.c]
            )

    def test_remove_head(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            playlist.remove_song(1)

            self.check_integrity(
                playlist, [self.b, self.c]
            )

            self.assertIs(playlist.current_song(), self.b)

    def test_remove_tail(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            playlist.next_song()
            playlist.next_song()
            playlist.remove_song(3)

            self.check_integrity(
                playlist, [self.a, self.b]
            )

            if variant is CircularPlaylist:
                self.assertIs(playlist.current_song(), self.a)
            else:
                self.assertIs(playlist.current_song(), self.b)

    def test_remove_missing_song(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            self.assertFalse(playlist.remove_song(999))

            self.check_integrity(
                playlist, [self.a, self.b, self.c]
            )

    def test_reverse_playlist(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            playlist.next_song()
            playlist.remove_song(2)
            playlist.reverse_playlist()

            self.check_integrity(
                playlist, [self.c, self.a]
            )

            self.assertIs(playlist.current_song(), self.c)

            playlist.reverse_playlist()

            self.check_integrity(
                playlist, [self.a, self.c]
            )

    def test_display_playlist(self):
        for variant in self.variants:
            playlist = self.create_playlist(variant)

            output = io.StringIO()

            with redirect_stdout(output):
                playlist.display_playlist()

            lines = output.getvalue().strip().splitlines()

            self.assertEqual(
                lines,
                [str(self.a), str(self.b), str(self.c)]
            )

    def test_empty_playlist(self):
        for variant in self.variants:
            playlist = variant()

            self.assertIsNone(playlist.current_song())
            self.assertIsNone(playlist.next_song())
            self.assertEqual(playlist.total_duration(), 0)
            self.assertEqual(playlist.search_song("A"), [])
            self.assertFalse(playlist.remove_song(1))

            if variant is DoublyPlaylist:
                self.assertIsNone(playlist.previous_song())

            playlist.display_playlist()
            playlist.reverse_playlist()

            self.check_integrity(playlist, [])

    def test_single_song(self):
        for variant in self.variants:
            playlist = variant()

            playlist.add_song(self.a)
            playlist.reverse_playlist()

            self.check_integrity(playlist, [self.a])
            self.assertIs(playlist.next_song(), self.a)

            playlist.remove_song(1)

            self.check_integrity(playlist, [])

    def test_circular_traversal(self):
        playlist = self.create_playlist(CircularPlaylist)

        node = playlist.head

        for song in (self.a, self.b, self.c):
            self.assertIs(node.song, song)
            node = node.next

        self.assertIs(node, playlist.head)
        self.assertEqual(playlist.total_duration(), 620)
        self.assertEqual(playlist.search_song("Missing"), [])


if __name__ == "__main__":
    unittest.main()