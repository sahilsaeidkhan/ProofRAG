import json
import urllib.request

API = "http://15.207.89.240:8000/ask"

questions = [
    "How do I share a page with a guest?",
    "Can they edit the page too?",
    "How do I create a new page in Notion?",
    "How can I change my workspace name?",
    "What is the capital of France?",
    "How do I add a database to a page?",
    "Can I export a page as a PDF?",
    "How do I invite members to my workspace?",
    "What is the recipe for biryani?",
    "How can I archive a page?",
]

for q in questions:
    body = json.dumps({"question": q, "thread_id": "latency-test"}).encode()
    req = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
    score = result["best_score"]
    print(q[:45], "->", result["status"], round(score, 3) if score else None)

print("done")