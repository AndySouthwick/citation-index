from fastapi import FastAPI, HTTPException, Query
from .db import get_conn

app = FastAPI(title="Scripture Citation Explorer")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/v1/verse/{ref}/citations")
def get_citations_for_ref(ref: str, limit: int = 25, offset: int = 0):
    ref_norm = ref.strip()
    with get_conn() as conn:
        row = conn.execute("SELECT id FROM scriptures WHERE ref = ?", (ref_norm,)).fetchone()
        if not row:
            return {"ref": ref_norm, "results": []}
        scripture_id = row["id"]
        rows = conn.execute(
            '''SELECT c.id as citation_id, s.ref, t.title, t.speaker, t.session, t.year, t.url, c.snippet
               FROM citations c
               JOIN talks t ON t.id = c.talk_id
               JOIN scriptures s ON s.id = c.scripture_id
               WHERE c.scripture_id = ?
               ORDER BY t.year DESC
               LIMIT ? OFFSET ?''',
            (scripture_id, limit, offset)
        ).fetchall()
        return {"ref": ref_norm, "count": len(rows), "results": [dict(r) for r in rows]}

@app.get("/v1/talks/{talk_id}")
def get_talk(talk_id: int):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM talks WHERE id = ?", (talk_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Talk not found")
        return dict(row)

@app.get("/v1/search")
def search(q: str = Query(..., min_length=2), limit: int = 25, offset: int = 0):
    pattern = f"%{q}%"
    with get_conn() as conn:
        rows = conn.execute(
            '''SELECT t.title, t.speaker, t.year, c.snippet, s.ref
               FROM citations c
               JOIN talks t ON t.id = c.talk_id
               JOIN scriptures s ON s.id = c.scripture_id
               WHERE t.title LIKE ? OR t.speaker LIKE ? OR c.snippet LIKE ? OR s.ref LIKE ?
               ORDER BY t.year DESC
               LIMIT ? OFFSET ?''',
            (pattern, pattern, pattern, pattern, limit, offset)
        ).fetchall()
        return {"query": q, "count": len(rows), "results": [dict(r) for r in rows]}

@app.get("/v1/stats/scripture/{ref}")
def scripture_stats(ref: str):
    ref_norm = ref.strip()
    with get_conn() as conn:
        srow = conn.execute("SELECT id FROM scriptures WHERE ref = ?", (ref_norm,)).fetchone()
        if not srow:
            return {"ref": ref_norm, "total_citations": 0}
        scripture_id = srow["id"]
        total = conn.execute("SELECT COUNT(*) as c FROM citations WHERE scripture_id=?", (scripture_id,)).fetchone()["c"]
        years = conn.execute("SELECT MIN(t.year) as first, MAX(t.year) as last FROM citations c JOIN talks t ON t.id=c.talk_id WHERE c.scripture_id=?", (scripture_id,)).fetchone()
        return {"ref": ref_norm, "total_citations": total, "first_cited": years["first"], "most_recent": years["last"]}
