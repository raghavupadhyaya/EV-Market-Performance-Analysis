from flask import Flask, render_template

app = Flask(__name__)

WORKBOOK = "EVMarketPerformanceInsights_17959537236920"
VIEWS = {
    "dashboard": {
        "title": "EV Market Performance & Insights",
        "description": "Nine interactive visualisations covering market strategy, manufacturers and battery technology.",
        "sheet": "EVMarketPerformanceInsights",
        "height": 1350,
    },
    "story": {
        "title": "EV Market Analysis Story",
        "description": "Explore the ten story points, from market overview to battery efficiency and adoption.",
        "sheet": "EVMarketAnalysisStory",
        "height": 1500,
    },
}

@app.route("/")
@app.route("/dashboard")
def dashboard():
    return show_view("dashboard")

@app.route("/story")
def story():
    return show_view("story")

def show_view(key):
    view = VIEWS[key]
    embed_url = f"https://public.tableau.com/views/{WORKBOOK}/{view['sheet']}"
    public_url = f"https://public.tableau.com/app/profile/raghav.upadhyaya/viz/{WORKBOOK}/{view['sheet']}"
    return render_template("index.html", view=view, active=key,
                           embed_url=embed_url, public_url=public_url)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
