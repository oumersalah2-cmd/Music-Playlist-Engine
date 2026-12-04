from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.previous = None


class DoublyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _validate_song(self, song):
        if not isinstance(song, Song):
            raise ValueError("Invalid song")

        if type(song.duration) is not int or song.duration <= 0:
            raise ValueError("Invalid duration")

        node = self.head

        while node is not None:
            if node.song.song_id == song.song_id:
                raise ValueError("Duplicate song ID")

            node = node.next

    def add_song(self, song):
        self.insert_song(self.size, song)

    def insert_song(self, position, song):
        if type(position) is not int or not 0 <= position <= self.size:
            raise ValueError("Invalid position")

        self._validate_song(song)
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node

        elif position == 0:
            new_node.next = self.head
            self.head.previous = new_node
            self.head = new_node

        elif position == self.size:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node

        else:
            node = self.head

            for _ in range(position):
                node = node.next

            new_node.previous = node.previous
            new_node.next = node
            node.previous.next = new_node
            node.previous = new_node

        self.size += 1

    def remove_song(self, song_id):
        node = self.head

        while node is not None:
            if node.song.song_id == song_id:
                break

            node = node.next

        if node is None:
            print("Song not found")
            return False

        if node.previous is None:
            self.head = node.next
        else:
            node.previous.next = node.next

        if node.next is None:
            self.tail = node.previous
        else:
            node.next.previous = node.previous

        if node is self.current:
            if node.next is not None:
                self.current = node.next
            else:
                self.current = node.previous

        self.size -= 1

        if self.size == 0:
            self.head = None
            self.tail = None
            self.current = None

        return True

    def search_song(self, title):
        results = []
        node = self.head

        while node is not None:
            if node.song.title.casefold() == title.casefold():
                results.append(node.song)

            node = node.next

        return results

    def current_song(self):
        if self.current is None:
            return None

        return self.current.song

    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None

        if self.current.next is None:
            print("End of playlist")
        else:
            self.current = self.current.next

        return self.current.song

    def previous_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None

        if self.current.previous is None:
            print("Beginning of playlist")
        else:
            self.current = self.current.previous

        return self.current.song

    def display_playlist(self):
        node = self.head

        if node is None:
            print("Playlist is empty")

        while node is not None:
            print(node.song)
            node = node.next

    def total_duration(self):
        total = 0
        node = self.head

        while node is not None:
            total += node.song.duration
            node = node.next

        return total

    def reverse_playlist(self):
        node = self.head

        while node is not None:
            next_node = node.next

            node.next = node.previous
            node.previous = next_node

            node = next_node

        self.head, self.tail = self.tail, self.head