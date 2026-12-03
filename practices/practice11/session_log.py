class SessionLog:
    def __init__(self):
        self._events = {}
        self._next = 0

    def append(self, kind, body):
        seq = self._next
        self._next += 1
        self._events[seq] = {"seq": seq, "kind": kind, "body": body}
        return seq

    def get(self, seq):
        return self._events[seq]

    def find(self, kind):
        return [seq for seq, ev in self._events.items() if kind in ev["kind"]]

    def redact(self, seq, start, length, replacement):
        ev = self._events[seq]
        raw = ev["body"].encode("utf-8")
        if start < 0 or length < 0 or start + length > len(raw):
            raise ValueError("span out of range")
        updated = raw[:start] + replacement.encode("utf-8") + raw[start + length :]
        ev["body"] = updated.decode("utf-8")

    def dump(self):
        lines = []
        for seq in sorted(self._events):
            ev = self._events[seq]
            body = ev["body"].replace("\n", "\\n").replace("\t", "\\t").replace("\\", "\\\\")
            lines.append(f"{seq}\t{ev['kind']}\t{body}")
        return "\n".join(lines).encode("utf-8")

    def load(self, blob):
        text = blob.decode("utf-8", errors="replace")
        if text == "":
            self._events = {}
            self._next = 0
            return
        if text.endswith("\n"):
            text = text[:-1]
        if text == "":
            self._events = {}
            self._next = 0
            return
        for line in text.split("\n"):
            parts = line.split("\t")
            seq = int(parts[0])
            kind = parts[1]
            escaped = "\t".join(parts[2:])
            body = escaped.replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", "\\")
            self._events[seq] = {"seq": seq, "kind": kind, "body": body}
        self._next = len(self._events)
