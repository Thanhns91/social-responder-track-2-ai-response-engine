import unittest
from solution import Engine

class RetrievalTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model=Engine()

    def query(self,day,question,history="",film="FILM001",topic="release_schedule"):
        return self.model.process(dict(message_id="new",created_at=day,content=question,conversation_history=history,film_id=film,topic=topic))

    def test_version_switch(self):
        before=self.query("2026-10-06 17:59:59","Lịch tập 3?")
        after=self.query("2026-10-06 18:00:00","Lịch tập 3?")
        self.assertEqual(before["source_id"],"SCH0003")
        self.assertEqual(after["source_id"],"SCH0004")
        self.assertIn("2026-10-10",after["ai_response"])

    def test_followup(self):
        r=self.query("2026-10-07 09:00:00","Tập đó mấy giờ?","Hỏi về Frost & Glow tập 3","")
        self.assertEqual(r["source_id"],"SCH0004")

    def test_missing(self):
        self.assertEqual(self.query("2026-09-01 00:00:00","Lịch tập 3?")["suggested_action"],"ASK_CLARIFICATION")

