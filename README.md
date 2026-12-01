# Electric Vehicle Market Performance & Insights (2018–2026)

**Data Analytics with Tableau | Solo Capstone Project**

This project analyses the supplied electric vehicle dataset to support market strategy, manufacturer benchmarking, and battery technology research. Nine Tableau visualisations are organised into an interactive dashboard and a ten-point Tableau Story.

## Live project

- [Live EV Analytics Website (GitHub Pages)](https://raghavupadhyaya.github.io/EV-Market-Performance-Analysis/)
- [Tableau Public Dashboard](https://public.tableau.com/app/profile/raghav.upadhyaya/viz/EVMarketPerformanceInsights_17959537236920/EVMarketPerformanceInsights)
- [Tableau Public Story](https://public.tableau.com/app/profile/raghav.upadhyaya/viz/EVMarketPerformanceInsights_17959537236920/EVMarketAnalysisStory?publish=yes)
- [Demonstration video (Google Drive)](https://drive.google.com/file/d/1m7cgTSeGcCIXNEwb5WxyLYjKt43aIGl7/view?usp=sharing)

## Business scenarios and visualisations

| Scenario | Visualisation | Purpose |
| --- | --- | --- |
| Market strategy | Vehicle Segment Market Share | Compare sales contributions by segment |
| Market strategy | Annual Sales and Segment Growth | Compare model-year sales and year-over-year changes |
| Market strategy | Regional Market Penetration | Compare segment sales across regions |
| Competitive intelligence | Top 10 Manufacturers by Annual Sales | Benchmark manufacturer sales trends |
| Competitive intelligence | Geographical Manufacturing Footprint | Compare sales associated with manufacturing countries |
| Competitive intelligence | Manufacturer Customer Satisfaction | Benchmark the displayed customer satisfaction index |
| Battery technology | Battery Chemistry Performance | Compare average battery capacity and driving range |
| Battery technology | Battery Technology Adoption Trends | Compare sales associated with battery types over time |
| Battery technology | Battery Efficiency vs Customer Adoption | Examine energy consumption and sales associations |

## Key findings

- SUVs account for 31.77% of recorded sales, followed by sedans (17.75%) and two-wheelers (11.01%).
- CurrentMobility leads the displayed customer satisfaction ranking with an index of approximately 82.72.
- LFP and NMC represent substantial shares of sales associated with battery technologies.
- Lower energy consumption per kilometre is associated with higher sales in the grouped data; this does not establish causation.

## Methodology

The Tableau workflow connects the supplied CSV, aggregates recorded annual sales, calculates segment shares and year-over-year growth, compares average battery metrics, and presents the results through bar charts, line charts, heatmaps, area charts and scatter plots.

## Submission documents

The project documentation covers eight phases: ideation, requirement analysis, project design, project planning, development, performance testing, documentation and demonstration. The editable Word and PDF files, dataset, Tableau workbook and demonstration MP4 are intended as repository deliverables.

## Public web integration (GitHub Pages)

The [public website](https://raghavupadhyaya.github.io/EV-Market-Performance-Analysis/) hosts a static HTML version of the dashboard and Story interface, using the same published Tableau views and author watermark. It requires no local Python installation; Tableau Public supplies the interactive visualisations. The original Flask application is retained for local demonstration.

## Flask web integration

The local Flask application embeds the published Tableau Dashboard and Story on separate pages using Tableau Embedding API v3. It requires internet access to Tableau Public. From the repository root, run:

```bash
python -m pip install -r requirements.txt
python -m unittest test_app
python app.py
```

Open `http://127.0.0.1:5000/` and select Dashboard or Story. Direct Tableau Public links are provided as a fallback. The included tests check route responses and embed markup; loading and interacting with the external Tableau views requires a browser. The Flask application was tested locally on 30 November 2026 using Flask 3.1.3: both published views rendered in Chrome, and selecting Segment Market Leaders changed the embedded Story scene. The application is not publicly deployed. The automated test result and measured load times were not independently recorded.

## Supplied reference code

The [reference folder](reference/) contains the original SQL example, HTML prototype and Flask/pandas dependency list. These are supplementary materials, not executed or deployed components of the Tableau submission. The HTML has illustrative values and a sample Superstore embed; use the live Tableau links above for actual project results.

## Limitations

Findings describe the supplied dataset, not verified real-world EV market totals. Model year is not necessarily the year in which sales occurred. Manufacturing-country sales are a proxy for manufacturing footprint rather than measured factory output. The 6 min 10 sec demonstration combines AI-narrated Tableau screenshots with a live screen-recorded walkthrough of the locally running Flask dashboard and interactive Story. The Flask application is not publicly hosted. The interactive dashboard and Story are available through the links above.

