from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/")
async def root(request: Request):
    # 🟡 Directly accessing from the request which is attached by the middleware
    return {"hello": "Python", "request_id": request.state.request_id}
