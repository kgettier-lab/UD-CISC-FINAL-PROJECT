"""
Workout Log - CS1 Final Project

A website where users log their workouts by day and week, see detailed
stats with bar graphs, check a weekly calendar, compare past weeks, and
read exercise guides for each type of workout.
"""
from dataclasses import dataclass
from drafter import *
from bakery import assert_equal

WORKOUT_KINDS = ["Run", "Lift", "Bike", "Swim", "Yoga", "Other"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
        "Sunday"]
MINUTES_PER_MARK = 10   # each "#" in a bar graph stands for 10 minutes
PROGRESS_BAR_LENGTH = 20


@dataclass
class Workout:
    """
    One logged workout.

    kind: the type of workout (one of WORKOUT_KINDS)
    minutes: how long the workout lasted
    day: the day of the week it happened (one of DAYS)
    week: which week number it was logged in
    """
    kind: str
    minutes: int
    day: str
    week: int


@dataclass
class State:
    """
    username: the user's name
    workouts: every workout the user has logged, from every week
    weekly_goal_minutes: the user's weekly exercise goal
    message: feedback or error text shown to the user
    week: the current week number (starts at 1)
    """
    username: str
    workouts: list[Workout]
    weekly_goal_minutes: int
    message: str
    week: int


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def is_positive_number(text: str) -> bool:
    """Returns True if the text is a whole number greater than zero."""
    # Advanced technique: text.isdigit() is True only when every character
    # is 0-9, so int(text) is only called on text that can become an int.
    return text.isdigit() and int(text) > 0


def workouts_in_week(workouts: list[Workout], week: int) -> list[Workout]:
    """Returns only the workouts that were logged in the given week."""
    result = []
    for workout in workouts:
        if workout.week == week:
            result.append(workout)
    return result


def total_minutes(workouts: list[Workout]) -> int:
    """Adds up the minutes of every workout in the list."""
    total = 0
    for workout in workouts:
        total = total + workout.minutes
    return total


def week_total(workouts: list[Workout], week: int) -> int:
    """Adds up the minutes of every workout logged in the given week."""
    return total_minutes(workouts_in_week(workouts, week))


def minutes_for_kind(workouts: list[Workout], kind: str) -> int:
    """Adds up the minutes of every workout of the given kind."""
    total = 0
    for workout in workouts:
        if workout.kind == kind:
            total = total + workout.minutes
    return total


def count_for_kind(workouts: list[Workout], kind: str) -> int:
    """Counts how many workouts are of the given kind."""
    count = 0
    for workout in workouts:
        if workout.kind == kind:
            count = count + 1
    return count


def minutes_on_day(workouts: list[Workout], day: str) -> int:
    """Adds up the minutes of every workout done on the given day."""
    total = 0
    for workout in workouts:
        if workout.day == day:
            total = total + workout.minutes
    return total


def most_common_kind(workouts: list[Workout]) -> str:
    """Returns the workout kind done the most times, or "None yet"."""
    best_kind = "None yet"
    best_count = 0
    for kind in WORKOUT_KINDS:
        count = count_for_kind(workouts, kind)
        if count > best_count:
            best_count = count
            best_kind = kind
    return best_kind


def bar(minutes: int) -> str:
    """Makes a text bar graph with one "#" for every 10 minutes."""
    # Advanced technique: multiplying a string by a number repeats it,
    # so "#" * 3 is "###".
    return "#" * (minutes // MINUTES_PER_MARK)


def progress_bar(total: int, goal: int) -> str:
    """Makes a progress bar like "[######--------------] 30%"."""
    filled = total * PROGRESS_BAR_LENGTH // goal
    if filled > PROGRESS_BAR_LENGTH:
        filled = PROGRESS_BAR_LENGTH
    empty = PROGRESS_BAR_LENGTH - filled
    percent = total * 100 // goal
    return "[" + "#" * filled + "-" * empty + "] " + str(percent) + "%"


def progress_advice(total: int, goal: int) -> str:
    """Gives advice based on how close the user is to their goal."""
    if total >= goal:
        return ("Goal reached! Try raising your goal by 10% next week "
                "to keep improving.")
    left = goal - total
    workouts_needed = (left + 29) // 30
    return (str(left) + " minutes left. Try " + str(workouts_needed)
            + " more 30-minute workout(s) to reach your goal.")


def week_comparison(this_week: int, last_week: int) -> str:
    """Compares this week's minutes to last week's minutes."""
    if this_week > last_week:
        return (str(this_week - last_week)
                + " more minutes than last week. Nice improvement!")
    elif this_week < last_week:
        return (str(last_week - this_week)
                + " fewer minutes than last week. Keep pushing!")
    else:
        return "Same minutes as last week."


def exercise_tips(kind: str) -> list[str]:
    """Returns exercises and tips for the given workout kind."""
    if kind == "Run":
        return ["Easy jog: 20-30 minutes at a pace where you can talk.",
                "Intervals: 1 minute fast, 2 minutes slow, repeat 6 times.",
                "Tip: land under your hips and keep your shoulders relaxed."]
    elif kind == "Lift":
        return ["Squats: 3 sets of 10, keep your chest up and knees out.",
                "Push-ups: 3 sets of as many as you can with good form.",
                "Tip: rest 60-90 seconds between sets and add weight slowly."]
    elif kind == "Bike":
        return ["Steady ride: 30-45 minutes at a comfortable effort.",
                "Hill repeats: climb hard for 2 minutes, recover going down.",
                "Tip: set the seat so your knee bends slightly at the bottom."]
    elif kind == "Swim":
        return ["Freestyle: 4 x 50 meters with 30 seconds rest.",
                "Kick sets: 4 x 25 meters holding a kickboard.",
                "Tip: breathe out underwater so you can breathe in quickly."]
    elif kind == "Yoga":
        return ["Sun salutations: 5 rounds to warm up the whole body.",
                "Downward dog, warrior II, and child's pose: hold 30 seconds.",
                "Tip: breathe slowly and never push into pain."]
    else:
        return ["Jumping jacks: 3 sets of 30 seconds.",
                "Plank: 3 holds of 30 seconds with a straight back.",
                "Tip: any movement counts, so walking and sports work too!"]


def background_page(state: State, content: list, image: str) -> Page:
    """
    Builds a page whose content sits on top of a background. If image is
    a file name (like "gym.png") that picture is the background; if image
    is "" the background is plain black. Text is white so it is readable.

    Advanced technique: Div groups the content into one box, and each
    style_ keyword sets a CSS style on that box (for example, style_color
    becomes the CSS "color"). The background is CSS for: a see-through
    black layer on top (so the text is easy to read), then the picture
    centered and stretched to cover the whole box, with black behind it.
    """
    if image == "":
        background = "black"
    else:
        background = ("linear-gradient(rgba(0, 0, 0, 0.55), "
                      "rgba(0, 0, 0, 0.55)), url('" + image
                      + "') center / cover black")
    # Advanced technique: type(item) == str checks whether item is plain
    # text (and not a component like a Button), so only text is wrapped.
    rows = []
    for item in content:
        if type(item) == str:
            if item != "":
                rows.append(Div(item))   # each line of text on its own row
        else:
            rows.append(item)
    return Page(state, [Div(rows,
                            style_background=background,
                            style_min_height="70vh",
                            style_padding="24px",
                            style_border_radius="12px",
                            style_color="white",
                            style_text_shadow="0 2px 6px black")])


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@route
def index(state: State) -> Page:
    """The home page, with instructions and buttons to every other page."""
    state.message = ""
    return background_page(state, [
        Header("Workout Log"),
        "Welcome, " + state.username + "! This is week " + str(state.week)
        + ".",
        "Log your workouts, check your progress, and learn new exercises "
        "using the buttons below.",
        Button("View Log", "view_workouts"),
        Button("Add Workout", "add_workout_form"),
        Button("Stats", "view_stats"),
        Button("Calendar", "view_calendar"),
        Button("Past Weeks", "view_history"),
        Button("Exercise Guides", "view_guides"),
        Button("Settings", "settings_form")], "gym.png")


@route
def view_workouts(state: State) -> Page:
    """Shows every workout logged in the current week."""
    content = [Header("Week " + str(state.week) + " Workouts"),
               state.message,
               "These are the workouts you logged this week."]
    this_week = workouts_in_week(state.workouts, state.week)
    for workout in this_week:
        content.append(workout.day + ": " + workout.kind + " - "
                       + str(workout.minutes) + " min")
    if len(this_week) == 0:
        content.append("No workouts yet this week. "
                       "Click Add Workout to log one.")
    content.append(Button("Add Workout", "add_workout_form"))
    content.append(Button("Home", "index"))
    return background_page(state, content, "log.png")


@route
def add_workout_form(state: State) -> Page:
    """Shows the form for adding a new workout."""
    return background_page(state, [
        Header("Add a Workout"),
        state.message,
        "Pick the type and day, type how many minutes you worked out, "
        "then click Save Workout.",
        "Type:",
        SelectBox("kind", WORKOUT_KINDS),
        "Day:",
        SelectBox("day", DAYS),
        "Minutes:",
        TextBox("minutes"),
        Button("Save Workout", "save_workout"),
        Button("Home", "index")], "add.png")


@route
def save_workout(state: State, kind: str, day: str, minutes: str) -> Page:
    """Adds the workout to the current week if the minutes are valid."""
    if not is_positive_number(minutes):
        state.message = "Minutes must be a whole number greater than 0."
        return add_workout_form(state)
    state.workouts.append(Workout(kind, int(minutes), day, state.week))
    state.message = "Workout added!"
    return view_workouts(state)


@route
def view_stats(state: State) -> Page:
    """Shows detailed stats and bar graphs for the current week."""
    this_week = workouts_in_week(state.workouts, state.week)
    total = total_minutes(this_week)
    content = [
        Header("Week " + str(state.week) + " Stats"),
        "Workouts completed: " + str(len(this_week)),
        "Total minutes: " + str(total),
        "Weekly goal: " + str(state.weekly_goal_minutes) + " minutes",
        progress_bar(total, state.weekly_goal_minutes),
        progress_advice(total, state.weekly_goal_minutes),
        "Most common workout: " + most_common_kind(this_week),
        Header("Minutes by Type", 2),
        "Each # is 10 minutes."]
    for kind in WORKOUT_KINDS:
        minutes = minutes_for_kind(this_week, kind)
        if minutes > 0:
            content.append(kind + ": " + bar(minutes) + " " + str(minutes)
                           + " min in "
                           + str(count_for_kind(this_week, kind))
                           + " workout(s)")
    content.append(Button("Home", "index"))
    return background_page(state, content, "")


@route
def view_calendar(state: State) -> Page:
    """Shows each day of the current week and whether the user worked out."""
    this_week = workouts_in_week(state.workouts, state.week)
    content = [Header("Week " + str(state.week) + " Calendar"),
               "Days you worked out are marked Done."]
    for day in DAYS:
        minutes = minutes_on_day(this_week, day)
        if minutes > 0:
            content.append(day + ": Done (" + str(minutes) + " min)")
        else:
            content.append(day + ": Rest day")
    content.append(Button("Add Workout", "add_workout_form"))
    content.append(Button("Home", "index"))
    return background_page(state, content, "")


@route
def view_history(state: State) -> Page:
    """Shows a bar graph of total minutes for every week so far."""
    content = [Header("Past Weeks"),
               "Each # is 10 minutes. Compare weeks to see if you are "
               "improving."]
    for week in range(1, state.week + 1):
        total = week_total(state.workouts, week)
        line = "Week " + str(week) + ": " + bar(total) + " " + str(total)
        line = line + " min"
        if total >= state.weekly_goal_minutes:
            line = line + " (goal reached)"
        content.append(line)
    if state.week > 1:
        content.append(week_comparison(
            week_total(state.workouts, state.week),
            week_total(state.workouts, state.week - 1)))
    content.append("Finished this week? Click Start New Week.")
    content.append(Button("Start New Week", "start_new_week"))
    content.append(Button("Home", "index"))
    return background_page(state, content, "")


@route
def start_new_week(state: State) -> Page:
    """Moves on to the next week, so new workouts count toward it."""
    state.week = state.week + 1
    state.message = "Started week " + str(state.week) + ". Good luck!"
    return view_workouts(state)


@route
def view_guides(state: State) -> Page:
    """Shows a button for each workout type's exercise guide."""
    content = [Header("Exercise Guides"),
               "Pick a workout type to see exercises and tips."]
    # Advanced technique: Argument("kind", kind) attaches a value to the
    # button, so clicking it calls view_guide(state, kind) with that kind.
    for kind in WORKOUT_KINDS:
        content.append(Button(kind, "view_guide", [Argument("kind", kind)]))
    content.append(Button("Home", "index"))
    return background_page(state, content, "")


@route
def view_guide(state: State, kind: str) -> Page:
    """Shows a picture, exercises, and tips for one workout type.
    An unknown type goes back to the list of guides."""
    if kind not in WORKOUT_KINDS:
        return view_guides(state)
    return background_page(state, [Header(kind + " Guide"),
                                   Image(kind.lower() + ".svg"),
                                   BulletedList(exercise_tips(kind)),
                                   Button("All Guides", "view_guides"),
                                   Button("Home", "index")], "")


@route
def settings_form(state: State) -> Page:
    """Shows the form for changing the user's name and weekly goal."""
    return background_page(state, [
        Header("Settings"),
        state.message,
        "Change your name or weekly goal, then click Save.",
        "Name:",
        TextBox("username", state.username),
        "Weekly goal (minutes):",
        TextBox("goal", str(state.weekly_goal_minutes)),
        Button("Save", "save_settings"),
        Button("Home", "index")], "")


@route
def save_settings(state: State, username: str, goal: str) -> Page:
    """Saves the new name and goal if they are valid; otherwise keeps the
    old values and shows an error message."""
    if username == "":
        state.message = "Please enter a name."
    elif not is_positive_number(goal):
        state.message = "Goal must be a whole number greater than 0."
    else:
        state.username = username
        state.weekly_goal_minutes = int(goal)
        state.message = "Settings saved!"
    return settings_form(state)


# ---------------------------------------------------------------------------
# Unit tests
# ---------------------------------------------------------------------------

def sample_state() -> State:
    """A State in week 2 with workouts from week 1 and week 2 (for tests)."""
    return State("Sam", [Workout("Run", 30, "Monday", 1),
                         Workout("Lift", 50, "Wednesday", 1),
                         Workout("Run", 20, "Monday", 2),
                         Workout("Run", 40, "Tuesday", 2),
                         Workout("Bike", 30, "Friday", 2)],
                 150, "", 2)


# Helper tests
assert_equal(is_positive_number("30"), True)
assert_equal(is_positive_number("abc"), False)
assert_equal(workouts_in_week(sample_state().workouts, 1),
             [Workout("Run", 30, "Monday", 1),
              Workout("Lift", 50, "Wednesday", 1)])
assert_equal(total_minutes(workouts_in_week(sample_state().workouts, 2)), 90)
assert_equal(week_total(sample_state().workouts, 1), 80)
assert_equal(week_total(sample_state().workouts, 5), 0)
assert_equal(minutes_for_kind(sample_state().workouts, "Run"), 90)
assert_equal(count_for_kind(sample_state().workouts, "Run"), 3)
assert_equal(minutes_on_day(sample_state().workouts, "Monday"), 50)
assert_equal(most_common_kind(sample_state().workouts), "Run")
assert_equal(most_common_kind([]), "None yet")
assert_equal(bar(35), "###")
assert_equal(progress_bar(90, 150), "[############--------] 60%")
assert_equal(progress_bar(300, 150), "[####################] 200%")
assert_equal(progress_advice(150, 150),
             "Goal reached! Try raising your goal by 10% next week "
             "to keep improving.")
assert_equal(progress_advice(90, 150),
             "60 minutes left. Try 2 more 30-minute workout(s) to reach "
             "your goal.")
assert_equal(week_comparison(90, 80),
             "10 more minutes than last week. Nice improvement!")
assert_equal(week_comparison(70, 80),
             "10 fewer minutes than last week. Keep pushing!")
assert_equal(week_comparison(80, 80), "Same minutes as last week.")
assert_equal(len(exercise_tips("Swim")), 3)

def box_content(page: Page) -> list:
    """Returns the list of content inside a page's background box (for
    tests), since background_page puts everything inside one Div and
    puts each line of text inside its own Div."""
    items = []
    for item in page.content[0].content[0]:
        if type(item) == Div:
            items.append(item.content[0])
        else:
            items.append(item)
    return items


assert_equal(background_page(sample_state(), ["Hi", "", Button("A", "b")],
                             ""),
             Page(sample_state(), [Div([Div("Hi"), Button("A", "b")],
                                       style_background="black",
                                       style_min_height="70vh",
                                       style_padding="24px",
                                       style_border_radius="12px",
                                       style_color="white",
                                       style_text_shadow="0 2px 6px black")]))
assert_equal(background_page(sample_state(), ["Hi"], "gym.png")
             .content[0].extra_settings["style_background"],
             "linear-gradient(rgba(0, 0, 0, 0.55), rgba(0, 0, 0, 0.55)), "
             "url('gym.png') center / cover black")

# Route tests
assert_equal("Welcome, Sam! This is week 2."
             in box_content(index(sample_state())), True)

assert_equal("Monday: Run - 20 min"
             in box_content(view_workouts(sample_state())), True)
assert_equal("Monday: Run - 30 min"
             in box_content(view_workouts(sample_state())), False)

assert_equal(SelectBox("day", DAYS)
             in box_content(add_workout_form(sample_state())), True)

assert_equal(save_workout(sample_state(), "Yoga", "Sunday", "25")
             .state.workouts[5], Workout("Yoga", 25, "Sunday", 2))
assert_equal(save_workout(sample_state(), "Yoga", "Sunday", "abc")
             .state.message,
             "Minutes must be a whole number greater than 0.")

assert_equal("Total minutes: 90"
             in box_content(view_stats(sample_state())), True)
assert_equal("Most common workout: Run"
             in box_content(view_stats(sample_state())), True)
assert_equal("Run: ###### 60 min in 2 workout(s)"
             in box_content(view_stats(sample_state())), True)

assert_equal("Monday: Done (20 min)"
             in box_content(view_calendar(sample_state())), True)
assert_equal("Sunday: Rest day"
             in box_content(view_calendar(sample_state())), True)

assert_equal("Week 1: ######## 80 min"
             in box_content(view_history(sample_state())), True)
assert_equal("10 more minutes than last week. Nice improvement!"
             in box_content(view_history(sample_state())), True)

assert_equal(start_new_week(sample_state()).state.week, 3)
assert_equal("No workouts yet this week. Click Add Workout to log one."
             in box_content(start_new_week(sample_state())), True)

assert_equal(Button("Swim", "view_guide", [Argument("kind", "Swim")])
             in box_content(view_guides(sample_state())), True)

assert_equal(box_content(view_guide(sample_state(), "Run"))[0],
             Header("Run Guide"))
assert_equal(box_content(view_guide(sample_state(), "Run"))[2],
             BulletedList(exercise_tips("Run")))
assert_equal(box_content(view_guide(sample_state(), "Dance"))[0],
             Header("Exercise Guides"))

assert_equal(TextBox("username", "Sam")
             in box_content(settings_form(sample_state())), True)

assert_equal(save_settings(sample_state(), "Alex", "200").state,
             State("Alex", sample_state().workouts, 200, "Settings saved!",
                   2))
assert_equal(save_settings(sample_state(), "Alex", "lots").state,
             State("Sam", sample_state().workouts, 150,
                   "Goal must be a whole number greater than 0.", 2))
assert_equal(save_settings(sample_state(), "", "200").state,
             State("Sam", sample_state().workouts, 150,
                   "Please enter a name.", 2))

# ---------------------------------------------------------------------------
# Site setup
# ---------------------------------------------------------------------------

# Advanced technique: add_website_file tells Drafter to copy these pictures
# into the website when it is deployed, so they show up on GitHub Pages.
add_website_file("gym.png", "log.png", "add.png", "run.svg", "lift.svg",
                 "bike.svg", "swim.svg", "yoga.svg", "other.svg")
set_site_information(
    "Kyle Gettier",
    "A workout log with weekly stats, a calendar, past-week history, "
    "and exercise guides.",
    "Built with Drafter. LLM conversation is in the repository.",
    "See the design and user testing documents in the repository.",
    ["https://github.com/kgettier-lab/UD-CISC-FINAL-PROJECT"])
hide_debug_information()

start_server(State("Friend", [], 150, "", 1))
