"""Harmattan HR Document Template Tracker. Synthetic learning project, no real employee data."""

TYPES={"contract","amendment","certificate","internship_agreement","departure"}
def register(doc_type, employee, due_day, version="v1"):
    if doc_type not in TYPES: raise ValueError("unknown document type")
    return {"type":doc_type,"employee":employee,"due_day":due_day,"version":version,"status":"draft"}
def advance(doc, status):
    order=["draft","review","signed","filed"]
    if order.index(status)!=order.index(doc["status"])+1: raise ValueError("invalid transition")
    doc["status"]=status; return doc
def due_soon(docs, today, window=7):
    return [d for d in docs if d["status"]!="filed" and today<=d["due_day"]<=today+window]

if __name__=="__main__":
    docs=[register("contract","Synthetic A",12),register("internship_agreement","Synthetic B",20)]
    print(due_soon(docs,10))
