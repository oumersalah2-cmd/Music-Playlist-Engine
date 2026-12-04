from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class CircularPlaylist:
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

        for _ in range(self.size):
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
            new_node.next = new_node

        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head

        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node

        else:
            node = self.head

            for _ in range(position - 1):
                node = node.next

            new_node.next = node.next
            node.next = new_node

        self.size += 1

    def remove_song(self, song_id):
        node = self.head
        previous = self.tail

        for _ in range(self.size):
            if node.song.song_id == song_id:

                if self.size == 1:
                    self.head = None
                    self.tail = None
                    self.current = None
                    self.size = 0
                    return True

                previous.next = node.next

                if node is self.head:
                    self.head = node.next

                if node is self.tail:
                    self.tail = previous

                if node is self.current:
                    self.current = node.next

                self.tail.next = self.head
                self.size -= 1

                return True

            previous = node
            node = node.next

        print("Song not found")
        return False

    def search_song(self, title):
        results = []
        node = self.head

        for _ in range(self.size):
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

        self.current = self.current.next

        return self.current.song

    def display_playlist(self):
        node = self.head

        if node is None:
            print("Playlist is empty")

        for _ in range(self.size):
            print(node.song)
            node = node.next

    def total_duration(self):
        total = 0
        node = self.head

        for _ in range(self.size):
            total += node.song.duration
            node = node.next

        return total

    def reverse_playlist(self):
        if self.size <= 1:
            return

        previous = self.tail
        node = self.head

        for _ in range(self.size):
            next_node = node.next
            node.next = previous
            previous = node
            node = next_node

        self.head, self.tail = self.tail, self.head
        self.tail.next = self.head