import unittest

from session_log import SessionLog


class TestSessionLog(unittest.TestCase):
    def test_append_seqs_and_get_is_a_copy(self):
        log = SessionLog()
        self.assertEqual(log.append("note", "hello"), 0)
        self.assertEqual(log.append("note", "world"), 1)
        got = log.get(0)
        self.assertEqual(got, {"seq": 0, "kind": "note", "body": "hello"})
        got["body"] = "mutated"
        got["kind"] = "other"
        self.assertEqual(log.get(0)["body"], "hello")
        self.assertEqual(log.get(0)["kind"], "note")

    def test_missing_seq_raises(self):
        log = SessionLog()
        with self.assertRaises(KeyError):
            log.get(0)

    def test_find_exact_kind_and_ascending(self):
        log = SessionLog()
        log.append("catalog", "x")
        log.append("cat", "y")
        log.append("dog", "z")
        log.append("cat", "w")
        self.assertEqual(log.find("cat"), [1, 3])
        self.assertEqual(log.find("missing"), [])

        other = SessionLog()
        other.load("2\tq\tm\n0\tq\tn\n".encode("utf-8"))
        self.assertEqual(other.find("q"), [0, 2])

    def test_redact_ascii(self):
        log = SessionLog()
        log.append("note", "abcd")
        log.redact(0, 1, 2, "XYZ")
        self.assertEqual(log.get(0)["body"], "aXYZd")
        log.redact(0, 2, 0, "-")
        self.assertEqual(log.get(0)["body"], "aX-YZd")

    def test_redact_code_points(self):
        log = SessionLog()
        log.append("note", "café")
        log.redact(0, 3, 1, "e")
        self.assertEqual(log.get(0)["body"], "cafe")

        log.append("note", "a😊b")
        log.redact(1, 1, 1, "")
        self.assertEqual(log.get(1)["body"], "ab")

        log.append("note", "ça")
        log.redact(2, 0, 1, "")
        self.assertEqual(log.get(2)["body"], "a")

    def test_redact_out_of_range(self):
        log = SessionLog()
        log.append("note", "hi")
        for args in ((-1, 1, "x"), (0, -1, "x"), (1, 2, "x"), (3, 0, "x")):
            with self.assertRaises(ValueError):
                log.redact(0, *args)
        self.assertEqual(log.get(0)["body"], "hi")
        log.redact(0, 2, 0, "!")
        self.assertEqual(log.get(0)["body"], "hi!")

    def test_dump_exact_and_sorted(self):
        log = SessionLog()
        log.append("note", "a\nb")
        self.assertEqual(log.dump(), "0\tnote\ta\\nb\n".encode("utf-8"))

        log = SessionLog()
        log.append("note", "a\\nb")
        self.assertEqual(log.dump(), "0\tnote\ta\\\\nb\n".encode("utf-8"))

        log = SessionLog()
        log.append("note", "a\tb")
        self.assertEqual(log.dump(), "0\tnote\ta\\tb\n".encode("utf-8"))

        log = SessionLog()
        log.load("2\tq\tm\n0\tq\tn".encode("utf-8"))
        self.assertEqual(log.dump(), "0\tq\tn\n2\tq\tm\n".encode("utf-8"))

    def test_roundtrip_unicode_and_escapes(self):
        log = SessionLog()
        body = "a\\b\nç\t😊\r"
        kind = "mémo"
        log.append(kind, body)
        log.append("note", "")
        restored = SessionLog()
        restored.load(log.dump())
        self.assertEqual(restored.get(0)["kind"], kind)
        self.assertEqual(restored.get(0)["body"], body)
        self.assertEqual(restored.get(1)["body"], "")
        self.assertEqual(restored.find("note"), [1])

    def test_load_replaces_previous_events(self):
        log = SessionLog()
        log.append("keep", "no")
        log.append("keep", "no2")
        fresh = SessionLog()
        fresh.append("new", "yes")
        log.load(fresh.dump())
        self.assertEqual(log.find("keep"), [])
        self.assertEqual(log.get(0)["body"], "yes")
        with self.assertRaises(KeyError):
            log.get(1)

    def test_append_after_loaded_gap(self):
        log = SessionLog()
        log.load("0\tt\ta\n5\tt\tb\n".encode("utf-8"))
        self.assertEqual(log.append("t", "c"), 6)
        self.assertEqual(log.get(6)["body"], "c")
        self.assertEqual(log.find("t"), [0, 5, 6])

    def test_empty_log(self):
        log = SessionLog()
        self.assertEqual(log.dump(), b"")
        log.append("note", "x")
        log.load(b"")
        self.assertEqual(log.dump(), b"")
        self.assertEqual(log.find("note"), [])
        self.assertEqual(log.append("note", "y"), 0)

    def test_invalid_utf8_raises(self):
        log = SessionLog()
        log.append("note", "safe")
        with self.assertRaises(UnicodeDecodeError):
            log.load(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            log.load(b"0\tnote\thi\xff")


if __name__ == "__main__":
    unittest.main()
