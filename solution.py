"""Truy xuất dữ liệu LumaPlay theo thời điểm, rồi sinh trả lời từ nguồn."""
import re
import unicodedata
from datetime import datetime
from runner import main, table


def norm(s):
    return " ".join("".join(c for c in unicodedata.normalize("NFD",s.lower().replace("đ","d")) if not unicodedata.combining(c)).split())


def valid(r,t):
    return r["valid_from"] <= t and (not r["valid_to"] or t < r["valid_to"])


class Engine:
    input_table = "Social_Events"

    def __init__(self):
        self.knowledge = {r["source_id"]:r for r in table("Knowledge")}
        self.films = {r["film_id"]:r for r in table("Films")}
        self.names = sorted(((norm(r["title"]),f) for f,r in self.films.items()),key=lambda x:-len(x[0]))
        self.episodes = {(r["film_id"],int(float(r["episode_number"]))):r["episode_id"] for r in table("Episodes")}
        self.schedule = table("Schedule_History")
        self.qa = {norm(r["Câu hỏi"]).strip("?"):r for r in table("QA") if r["Câu hỏi"]}

    def process(self,e):
        if e.get("pipeline_stage","ANALYZED_ONLY")!="ANALYZED_ONLY":
            raise ValueError("Cần sự kiện ANALYZED_ONLY")
        t = datetime.fromisoformat(e["created_at"]).strftime("%Y-%m-%d %H:%M:%S")
        q = norm(e["content"])
        history = norm(e.get("conversation_history") or "")
        topic = e.get("topic","")
        film = e.get("film_id") or ""
        for text in (q,history):
            hits = {f for name,f in self.names if name in text}
            if len(hits)==1 and (text==q or not film):
                film = hits.pop()
                break
            if len(hits)>1 and text==q:
                film = ""
                break
        def output(answer,sources=(),action="REPLY",conf=.94):
            return {"message_id":e["message_id"],"ai_response":answer,"source_id":next(iter(sources),None),"sources":list(sources),"response_confidence":conf,"suggested_action":action}
        def ask(s="Bạn cho biết thêm tên phim, tập hoặc gói dịch vụ cần hỏi nhé."):
            return output(s,(),"ASK_CLARIFICATION",.3)
        def kb(key,action="REPLY"):
            r = self.knowledge.get(key)
            if not r or not valid(r,t) or (r["film_id"] and r["film_id"]!=film):
                return ask()
            return output(r["content"],[key],action)
        if topic in ("spam","other") and (topic=="spam" or not history):
            return output("",(),"IGNORE",.95) if topic=="spam" else ask()
        if topic in ("security","legal","refund","complaint","payment"):
            return kb({"security":"KB0016","legal":"KB0023","refund":"KB0012","complaint":"KB0017","payment":"KB0010" if any(s in q for s in ("tru","kich hoat","hai lan")) else "KB0009"}[topic],"HUMAN_REVIEW")
        eps = re.search(r"\btap\s*(\d+)",q)
        if not eps:
            eps = re.search(r"\btap\s*(\d+)",history)
        if topic in ("release_schedule","episode_availability") or eps and any(w in q for w in ("tap do","may gio","khi nao","lich")):
            if not film or not eps:
                return ask("Bạn cho mình tên phim và số tập để kiểm tra lịch phát nhé.")
            ep = self.episodes.get((film,int(eps[1])))
            rows = [r for r in self.schedule if r["episode_id"]==ep and valid(r,t) and r["announced_at"]<=t]
            if not rows:
                return ask("Mình chưa tìm thấy lịch công bố còn hiệu lực cho tập này. Bạn muốn chuyển hỗ trợ kiểm tra thêm không?")
            r=max(rows,key=lambda x:x["valid_from"])
            return output(f'{self.films[film]["title"]}, tập {eps[1]} có lịch phát lúc {r["scheduled_release_at"]} (GMT+7).',[r["schedule_id"]])
        if "v502" in q or "e103" in q or topic=="technical_issue":
            return kb("KB0025" if "v502" in q else "KB0024" if "e103" in q else "KB0013")
        if topic=="promotion" or "thu20" in q:
            return kb("KB0008" if t>="2026-10-01" else "KB0007")
        if topic in ("subscription","pricing") or "goi" in q:
            if "gia han" in q and ("huy" in q or "tat" in q):
                return kb("KB0011")
            plan = re.search(r"\b(free|cine|plus|premium)\b",q) or re.search(r"\b(free|cine|plus|premium)\b",history)
            if plan:
                return kb(dict(free="KB0002",cine="KB0003",plus="KB0004",premium="KB0005")[plan[1]])
            if topic=="pricing" or not film:
                return ask("Bạn muốn hỏi giá hoặc quyền lợi của gói nào?")
        exact=self.qa.get(q.strip("?"))
        if exact and not film and topic=="general_question" and not any(w in q for w in ("gia","lich","uu dai","khuyen mai")):
            return output(exact["Trả lời"],["QA:"+exact["STT"]])
        if film in self.films and (topic=="subscription" or any(w in q for w in ("thoi luong","bao nhieu phut","dai bao lau","the loai","noi dung phim"))):
            info = next((r for r in self.knowledge.values() if r["film_id"]==film and r["topic"]=="film_information" and valid(r,t)),None)
            if info:
                if any(w in q for w in ("thoi luong","phut","dai bao lau")) and "phút" not in info["content"]:
                    r=self.films[film]
                    if r["runtime_minutes"]:
                        return output(f'{r["title"]} có thời lượng {int(float(r["runtime_minutes"]))} phút.',[film])
                    return ask("Bạn muốn biết thời lượng của tập nào?")
                return kb(info["source_id"])
        return ask()


if __name__=="__main__":
    main(Engine())

