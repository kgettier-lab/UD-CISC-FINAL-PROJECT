# Workout Log

A Drafter website for logging workouts by day and week. It shows weekly
stats with bar graphs, a calendar of workout days, a history of past weeks,
and exercise guides for each type of workout.

- **Live site:** https://kgettier-lab.github.io/UD-CISC-FINAL-PROJECT/
- **Video walkthrough:** PASTE VIDEO LINK HERE

## Files

| File | What it is |
|---|---|
| `main.py` | The website code and its unit tests |
| `CS1 Final Project 1_ Design.docx` | Planning / design document |
| `CS1 Final Project 3_ Feedback.docx` | User testing document |
| `llm_conversation.md` | The full conversation with the AI used on this project |
| `gym.png`, `log.png`, `add.png` | Page backgrounds (Home, Workout Log, Add Workout) |
| `run.svg`, `lift.svg`, `bike.svg`, `swim.svg`, `yoga.svg`, `other.svg` | Exercise guide pictures |

## How the site meets the requirements

| Requirement | Where |
|---|---|
| 7+ routes | 12 routes: `index`, `view_workouts`, `add_workout_form`, `save_workout`, `view_stats`, `view_calendar`, `view_history`, `start_new_week`, `view_guides`, `view_guide`, `settings_form`, `save_settings` |
| 5+ pages | Home, Workout Log, Add Workout, Stats, Calendar, Past Weeks, Exercise Guides, a guide page per workout type, Settings |
| State with 4+ fields, all changed in a route | `username` and `weekly_goal_minutes` (`save_settings`), `workouts` (`save_workout`), `message` (save routes), `week` (`start_new_week`) |
| List of a second dataclass | `workouts: list[Workout]` |
| 3+ input fields | SelectBox `kind`, SelectBox `day`, TextBox `minutes`, TextBox `username`, TextBox `goal` |
| 3+ meaningful if statements | Checking minutes and goal input, blank name, goal reached, days with workouts, comparing weeks, unknown guide type |
| Loop over an attribute of the list | `total_minutes`, `minutes_for_kind` and `minutes_on_day` loop over each workout's `minutes`, `kind` and `day` |
| No global variables | Only constants in all caps |
| Advanced techniques documented | Commented in `main.py` (`Div` and CSS styles, `Argument`, `isdigit`, string repetition, `type`, `add_website_file`) |
