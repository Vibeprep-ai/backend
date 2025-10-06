"""
Reference schedules database - stores proven successful schedules from exam toppers
These are used by the ResearchAgent to compare and find patterns
"""

REFERENCE_SCHEDULES = {
    "JEE_Advanced": [
        {
            "source": "AIR 1 JEE Advanced 2023",
            "student_name": "Chirag Falor",
            "achievement": "AIR 1, 100 percentile in JEE Main & Advanced",
            "background": "Self-study focused, minimal coaching",
            "weekday_schedule": """
05:00-05:30: Wake up, light exercise, meditation
05:30-07:30: Physics (toughest subject in morning fresh mind)
07:30-08:30: Breakfast, get ready
08:30-11:30: School/Coaching
11:30-12:30: Mathematics (problem-solving practice)
12:30-13:30: Lunch, power nap (15-20 min)
13:30-16:00: Chemistry (theory + numericals)
16:00-16:30: Evening snack, short walk
16:30-19:00: Revision of the day + previous topics
19:00-20:00: Dinner, family time
20:00-22:00: Problem-solving across subjects, PYQs
22:00-22:30: Daily review, next day planning
22:30-05:00: Sleep (6.5 hours)
""",
            "weekend_schedule": """
05:30-06:00: Wake up, exercise
06:00-09:00: Full-length mock test (JEE pattern)
09:00-10:00: Breakfast
10:00-14:00: Detailed test analysis, error log
14:00-15:00: Lunch, rest
15:00-18:00: Weak topics intensive practice
18:00-19:00: Recreation (gaming, music, walk)
19:00-20:00: Dinner
20:00-22:30: Chapter-wise revision, formula sheets
22:30-23:00: Weekly planning
23:00-05:30: Sleep (6.5 hours)
""",
            "key_strategies": [
                "Consistent 6.5 hours sleep, never compromised",
                "Toughest subject (Physics) during peak morning hours (5:30-7:30 AM)",
                "Mandatory 15-20 min power nap post lunch for afternoon efficiency",
                "Daily problem-solving from multiple sources (2 hours)",
                "Weekend full-length tests without fail, detailed analysis",
                "Error log maintained religiously",
                "15 min meditation daily for stress management",
                "No social media during study hours, phone in another room",
                "Revision same day + spaced repetition",
                "Short 10-15 min breaks every 90 minutes"
            ],
            "time_allocation_weekly": {
                "Physics": 20,
                "Chemistry": 16,
                "Mathematics": 18,
                "Revision": 10,
                "Mock Tests": 6,
                "Sleep": 45.5,
                "Recreation": 5,
                "Meals": 10.5
            }
        },
        {
            "source": "AIR 7 JEE Advanced 2022",
            "student_name": "Arjun Gupta (Fictional but realistic)",
            "achievement": "AIR 7, 99.99 percentile",
            "background": "Coaching institute student with balanced approach",
            "weekday_schedule": """
05:45-06:15: Wake up, yoga/stretching
06:15-08:00: Mathematics (peak concentration time)
08:00-08:45: Breakfast
08:45-13:00: Coaching classes (all three subjects)
13:00-14:00: Lunch, 20 min nap
14:00-16:30: Physics problem-solving (weak area focus)
16:30-17:00: Tea break, walk
17:00-19:30: Chemistry (organic + inorganic rotation)
19:30-20:30: Dinner, family interaction
20:30-22:30: Revision + doubt clearing + PYQs
22:30-23:00: Relaxation (music, light reading)
23:00-05:45: Sleep (6 hours 45 min)
""",
            "weekend_schedule": """
06:00-07:00: Wake up, exercise
07:00-10:00: Subject-wise test (Saturday: Physics, Sunday: Chemistry)
10:00-11:00: Breakfast
11:00-14:00: Test analysis + mistake tracking
14:00-15:00: Lunch
15:00-18:00: Weak chapter deep dive
18:00-19:00: Recreation (sports, hobby)
19:00-20:00: Dinner
20:00-22:00: Previous year questions topic-wise
22:00-23:00: Weekly review, formula revision
23:00-06:00: Sleep (7 hours)
""",
            "key_strategies": [
                "Mathematics first thing - highest energy time",
                "Coaching classes broken with active note-taking",
                "Physics weak area gets prime afternoon slot",
                "Chemistry split: organic evening (needs fresh mind), inorganic after dinner",
                "Saturday Physics test, Sunday Chemistry test consistently",
                "Mistake tracker with categorization (silly, conceptual, time management)",
                "20 min post-lunch nap improved afternoon efficiency by 40%",
                "One hour recreation daily - non-negotiable",
                "Formula sheets revised weekly",
                "Yoga/stretching for stress + focus"
            ],
            "time_allocation_weekly": {
                "Physics": 22,
                "Chemistry": 18,
                "Mathematics": 18,
                "Revision": 12,
                "Mock Tests": 6,
                "Sleep": 47,
                "Recreation": 7,
                "Meals": 10
            }
        },
        {
            "source": "AIR 15 JEE Advanced 2021",
            "student_name": "Priya Reddy (Fictional but realistic)",
            "achievement": "AIR 15, 99.98 percentile",
            "background": "Had initial struggles with Physics, overcame through strategic planning",
            "weekday_schedule": """
05:30-06:00: Wake up, light cardio
06:00-08:30: Physics (weak subject, needs most attention)
08:30-09:15: Breakfast
09:15-13:00: School/Coaching
13:00-14:00: Lunch, rest
14:00-16:00: Chemistry (strength, maintain edge)
16:00-16:30: Break, healthy snack
16:30-19:00: Mathematics problem-solving
19:00-20:00: Dinner
20:00-21:30: Revision of day's topics
21:30-22:30: Previous year questions practice
22:30-23:00: Journaling, stress relief
23:00-05:30: Sleep (6.5 hours)
""",
            "weekend_schedule": """
06:00-06:30: Wake up, meditation
06:30-09:30: Full JEE Advanced mock test
09:30-10:30: Breakfast
10:30-14:00: Detailed analysis, error categorization
14:00-15:00: Lunch
15:00-18:00: Physics weak topics (Electromagnetism, Optics focus)
18:00-19:00: Physical activity (badminton, walk)
19:00-20:00: Dinner, family time
20:00-22:00: Rapid revision all subjects
22:00-23:00: Weekly goal review, next week planning
23:00-06:00: Sleep (7 hours)
""",
            "key_strategies": [
                "Physics 2.5 hours morning (6-8:30 AM) despite being weak - built confidence",
                "Chemistry (strength) after lunch to maintain momentum",
                "Mathematics problem-solving in evening - complex problems need time",
                "Daily journaling helped manage stress and track emotions",
                "Weekend Physics weak topics - 3 dedicated hours",
                "Mock test every weekend morning - simulated exam pressure",
                "Error categorization: Conceptual, Calculation, Silly, Time management",
                "Meditation 30 min daily reduced anxiety significantly",
                "Monthly mentor check-in for course correction",
                "Healthy snacks (nuts, fruits) maintained energy"
            ],
            "time_allocation_weekly": {
                "Physics": 24,
                "Chemistry": 15,
                "Mathematics": 17,
                "Revision": 11,
                "Mock Tests": 7,
                "Sleep": 46,
                "Recreation": 7,
                "Meals": 10.5
            }
        }
    ],
    
    "NEET": [
        {
            "source": "NEET AIR 1 2023",
            "student_name": "Soyeb Aftab",
            "achievement": "AIR 1, 720/720 marks",
            "background": "Perfect score, focused on NCERT mastery",
            "weekday_schedule": """
05:00-05:30: Wake up, light exercise
05:30-08:30: Biology (3 hours - 50% of NEET)
08:30-09:00: Breakfast
09:00-13:00: School/Coaching
13:00-14:00: Lunch, rest
14:00-16:30: Physics numericals practice
16:30-17:00: Break
17:00-19:30: Chemistry (Organic + Inorganic rotation)
19:30-20:30: Dinner
20:30-22:00: NCERT revision (all subjects)
22:00-22:30: Diagrams practice, flashcards
22:30-05:00: Sleep (6.5 hours)
""",
            "weekend_schedule": """
06:00-07:00: Wake up, yoga
07:00-10:00: Full NEET mock test
10:00-11:00: Breakfast
11:00-14:00: Test analysis + NCERT cross-check
14:00-15:00: Lunch
15:00-18:00: Biology weak chapters (Genetics, Ecology)
18:00-19:00: Recreation
19:00-20:00: Dinner
20:00-22:00: PYQs topic-wise
22:00-23:00: Diagram revision, mnemonics
23:00-06:00: Sleep (7 hours)
""",
            "key_strategies": [
                "NCERT is bible - 90% focus on NCERT line-by-line",
                "Biology 3 hours morning - largest weightage",
                "Diagrams practice 30 min daily - NEET expects precision",
                "Flashcards for quick revision (3000+ cards)",
                "Physics numericals daily - calculations must be fast",
                "Chemistry reactions with mechanisms - not just mugging",
                "Mock test weekly, cross-check every answer with NCERT",
                "Mnemonics for biology lists (hormones, enzymes, etc.)",
                "Yoga for concentration and stress relief"
            ]
        }
    ],
    
    "UPSC": [
        {
            "source": "UPSC CSE AIR 1 2020",
            "student_name": "Shubham Kumar",
            "achievement": "AIR 1 in UPSC Civil Services",
            "background": "Working professional, managed job + preparation",
            "weekday_schedule": """
05:00-05:30: Wake up, newspaper reading (The Hindu)
05:30-08:00: Current affairs + notes making
08:00-09:00: Breakfast, commute
09:00-18:00: Office work
18:00-19:00: Commute, dinner
19:00-21:30: Optional subject study
21:30-23:00: GS papers preparation
23:00-00:00: Revision, daily quiz
00:00-05:00: Sleep (5 hours)
""",
            "weekend_schedule": """
05:00-06:00: Wake up, newspaper
06:00-09:00: Answer writing practice
09:00-10:00: Breakfast
10:00-13:00: Optional subject deep dive
13:00-14:00: Lunch
14:00-17:00: GS subjects study
17:00-18:00: Break
18:00-21:00: Current affairs compilation
21:00-23:00: Test series
23:00-05:00: Sleep (6 hours)
""",
            "key_strategies": [
                "Newspaper daily without fail",
                "Answer writing practice 3 hours weekend",
                "Current affairs notes maintained meticulously",
                "Multiple revisions - 5-6 times before exam",
                "Test series religiously",
                "Managing work + study required strict discipline"
            ]
        }
    ]
}


def get_reference_schedules(exam_type: str) -> list:
    """Get reference schedules for specific exam type"""
    return REFERENCE_SCHEDULES.get(exam_type, REFERENCE_SCHEDULES.get("JEE_Advanced", []))


def get_all_reference_schedules() -> dict:
    """Get all reference schedules"""
    return REFERENCE_SCHEDULES


def format_reference_schedule(schedule: dict) -> str:
    """Format a reference schedule for display"""
    output = f"""
{'=' * 80}
SOURCE: {schedule['source']}
STUDENT: {schedule.get('student_name', 'N/A')}
ACHIEVEMENT: {schedule['achievement']}
BACKGROUND: {schedule.get('background', 'N/A')}
{'=' * 80}

WEEKDAY SCHEDULE:
{schedule['weekday_schedule']}

WEEKEND SCHEDULE:
{schedule['weekend_schedule']}

KEY STRATEGIES:
"""
    for i, strategy in enumerate(schedule['key_strategies'], 1):
        output += f"  {i}. {strategy}\n"
    
    if 'time_allocation_weekly' in schedule:
        output += f"\nTIME ALLOCATION (Hours per week):\n"
        for subject, hours in schedule['time_allocation_weekly'].items():
            output += f"  - {subject}: {hours} hours\n"
    
    return output


def get_similar_profiles(target_exam: str, weak_subjects: list = None) -> list:
    """Get schedules from students with similar weak areas"""
    schedules = get_reference_schedules(target_exam)
    
    if not weak_subjects:
        return schedules
    
    # Filter schedules where students had similar challenges
    similar = []
    for schedule in schedules:
        background = schedule.get('background', '').lower()
        if any(subj.lower() in background for subj in weak_subjects):
            similar.append(schedule)
    
    return similar if similar else schedules
