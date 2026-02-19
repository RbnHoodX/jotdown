from models import Note


class NoteRepository:
    def __init__(self):
        self._notes = {}
        self._next_id = 1

    def find_all(self):
        return list(self._notes.values())
