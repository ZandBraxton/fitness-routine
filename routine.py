#!/usr/bin/env python3
"""Daily fitness routine — show up, track progress, build the habit."""

import json
import sys
from datetime import date, timedelta
from pathlib import Path

# ─── Colors ───────────────────────────────────────────────────────────────────

USE_COLOR = sys.stdout.isatty()


class C:
    if USE_COLOR:
        RESET = "\033[0m"
        BOLD = "\033[1m"
        DIM = "\033[2m"
        GREEN = "\033[32m"
        YELLOW = "\033[33m"
        CYAN = "\033[36m"
    else:
        RESET = BOLD = DIM = GREEN = YELLOW = CYAN = ""


def bold(s):
    return f"{C.BOLD}{s}{C.RESET}"


def dim(s):
    return f"{C.DIM}{s}{C.RESET}"


def green(s):
    return f"{C.GREEN}{s}{C.RESET}"


def yellow(s):
    return f"{C.YELLOW}{s}{C.RESET}"


def cyan(s):
    return f"{C.CYAN}{s}{C.RESET}"


# ─── Exercise Data ────────────────────────────────────────────────────────────

PHASES = [
    # Phase 1
    {
        "name": "Just Show Up",
        "time": "~5 min",
        "sweat": "None",
        "equipment": "None",
        "description": "Morning mobility flow — do right after getting out of bed.",
        "tip": (
            "5 minutes is too short to skip. Do it in pajamas.\n"
            "     The only goal is showing up every day."
        ),
        "exercises": [
            {
                "name": "Cat-Cow",
                "reps": "30s",
                "desc": (
                    "On hands and knees, alternate arching and rounding your "
                    "back. Inhale as you arch (look up), exhale as you round "
                    "(tuck chin)."
                ),
            },
            {
                "name": "Neck Rolls",
                "reps": "30s",
                "desc": (
                    "Slow, gentle half-circles from one shoulder to the other. "
                    "Don't roll the head backward — just ear to chest to ear."
                ),
            },
            {
                "name": "Shoulder Rolls + Overhead Reach",
                "reps": "30s",
                "desc": (
                    "Roll shoulders backward 5 times, then reach both arms "
                    "straight up and hold for a breath. Repeat."
                ),
            },
            {
                "name": "Standing Forward Fold",
                "reps": "30s",
                "desc": (
                    "Stand, hinge at hips, let arms hang toward the ground. "
                    "Bend your knees as much as you need. Relax your neck."
                ),
            },
            {
                "name": "Hip Circles",
                "reps": "30s",
                "desc": (
                    "Hands on hips, feet shoulder-width apart. Make slow, "
                    "wide circles with your hips — 5 each direction."
                ),
            },
            {
                "name": "Chest Opener",
                "reps": "30s",
                "desc": (
                    "Clasp hands behind your back, straighten arms, lift "
                    "hands slightly. Open your chest and gently look upward."
                ),
            },
            {
                "name": "Seated Spinal Twist",
                "reps": "30s each side",
                "desc": (
                    "Sit cross-legged on the floor. Place right hand on left "
                    "knee, twist gently left. Hold, breathe, then switch."
                ),
            },
            {
                "name": "Child's Pose",
                "reps": "30s",
                "desc": (
                    "Kneel on the floor, sit back on your heels, extend arms "
                    "forward on the ground. Rest your forehead down. Breathe."
                ),
            },
        ],
    },
    # Phase 2
    {
        "name": "Build the Base",
        "time": "~10 min",
        "sweat": "Minimal",
        "equipment": "None",
        "description": "Mobility flow from Phase 1 (5 min), then add these movements.",
        "tip": (
            "Still no-sweat territory. Focus on doing each movement\n"
            "     slowly and with control. Quality over speed."
        ),
        "includes_previous": True,
        "exercises": [
            {
                "name": "Wall Push-ups",
                "reps": "2 x 10",
                "desc": (
                    "Face a wall, hands flat at chest height, shoulder-width "
                    "apart. Bend elbows to bring chest toward wall, push back. "
                    "Keep body straight. Easy on the elbows."
                ),
            },
            {
                "name": "Bodyweight Squats",
                "reps": "2 x 10",
                "desc": (
                    "Feet shoulder-width apart. Sit back and down like sitting "
                    "in a chair. Go as deep as comfortable. Stand back up. "
                    "Keep heels on the floor."
                ),
            },
            {
                "name": "Glute Bridges",
                "reps": "2 x 10",
                "desc": (
                    "Lie on your back, knees bent, feet flat on floor hip-width "
                    "apart. Push hips up toward ceiling, squeeze glutes at the "
                    "top. Lower slowly."
                ),
            },
            {
                "name": "Doorframe Chest Stretch",
                "reps": "30s each side",
                "desc": (
                    "Stand in a doorway. Place your forearm vertically on the "
                    "frame at shoulder height. Step forward gently until you "
                    "feel a stretch across your chest. Switch sides."
                ),
            },
        ],
    },
    # Phase 3
    {
        "name": "Add Resistance",
        "time": "~15-20 min",
        "sweat": "Light",
        "equipment": "Dumbbells, yoga mat",
        "description": "Mobility warm-up (3 min), then strength work with dumbbells.",
        "tip": (
            "Rest 30-60 seconds between sets.\n"
            "     Keep the weight manageable — form matters more than load."
        ),
        "warmup": (
            "Do Cat-Cow, Neck Rolls, Shoulder Rolls, and Hip Circles "
            "from Phase 1 as a 3-minute warm-up."
        ),
        "exercises": [
            {
                "name": "Goblet Squats",
                "reps": "3 x 10",
                "desc": (
                    "Hold one dumbbell vertically at your chest with both "
                    "hands. Squat down, keeping chest up and back straight. "
                    "Stand back up. Feel it in your quads and glutes."
                ),
            },
            {
                "name": "Single-Arm Dumbbell Rows",
                "reps": "3 x 10 each side",
                "desc": (
                    "Place one hand and knee on a sturdy surface (couch, "
                    "chair). Row the dumbbell up toward your hip with the "
                    "other arm. Squeeze your back at the top. Lower slowly. "
                    "Elbow-friendly."
                ),
            },
            {
                "name": "Dumbbell Romanian Deadlifts",
                "reps": "3 x 10",
                "desc": (
                    "Hold dumbbells in front of your thighs. Hinge at the "
                    "hips, push your butt back, lower the weights along your "
                    "legs. Feel the stretch in your hamstrings. Keep back "
                    "flat. Stand back up by squeezing glutes."
                ),
            },
            {
                "name": "Overhead Press",
                "reps": "3 x 8",
                "desc": (
                    "Hold dumbbells at shoulder height, palms facing forward. "
                    "Press straight up overhead. Lower slowly. Use lighter "
                    "weight and monitor your left elbow — skip this if it "
                    "flares up."
                ),
            },
            {
                "name": "Weighted Glute Bridges",
                "reps": "3 x 10",
                "desc": (
                    "Same as bodyweight bridges, but rest a dumbbell across "
                    "your hips. Push up, squeeze glutes at the top, lower "
                    "with control."
                ),
            },
            {
                "name": "Band Pull-Aparts",
                "reps": "3 x 15",
                "desc": (
                    "Hold a resistance band at chest height with both hands, "
                    "arms straight. Pull the band apart by squeezing your "
                    "shoulder blades together. Great for posture. If no band, "
                    "do doorframe chest stretches instead."
                ),
            },
        ],
    },
    # Phase 4
    {
        "name": "Full Routine",
        "time": "~25-30 min",
        "sweat": "Moderate",
        "equipment": "Dumbbells, mat, bands",
        "description": "Alternating A/B days for balanced full-body training.",
        "tip": (
            "Rest 45-60 seconds between sets. This phase may produce\n"
            "     some sweat — plan your timing accordingly."
        ),
        "warmup": (
            "Do Cat-Cow, Neck Rolls, Shoulder Rolls, and Hip Circles "
            "from Phase 1 as a 3-minute warm-up."
        ),
        "day_a": {
            "name": "Day A — Lower Body + Core",
            "exercises": [
                {
                    "name": "Goblet Squats",
                    "reps": "3 x 12",
                    "desc": (
                        "Dumbbell at chest. Squat deep with control. "
                        "Drive through heels to stand."
                    ),
                },
                {
                    "name": "Romanian Deadlifts",
                    "reps": "3 x 10",
                    "desc": (
                        "Dumbbells in front of thighs. Hinge at hips, "
                        "feel the hamstring stretch. Keep back flat "
                        "throughout."
                    ),
                },
                {
                    "name": "Reverse Lunges",
                    "reps": "3 x 10 each leg",
                    "desc": (
                        "Step one foot backward, lower your back knee "
                        "toward the ground. Push off front foot to return. "
                        "Quiet, controlled, no impact."
                    ),
                },
                {
                    "name": "Dead Bugs",
                    "reps": "3 x 10 each side",
                    "desc": (
                        "Lie on your back, arms pointing at ceiling, knees "
                        "bent at 90 degrees. Extend opposite arm and leg "
                        "toward the floor without arching your back. Return. "
                        "Alternate sides."
                    ),
                },
                {
                    "name": "Calf Raises",
                    "reps": "3 x 15",
                    "desc": (
                        "Stand flat on the floor or on the edge of a step. "
                        "Rise up on your toes, pause at the top, lower slowly."
                    ),
                },
            ],
        },
        "day_b": {
            "name": "Day B — Upper Body + Mobility",
            "exercises": [
                {
                    "name": "Single-Arm Rows",
                    "reps": "3 x 10 each side",
                    "desc": (
                        "One hand and knee on a sturdy surface. Row the "
                        "dumbbell up to your hip. Squeeze your back at "
                        "the top. Lower with control."
                    ),
                },
                {
                    "name": "Overhead Press",
                    "reps": "3 x 10",
                    "desc": (
                        "Dumbbells at shoulder height. Press overhead with "
                        "control. Monitor left elbow — reduce weight or "
                        "skip if it bothers you."
                    ),
                },
                {
                    "name": "Incline Push-ups",
                    "reps": "3 x 12",
                    "desc": (
                        "Hands on a kitchen counter or sturdy surface "
                        "(higher = easier). Push-up motion with body "
                        "straight. Much easier on the elbows than floor "
                        "push-ups."
                    ),
                },
                {
                    "name": "Band Pull-Aparts",
                    "reps": "3 x 15",
                    "desc": (
                        "Band at chest height, arms straight. Pull apart "
                        "by squeezing shoulder blades. If no band, do "
                        "doorframe chest stretches."
                    ),
                },
                {
                    "name": "Full Mobility Flow",
                    "reps": "5 min",
                    "desc": (
                        "Complete Phase 1 flow: Cat-Cow, Neck Rolls, "
                        "Shoulder Rolls, Forward Fold, Hip Circles, "
                        "Chest Opener, Spinal Twist, Child's Pose."
                    ),
                },
            ],
        },
    },
]

# ─── Progress ─────────────────────────────────────────────────────────────────

PROGRESS_FILE = Path(__file__).parent / "progress.json"


def load_progress():
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {
        "phase": 0,
        "phase_started": str(date.today()),
        "completions": [],
        "longest_chain": 0,
    }


def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=2)


def calculate_chain(completions):
    """Current chain. Breaks after 2+ consecutive missed days (never miss twice)."""
    if not completions:
        return 0

    dates = sorted(set(completions))
    date_objs = [date.fromisoformat(d) for d in dates]
    today = date.today()

    # Gap from today to most recent completion
    gap_to_today = (today - date_objs[-1]).days
    if gap_to_today > 2:
        return 0

    # Walk backward through completions
    chain = 1
    for i in range(len(date_objs) - 1, 0, -1):
        gap = (date_objs[i] - date_objs[i - 1]).days
        if gap <= 2:
            chain += 1
        else:
            break

    return chain


def calculate_longest_chain(completions):
    """Longest chain ever achieved."""
    if not completions:
        return 0

    dates = sorted(set(completions))
    date_objs = [date.fromisoformat(d) for d in dates]

    best = 1
    current = 1
    for i in range(1, len(date_objs)):
        gap = (date_objs[i] - date_objs[i - 1]).days
        if gap <= 2:
            current += 1
            best = max(best, current)
        else:
            current = 1

    return best


# ─── Display ──────────────────────────────────────────────────────────────────


def wrap_desc(text, width=52, indent=5):
    """Wrap description text to fit the terminal nicely."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}" if current else word
    if current:
        lines.append(current)
    prefix = " " * indent
    return dim(f"\n{prefix}".join(lines))


def print_exercises(exercises):
    for i, ex in enumerate(exercises, 1):
        print(f"  {bold(f'{i}.')} {bold(ex['name'])} ({cyan(ex['reps'])})")
        print(f"     {wrap_desc(ex['desc'])}")
        print()


def show_routine(progress):
    phase_idx = progress["phase"]
    phase = PHASES[phase_idx]
    phase_num = phase_idx + 1
    name = phase["name"]
    time = phase["time"]
    sweat = phase["sweat"]
    equip = phase["equipment"]

    print()
    print(f"  {bold(cyan(f'PHASE {phase_num}: {name}'))}")
    print(f"  {dim(f'{time} | Sweat: {sweat} | Equipment: {equip}')}")
    print(f"  {'─' * 56}")
    print()

    # Phase 4 has A/B days
    if "day_a" in phase:
        phase_completions = [
            d for d in progress["completions"] if d > progress["phase_started"]
        ]
        is_day_a = len(phase_completions) % 2 == 0
        day = phase["day_a"] if is_day_a else phase["day_b"]

        print(f"  {phase['description']}")
        print()
        print(f"  {bold(yellow(day['name']))}")
        print()

        if "warmup" in phase:
            print(f"  {yellow('Warm-up:')} {dim(phase['warmup'])}")
            print()

        print_exercises(day["exercises"])
    else:
        print(f"  {phase['description']}")
        print()

        if phase.get("includes_previous"):
            print(f"  {yellow('First:')} {dim('Do the Phase 1 mobility flow (5 min)')}")
            print(f"  {yellow('Then:')}  {dim('Add these movements:')}")
            print()

        if "warmup" in phase:
            print(f"  {yellow('Warm-up:')} {dim(phase['warmup'])}")
            print()

        print_exercises(phase["exercises"])

    print(f"  {'─' * 56}")
    print(f"  {dim('Tip:')} {dim(phase['tip'])}")
    print()

    today_str = str(date.today())
    if today_str in progress["completions"]:
        print(f"  {green('✓ Already done today.')}")
    else:
        print(f"  Run {cyan('python routine.py done')} when you're finished.")
    print()


def mark_done(progress):
    today_str = str(date.today())

    if today_str in progress["completions"]:
        print()
        print(f"  {green('✓')} Already logged for today.")
        print()
        return

    progress["completions"].append(today_str)

    chain = calculate_chain(progress["completions"])
    longest = max(calculate_longest_chain(progress["completions"]),
                  progress.get("longest_chain", 0))
    progress["longest_chain"] = longest

    save_progress(progress)

    today_formatted = date.today().strftime("%B %-d, %Y")
    total = len(set(progress["completions"]))

    print()
    print(f"  {green('✓')} {bold(today_formatted)} — Done.")
    print()

    if chain >= 7:
        print(f"  Chain: {bold(green(f'{chain} days'))} — solid consistency.")
    elif chain > 1:
        print(f"  Chain: {bold(green(f'{chain} days'))}")
    else:
        print(f"  Chain: {bold('Day 1')} — it starts here.")

    print(f"  Total: {total} day{'s' if total != 1 else ''} completed")
    print()
    print(f"  {dim('See you tomorrow.')}")
    print()


def show_progress(progress):
    chain = calculate_chain(progress["completions"])
    longest = max(
        calculate_longest_chain(progress["completions"]),
        progress.get("longest_chain", 0),
    )
    total = len(set(progress["completions"]))
    phase_idx = progress["phase"]
    phase = PHASES[phase_idx]
    phase_num = phase_idx + 1

    started = date.fromisoformat(progress["phase_started"])
    days_in_phase = (date.today() - started).days

    print()
    print(f"  {bold('PROGRESS')}")
    print(f"  {'─' * 42}")
    name = phase["name"]
    print(f"  Phase:           {bold(f'{phase_num} — {name}')}")
    print(f"  Phase started:   {started.strftime('%B %-d, %Y')}")
    print(f"  Days in phase:   {days_in_phase}")
    print()
    print(f"  Current chain:   {bold(green(str(chain)))}")
    print(f"  Longest chain:   {longest}")
    print(f"  Total days done: {total}")
    print()

    show_history(progress)

    if phase_idx < len(PHASES) - 1:
        next_phase = PHASES[phase_idx + 1]
        np_name = next_phase["name"]
        np_time = next_phase["time"]
        print(f"  {dim(f'Next: Phase {phase_num + 1} — {np_name} ({np_time})')}")
        msg = "Run 'python routine.py next-phase' when ready."
        print(f"  {dim(msg)}")
    else:
        print(f"  {dim('You are on the final phase. Keep going.')}")
    print()


def show_history(progress):
    """Show last 28 days as a visual grid."""
    today = date.today()
    completion_set = set(progress["completions"])

    print(f"  Last 4 weeks:")
    print()

    # Show 4 rows of 7 days (most recent week at bottom)
    for week in range(3, -1, -1):
        start = today - timedelta(days=(week * 7 + 6))

        header = "  "
        row = "  "

        for day_offset in range(7):
            d = start + timedelta(days=day_offset)
            day_letter = d.strftime("%a")[0]
            header += f"  {dim(day_letter)}"

            if d > today:
                row += f"   "
            elif str(d) in completion_set:
                row += f"  {green('✓')}"
            elif d == today:
                row += f"  {yellow('·')}"
            else:
                row += f"  {dim('·')}"

        if week == 3:
            print(header)
        print(row)

    print()


def advance_phase(progress):
    phase_idx = progress["phase"]

    if phase_idx >= len(PHASES) - 1:
        print()
        print(f"  You're already on the final phase. Keep it up.")
        print()
        return

    next_idx = phase_idx + 1
    next_phase = PHASES[next_idx]

    progress["phase"] = next_idx
    progress["phase_started"] = str(date.today())
    save_progress(progress)

    np_name = next_phase["name"]
    np_time = next_phase["time"]
    np_sweat = next_phase["sweat"]
    np_equip = next_phase["equipment"]

    print()
    print(f"  {green('✓')} {bold(f'Advanced to Phase {next_idx + 1}: {np_name}')}")
    print(f"  {dim(f'{np_time} | Sweat: {np_sweat} | Equipment: {np_equip}')}")
    print()
    print(f"  Run {cyan('python routine.py')} to see your new routine.")
    print()


def show_help():
    print()
    print(f"  {bold('USAGE')}")
    print(f"  {'─' * 42}")
    print(f"  python routine.py            Show today's routine")
    print(f"  python routine.py {cyan('done')}       Mark today as complete")
    print(f"  python routine.py {cyan('progress')}   View your stats")
    print(f"  python routine.py {cyan('next-phase')}  Advance to next phase")
    print(f"  python routine.py {cyan('help')}       Show this message")
    print()
    print(f"  {bold('PRINCIPLES')}")
    print(f"  {'─' * 42}")
    print(f"  {dim('•')} Start small. 5 minutes counts.")
    print(f"  {dim('•')} Never miss twice. One skip is life.")
    print(f"  {dim('•')} Progress by feel, not by calendar.")
    print(f"  {dim('•')} The best routine is one you actually do.")
    print()


# ─── Main ─────────────────────────────────────────────────────────────────────


def main():
    progress = load_progress()

    if len(sys.argv) < 2:
        show_routine(progress)
    elif sys.argv[1] == "done":
        mark_done(progress)
    elif sys.argv[1] == "progress":
        show_progress(progress)
    elif sys.argv[1] == "next-phase":
        advance_phase(progress)
    elif sys.argv[1] in ("help", "--help", "-h"):
        show_help()
    else:
        print(f"\n  Unknown command: {sys.argv[1]}")
        show_help()


if __name__ == "__main__":
    main()
