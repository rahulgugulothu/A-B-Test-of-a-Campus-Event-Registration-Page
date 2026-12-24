# Week 4: A/B test of a campus event registration page

## Run
Requires Python 3.8+ and no external packages. From this folder:

    python3 analysis.py

To regenerate the data first: `python3 make_data.py`

## Files
- `analysis_plan.md`: decisions made before calculating results
- `experiment.csv`: 400 synthetic visitor rows
- `make_data.py`: creates the CSV
- `analysis.py`: validation and analysis
- `output_log.txt`: recorded output
- `report.md`: findings

## Observations
- B is 9.0 points higher than A (30.0% relative).
- p = 0.0583, so this is not significant at 0.05.
- About 437 visitors per group would be needed for 80% power at this effect size.

## Limitations
- The completion counts were chosen by hand, so the results say nothing about real students.
- There is no real random assignment or visitor tracking.
- The z-test and interval are large-sample approximations.
- Only completion rate is measured, not registration accuracy or time taken.
