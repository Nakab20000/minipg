# Flyweight Cache
class NoteCache:
    def __init__(self):
        self.cache = {}

    def get_note(self, note_id, content):
        if note_id not in self.cache:
            self.cache[note_id] = content
        return self.cache[note_id]
