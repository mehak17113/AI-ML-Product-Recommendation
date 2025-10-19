# FastAPI main entry point

from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def root():
    return {'message': 'FastAPI backend running successfully!'}
