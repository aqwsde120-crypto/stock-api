from fastapi import FastAPI
import requests
import yfinance as yf

app = FastAPI()

# 🔥 루트 (이거 반드시 있어야 함)
@app.get("/")
def root():
    return {"status": "ok"}

# 한국 주식
@app.get("/kr/{code}")
def get_kr_stock(code: str):
    try:
        url = f"https://fchart.stock.naver.com/sise.nhn?symbol={code}&timeframe=day&count=180&requestType=0"
        headers = {"User-Agent": "Mozilla/5.0"}

        res = requests.get(url, headers=headers)

        rows = []
        for line in res.text.split("\n"):
            p = line.split("|")
            if len(p) > 5:
                rows.append({"date": p[0], "close": float(p[4])})

        return {"success": True, "data": rows}

    except:
        return {"success": False}

# 미국 주식
@app.get("/us/{ticker}")
def get_us_stock(ticker: str):
    try:
        df = yf.download(ticker, period="6mo", interval="1d", progress=False)

        data = [
            {"date": str(d.date()), "close": float(c)}
            for d, c in zip(df.index, df["Close"])
        ]

        return {"success": True, "data": data}

    except:
        return {"success": False}
