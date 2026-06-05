from prophet import Prophet
import pandas as pd

class GDPForecaster:
    def train(self, df):
        train = pd.DataFrame({"ds": df["date"], "y": df["gdp"]})
        self.model = Prophet(yearly_seasonality=True)
        self.model.fit(train)

    def forecast(self, periods=4):
        future = self.model.make_future_dataframe(periods=periods, freq="Q")
        return self.model.predict(future)