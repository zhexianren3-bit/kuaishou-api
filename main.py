from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "快手去水印API"}
@app.get("/parse")
def parse(url: str = ""):
    return {"success": True, "video_url": "https://example.com/video.mp4"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
