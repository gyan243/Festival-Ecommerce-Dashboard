from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    data = pd.read_csv("dataset.csv")

    data["Conversion_Rate"] = round((data["Orders"] / data["Traffic"]) * 100, 2)
    data["ROI"] = round(((data["Sales"] - data["Ad_Spend"]) / data["Ad_Spend"]) * 100, 2)

    festival_summary = data.groupby("Festival").agg({
        "Traffic": "sum",
        "Orders": "sum",
        "Sales": "sum",
        "Discount": "mean",
        "Ad_Spend": "sum",
        "Conversion_Rate": "mean",
        "ROI": "mean"
    }).reset_index()

    category_summary = data.groupby("Category")["Sales"].sum().reset_index()

    total_sales = int(data["Sales"].sum())
    total_traffic = int(data["Traffic"].sum())
    total_orders = int(data["Orders"].sum())
    avg_discount = round(data["Discount"].mean(), 2)
    avg_conversion = round(data["Conversion_Rate"].mean(), 2)
    avg_roi = round(data["ROI"].mean(), 2)

    best_festival = festival_summary.loc[festival_summary["Sales"].idxmax(), "Festival"]
    best_category = category_summary.loc[category_summary["Sales"].idxmax(), "Category"]

    return render_template(
        "index.html",
        total_sales=total_sales,
        total_traffic=total_traffic,
        total_orders=total_orders,
        avg_discount=avg_discount,
        avg_conversion=avg_conversion,
        avg_roi=avg_roi,
        best_festival=best_festival,
        best_category=best_category,

        festivals=festival_summary["Festival"].tolist(),
        sales=festival_summary["Sales"].tolist(),
        traffic=festival_summary["Traffic"].tolist(),
        orders=festival_summary["Orders"].tolist(),
        discounts=festival_summary["Discount"].round(2).tolist(),
        conversions=festival_summary["Conversion_Rate"].round(2).tolist(),
        roi=festival_summary["ROI"].round(2).tolist(),

        categories=category_summary["Category"].tolist(),
        category_sales=category_summary["Sales"].tolist(),

        table_data=data.to_dict(orient="records")
    )

if __name__ == "__main__":
    app.run(debug=True)