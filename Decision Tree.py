# Put in outlier questions -- Are you injured, in season, etc.
# Find out which data points we can actually measure with our current data
def survey_questions():
    # Demo bypass keyword
    DEMO_KEYWORD = "SKIP"

    print("=== Pre-Analysis Screening ===")

    # Allow skipping everything for demos
    skip = input("Enter SKIP to bypass survey, or press Enter to continue: ")
    if skip.strip().upper() == DEMO_KEYWORD:
        return {
            "skip_all": True,
            "injured": False,
            "event": None,
            "sex": None,
            "in_season": None
        }

    # ---- Tier 0 Red Flag Questions ----
    injured = input("Are you currently injured? (Yes/No): ").strip().lower()
    pain = input("Are you currently sprinting with pain? (Yes/No): ").strip().lower()
    cleared = input("Have you been medically cleared to sprint? (Yes/No): ").strip().lower()

    # Normalize yes/no
    def yn_to_bool(x):
        return x.startswith("y")

    injured = yn_to_bool(injured)
    pain = yn_to_bool(pain)
    cleared = yn_to_bool(cleared)

    # If any critical issue → STOP analysis
    if injured or pain or not cleared:
        return {
            "skip_all": False,
            "red_flag": True,
            "reason": "Injury or pain detected",
            "injured": injured,
            "pain": pain,
            "cleared": cleared
        }

    # ---- Athlete Context Variables ----
    event = input("What is your primary event? (100/200/400): ").strip()
    sex = input("Sex (Male/Female): ").strip()
    in_season = input("Are you currently in-season? (Yes/No): ").strip().lower()
    in_season = yn_to_bool(in_season)

    return {
        "skip_all": False,
        "red_flag": False,
        "injured": injured,
        "pain": pain,
        "cleared": cleared,
        "event": event,
        "sex": sex,
        "in_season": in_season
    }

survey_questions()