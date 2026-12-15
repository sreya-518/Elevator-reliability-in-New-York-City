# 97% available. But accessible?

Sreya Karuturi and Bandavya Devireddy · EDAV Group 15

Open **index.html** in a browser. All charts, styles, map imagery and interaction code are embedded. Keep analysis.ipynb and README.md beside it for the download links.

When a station’s only step-free path is closed, a short repair might change one trip. A months-long rebuild can force a different daily route. We ask how the choice of hours changes the picture of elevator performance.

## Findings

1. For 343 elevators with 48 months each, availability calculated from MTA total hours rose from 95.26% to 97.40% between 2022 and 2025. Counting all calendar hours gives 92.19% to 89.04%. Counting half the excluded hours gives 93.70% to 93.03%.
2. Across all observed elevators in 2025, the Bronx had the highest excluded share (16.18%). Staten Island has no records in this sample. The borough map uses NYC Open Data polygons joined by borough name.
3. Five station complexes contributed 43.9% of all excluded hours in 2025. The explorer covers the five with both printed shares and omission results. The omission estimates measure change for the remaining fixed panel, not performance at the selected station.

The calendar change stayed negative in 108 of 108 single-complex omissions. Removing one complex at a time tests individual influence. Resampling whole complexes allows several affected stations to change weight together. Its 95% interval for the calendar change spans −8.05 to +1.18 percentage points, including zero. The elevator-level interval is −5.88 to −0.53. Avoid claiming a definitive systemwide decline. The MTA-hours change was +2.14 points, with a complex-level interval of +1.34 to +3.06.

## Sources and scope

- [MTA availability, New York State Open Data](https://data.ny.gov/d/rc78-7x78) provides monthly 24-hour equipment fields. Available hours are pooled and divided by total hours or by calendar hours. Excluded hours are the difference between the denominators.
- [Borough Boundaries, NYC Open Data](https://data.cityofnewyork.us/d/gthc-hcne) provides the map geometry. The site reuses the map portion of the executed Step 7 figure with interactive bars drawn from its table.
- MTA posts for [3 Av–149 St](https://www.flickr.com/photos/mtaphotos/54490025540/) and [Euclid Av](https://www.flickr.com/photos/mtaphotos/54626243006/) follow the respective runs of heavily excluded months. [161 St–Yankee Stadium](https://www.flickr.com/photos/mtaphotos/55184499739/) documents three B/D elevators in April 2026. EL132 still crossed the threshold through September. Exact individual closure dates and causes remain unverified.

A heavily excluded month has more than 50% of calendar hours outside MTA totals. Monthly equipment records cannot identify journey outcomes, alternate routes or precise downtime. We recommend showing calendar coverage and planned detours alongside operational performance.

## Rebuild the site

Use Python 3.10 or later. No packages are required for the web build. From the extracted directory run

```sh
python build.py
python test.py
python -m http.server 8000 --bind 127.0.0.1
```

Open [the site](http://127.0.0.1:8000/) and [the generated browser checks](http://127.0.0.1:8000/check.html). Expect PASS above each frame at 1440, 390 and 320 CSS pixels. Checks cover the chart series, all selections, numeric feedback, image loading, anchors and horizontal overflow. Use Tab and Enter to inspect controls. Stop the server with Ctrl+C. Leave check.html out of publication.

Edit story.html, then rebuild index.html. The builder reads the saved notebook outputs for annual values, boroughs, the map, station shares and omissions. It checks selected headline results. Text, intervals, station IDs and the map crop are specific to this snapshot. Review them if updating the analysis or changing output format. Do not open story.html as the finished site.

## Reproduce the analysis

1. Keep the supplied analysis.ipynb as the executed reference. Work in a fresh directory on a copy. Install the notebook environment with `python -m pip install -r requirements.txt`, then run `jupyter lab`. Alternatively use Google Colab.
2. Export the state dataset as a CSV with original display headers and MM/DD/YYYY dates. Put exactly one file matching MTA*Elevator*.csv in the working directory. Step 7 fetches the city boundaries, or save [the GeoJSON](https://data.cityofnewyork.us/resource/gthc-hcne.geojson) as boroughs.geojson there.
3. Restart the kernel and run all cells in order. Save with outputs. The original CSV held 85,171 rows through November 2026. The analysis caps history at October 2026. Check for 46,400 elevator rows, 420 elevators and 16,464 fixed-panel rows. The notebook writes intermediate CSV and PNG files, including boroughs_2025.csv and omit_one_complex.csv.
4. Compare the printed estimates against the findings above. The raw exports and original package versions were not attached. Live data revisions or different library versions can affect results. The saved notebook is sufficient to rebuild the published snapshot without a download.

## Publish with GitHub Pages

1. Extract the ZIP. In the [project repository](https://github.com/sreya-518/Elevator-reliability-in-New-York-City), commit the extracted files at the root of main, including index.html, analysis.ipynb and README.md. Preserve the prior notebook as a historical version. The included .nojekyll file permits static hosting.
2. Under Settings → Pages → Build and deployment select Deploy from a branch, main, / (root), then Save. See [GitHub’s guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
3. After the Pages deployment succeeds, open the URL shown in Settings in a signed-out browser. Check the map, chart toggle, station controls and both local downloads. Use the live URL in the [Gallery form](https://www.nyc.gov/opendata/get-started/gallery/submit-a-project), listing Borough Boundaries as the NYC dataset and MTA availability as the state source.

## AI use

ChatGPT assisted with notebook extensions, source checks, interpretation, copy, site code and testing. The estimates come from the executed notebook. No unobserved station values were imputed. The team should review the assumptions and disclosure before submission.
