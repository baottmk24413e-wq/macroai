from fastapi import FastAPI
app = FastAPI(title="MacroAI API")

@app.get("/forecast/gdp")
def gdp():
    return {"forecast": 6.9}

@app.get("/forecast/cpi")
def cpi():
    return {"forecast": 3.4}

@app.get("/forecast/vnindex")
def vnindex():
    return {"forecast": 1485}