# ai-data-visualizer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Turns numbers into beautiful terminal charts — no external libraries needed. Supports bar charts, line charts and histograms with automatic scaling, summary statistics, and CSV file input.

## Features

- Bar, line and histogram charts rendered in the terminal
- Automatic scaling to fit any data range
- Summary statistics: count, min, max, mean, median, standard deviation
- Chart any numeric CSV column with labels from the first column
- Quick charts from `--values 10,25,8,40`
- Built-in `--demo` with sample sales and score data
- No external libraries required

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/ai-data-visualizer.git
cd ai-data-visualizer
python ai_data_visualizer.py --demo
python ai_data_visualizer.py --values 10,25,8,40,17
python ai_data_visualizer.py data.csv --column Sales --type line
```

## Example output

```
Monthly Sales (bar)
----------------------------------------
Jan | ██████████████████ 42
Feb | ████████████████████████████ 65
Mar | ████████████████ 38
Apr | ███████████████████████████████████ 80
May | █████████████████████████ 57
Jun | ████████████████████████████████████████ 92
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
