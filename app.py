from fastapi import FastAPI
app=FastAPI(title='NightSkyEngine')
@app.get('/api/health')
def h(): return {'status':'ok','node':'NightSkyEngine'}
