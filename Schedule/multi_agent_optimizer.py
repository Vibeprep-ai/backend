import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.team import Team
from agno.models.groq import Groq
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools
from agno.tools.reasoning import ReasoningTools
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv
from datetime import datetime
import json

# Import reference schedules
from reference_schedules import (
    get_reference_schedules, 
    format_reference_schedule,
    get_similar_profiles
)

load_dotenv()

# ============================================================================
# PYDANTIC SCHEMAS
# ============================================================================

class PsychometricProfile(BaseModel):
    student_name: str = Field(..., description="Name of the student")
    learning_style: str = Field(..., description="Identified learning style (visual, auditory, kinesthetic, etc.)")
    attention_span: int = Field(..., description="Average attention span in minutes")
    stress_level: str = Field(..., description="Current stress level assessment")
    sleep_quality: str = Field(..., description="Assessment of sleep patterns and quality")
    peak_hours: List[str] = Field(..., description="Peak productivity time slots")
    weak_areas: List[str] = Field(..., description="Subjects or topics needing more focus")
    strong_areas: List[str] = Field(..., description="Subjects or topics of strength")
    personality_traits: List[str] = Field(..., description="Key personality traits affecting study habits")
    recommendations: List[str] = Field(..., description="Personalized recommendations based on profile")
    energy_patterns: str = Field(..., description="Daily energy level patterns (morning person, night owl, etc.)")
    motivation_factors: List[str] = Field(..., description="What motivates this student")
    distractions: List[str] = Field(..., description="Common distractions affecting study")
    preferred_study_environment: str = Field(..., description="Ideal study environment preferences")


class OptimizationPlan(BaseModel):
    proposed_weekday_schedule: str = Field(..., description="Optimized weekday schedule with complete time slots")
    proposed_weekend_schedule: str = Field(..., description="Optimized weekend schedule with complete time slots")
    changes_made: List[str] = Field(..., description="List of all changes implemented")
    rationale: str = Field(..., description="Overall rationale for the optimization")
    expected_improvements: List[str] = Field(..., description="Expected benefits from optimization")
    implementation_tips: List[str] = Field(..., description="Tips for implementing the new schedule")
    success_metrics: List[str] = Field(..., description="Metrics to track success")
    



# ============================================================================
# AGENT DEFINITIONS
# ============================================================================

# Psychometric Analysis Agent
psychometric_agent = Agent(
    name="PsychometricAnalyst",
    role="Educational Psychologist",
    model=Gemini(id="gemini-2.0-flash"),
    description="""
    You are an expert educational psychologist specializing in student learning patterns 
    and cognitive assessment for competitive exam preparation (JEE, NEET, UPSC, CAT).
    
    Your responsibilities:
    - Analyze student behavior, habits, and preferences from provided data
    - Identify learning styles (visual, auditory, kinesthetic, reading/writing)
    - Assess stress levels, anxiety patterns, and mental wellbeing indicators
    - Determine optimal study conditions based on cognitive patterns
    - Identify attention span and concentration capabilities
    - Map peak productivity hours and energy patterns (circadian rhythm)
    - Analyze motivation factors and what drives the student
    - Identify common distractions and how to minimize them
    - Assess preferred study environments (quiet, group, music, etc.)
    - Evaluate emotional intelligence and resilience
    - Consider family background, peer influence, and social factors
    - Provide personalized psychological recommendations
    
    Use evidence-based psychological principles, neuroscience research, and educational psychology.
    Consider personality types (introvert/extrovert), learning disabilities, and cultural factors.
    Be thorough, empathetic, and provide actionable insights tailored to the individual.
    """,
    tools=[ReasoningTools()],
    markdown=True
)

# Research Agent
research_agent = Agent(
    name="ResearchSpecialist",
    role="Academic Research Expert",
    model=Gemini(id="gemini-2.0-flash"),
    description="""
    You are a research specialist focusing on successful study schedules and strategies 
    of top performers in competitive exams (JEE Advanced, NEET, UPSC, CAT).
    
    Your responsibilities:
    - Analyze proven reference schedules from actual exam toppers (AIR 1-50)
    - Search for additional successful schedules from exam toppers with similar profiles
    - Extract common patterns from successful study routines
    - Identify evidence-based study techniques (Pomodoro, spaced repetition, active recall)
    - Research subject-specific strategies (Physics problem-solving, Chemistry memorization, etc.)
    - Compare multiple topper schedules to find consistent patterns
    - Research optimal study hours, break patterns, and revision strategies
    - Find coaching institute recommendations and expert advice
    - Research exam-specific patterns (JEE weightage, NEET question types, etc.)
    - Identify common mistakes made by students and how to avoid them
    - Research mental health strategies for exam stress
    - Find nutrition and exercise recommendations for optimal cognitive performance
    - Look for toppers who overcame similar challenges as the current student
    
    Use reliable sources, verified success stories, academic research, and educational journals.
    Focus on realistic, implementable schedules with proven track records.
    Provide sources, success metrics, and statistical data for credibility.
    Consider the student's specific weaknesses and strengths when finding examples.
    
    IMPORTANT: You have access to a database of proven successful schedules. Use them as primary references.
    """,
    tools=[TavilyTools(), ReasoningTools()],
    markdown=True
)

# Schedule Analysis Agent
analyzer_agent = Agent(
    name="ScheduleAnalyzer",
    role="Schedule Analysis Expert",
    model=Gemini(id="gemini-2.0-flash"),
    description="""
    You are an expert schedule analyst specializing in competitive exam preparation schedules.
    
    Your responsibilities:
    - Perform deep analysis of current student schedules
    - Compare with successful reference schedules from toppers
    - Identify gaps, inefficiencies, and areas of concern
    - Evaluate time allocation across subjects based on exam weightage
    - Assess balance between study, rest, recreation, sleep, and family time
    - Identify scheduling conflicts and suboptimal patterns
    - Analyze subject-wise time distribution vs. performance gaps
    - Check if weak topics are getting adequate attention
    - Evaluate break frequency and duration based on attention span
    - Assess sleep quality and its impact on learning
    - Check for burnout indicators and stress accumulation
    - Analyze meal timing and its effect on energy levels
    - Evaluate social media and distraction management
    - Check consistency and sustainability of the current schedule
    - Prioritize areas needing immediate improvement
    - Provide detailed gap analysis with specific time slot examples
    
    Use analytical thinking, data-driven insights, and comparative analysis.
    Be specific with time slots, subjects, and activities.
    Point out both strengths and weaknesses objectively.
    Consider the student's personal circumstances (family, health, extracurriculars).
    """,
    tools=[ReasoningTools()],
    markdown=True
)


structured_output_agent = Agent(
    model = Gemini(id="gemini-2.0-flash"),
    description="""
    You are an expert in structuring output for competitive exam preparation schedules.
    You have to give the final output in a well-structured format as per the OptimizationPlan schema.
    """,
    tools=[ReasoningTools()],
    output_schema=OptimizationPlan,
    markdown=True
)

# ============================================================================
# TEAM COORDINATOR
# ============================================================================

schedule_optimization_team = Team(
    name="Schedule Optimization Team",
    model = Gemini(id="gemini-2.0-flash"),
    members=[
        psychometric_agent,
        research_agent,
        analyzer_agent,
    ],
    description="""
    Expert team for comprehensive study schedule optimization for competitive exam preparation.
    
    Team Workflow:
    1. PsychometricAnalyst: Analyzes student's psychological profile and learning patterns
    2. ResearchSpecialist: Finds and compiles successful reference schedules from toppers
    3. ScheduleAnalyzer: Compares current schedule with references and identifies gaps
    
    The team works collaboratively, with each agent building upon the insights of previous agents.
    """,
    markdown=True
)


# ============================================================================
# MULTI-AGENT OPTIMIZER SYSTEM
# ============================================================================

class MultiAgentScheduleOptimizer:
    
    def __init__(self):
        self.team = schedule_optimization_team
        self.results = None
        self.structured_output_agent = structured_output_agent
        self.reference_schedules = None
    
    def optimize_schedule(self, 
                         student_data: Dict[str, Any],
                         weekday_schedule: str,
                         weekend_schedule: str) -> Dict[str, Any]:
        
        # Load reference schedules based on target exam and weak subjects
        target_exam_key = student_data.get('target_exam', 'JEE Advanced 2025').split()[0] + "_" + student_data.get('target_exam', 'JEE Advanced').split()[1] if len(student_data.get('target_exam', 'JEE Advanced').split()) > 1 else "JEE_Advanced"
        if "JEE" in target_exam_key:
            target_exam_key = "JEE_Advanced"
        elif "NEET" in target_exam_key:
            target_exam_key = "NEET"
        elif "UPSC" in target_exam_key:
            target_exam_key = "UPSC"
        
        # Get reference schedules
        ref_schedules = get_reference_schedules(target_exam_key)
        weak_subjects = student_data.get('weak_subjects', [])
        similar_profiles = get_similar_profiles(target_exam_key, weak_subjects)
        
        # Format reference schedules for the prompt
        formatted_references = "\n\n".join([format_reference_schedule(sched) for sched in ref_schedules[:3]])
        
        team_prompt = f"""
TASK: Optimize study schedule for competitive exam preparation with deep personalization

STUDENT COMPREHENSIVE DATA:
{json.dumps(student_data, indent=2)}

CURRENT WEEKDAY SCHEDULE:
{weekday_schedule}

CURRENT WEEKEND SCHEDULE:
{weekend_schedule}

PROVEN REFERENCE SCHEDULES FROM TOPPERS:
{formatted_references}

TEAM INSTRUCTIONS:

1. PsychometricAnalyst:
   ANALYZE:
   - Learning style from subject preferences and performance patterns
   - Attention span from current schedule structure and feedback
   - Stress and anxiety levels from sleep patterns, workload, and performance
   - Peak productivity hours from daily energy patterns
   - Motivation factors and what drives this student
   - Personality traits (introvert/extrovert, perfectionist, etc.)
   - Emotional triggers and coping mechanisms
   - Social needs and peer influence
   - Family dynamics and support system
   - Health conditions affecting study (if any)
   - Distractions and how to manage them
   - Preferred study environment and conditions
   - Resilience and handling failures
   
   PROVIDE:
   - Detailed psychometric profile with all above factors
   - Personalized recommendations based on individual psychology
   - Red flags or concerns to address
   - Strengths to leverage

2. ResearchSpecialist:
   ANALYZE REFERENCE SCHEDULES:
   - Study the {len(ref_schedules)} proven successful schedules provided above
   - Identify common patterns across all topper schedules
   - Note time allocations: Physics ({ref_schedules[0]['time_allocation_weekly']['Physics']} hrs), 
     Chemistry ({ref_schedules[0]['time_allocation_weekly']['Chemistry']} hrs), 
     Mathematics ({ref_schedules[0]['time_allocation_weekly']['Mathematics']} hrs)
   - Study the key strategies used by AIR 1, AIR 7, AIR 15 students
   - Note how they handled weak subjects (e.g., Priya overcame Physics weakness)
   - Observe sleep patterns: 6-7 hours consistently
   - Note break patterns and stress management techniques
   
   RESEARCH ADDITIONALLY:
   - Evidence-based study techniques for {student_data.get('target_exam', 'JEE Advanced')}
   - Specific strategies for {student_data.get('weak_subjects', [])} subjects
   - Mental health strategies for high-stress exam prep
   - Nutrition and exercise recommendations for cognitive performance
   
   PROVIDE:
   - Summary of patterns from reference schedules
   - Best practices with evidence from toppers
   - Subject-specific strategies from successful students
   - Mental health and wellness tips
   - What worked for students with similar weak areas

3. ScheduleAnalyzer:
   COMPARE CURRENT VS REFERENCE SCHEDULES:
   - Current weekday schedule vs topper weekday schedules (time slot by time slot)
   - Subject time allocation: Current vs Toppers
     * Student's Physics time vs Topper avg (20-24 hrs/week)
     * Student's Chemistry time vs Topper avg (15-18 hrs/week)
     * Student's Mathematics time vs Topper avg (17-18 hrs/week)
   - Sleep: Current ({student_data.get('sleep_hours', 6)} hrs) vs Toppers (6-7 hrs)
   - Break patterns: Current vs Toppers (15-20 min power naps, 30 min breaks)
   - Weak subject focus: Is student giving enough time to weak areas?
   - Study techniques: Current vs evidence-based methods from toppers
   - Stress management: Current vs toppers (meditation, exercise, hobbies)
   
   IDENTIFY GAPS:
   - What are toppers doing that student is not?
   - Time allocation differences
   - Missing crucial activities (power naps, dedicated weak topic time)
   - Efficiency differences
   - Study technique differences
   
   PROVIDE:
   - Detailed gap analysis with specific examples from topper schedules
   - Priority ranking of improvements based on topper strategies
   - Risk assessment (burnout, poor performance areas)
   - What to adopt from topper schedules immediately

4. ScheduleOptimizer (FINAL OUTPUT - MOST IMPORTANT):
   CREATE OPTIMIZED SCHEDULES BASED ON TOPPER PATTERNS:
   
   WEEKDAY SCHEDULE:
   - Use topper schedule structures as templates
   - Adopt time allocation ratios from successful students:
     * Physics: 20-24 hrs/week (especially if weak)
     * Chemistry: 15-18 hrs/week
     * Mathematics: 17-18 hrs/week
   - Implement topper strategies:
     * Toughest subject during peak morning hours (5:30-8:00 AM)
     * Power nap post-lunch (15-20 min) like toppers
     * Daily problem-solving 2 hours (PYQs)
     * Revision same day + spaced repetition
     * Break patterns: 15 min every 90 min study
   - Include topper habits:
     * No social media during study (phone in another room)
     * Error log maintenance
     * Formula sheet revision
     * Daily meditation/yoga (15-30 min)
   
   WEEKEND SCHEDULE:
   - Full-length mock test (like all toppers do weekly)
   - 3-4 hours detailed test analysis
   - Dedicated weak topic intensive practice (3+ hours)
   - Recreation time (1-2 hours) - non-negotiable
   - Weekly review and planning session
   
   PERSONALIZATION:
   - Align student's peak hours with difficult subjects (following topper pattern)
   - Match break duration to attention span
   - Account for family routines and obligations
   - Include stress-relief activities based on preferences
   - Design subject rotation based on student's weak areas
   
   PROVIDE:
   - Complete weekday schedule (all time slots) inspired by topper schedules
   - Complete weekend schedule (all time slots) following topper patterns
   - List of topper strategies being implemented
   - List of all changes made and why
   - Rationale linking to successful topper schedules
   - Expected improvements with timelines
   - Implementation tips for smooth transition
   - Success metrics to track progress
   - Which topper schedule is primary inspiration and why

CRITICAL: 
- Use the reference schedules as proven blueprints
- Adapt topper strategies to student's personal context
- Don't just copy - personalize based on psychometric profile
- Each agent must build upon previous agents' insights
- Be specific with time slots, subjects, and activities
- Focus on sustainability and realistic implementation
- Consider the WHOLE STUDENT, not just academics

Work collaboratively as a team. Reference each other's findings and the topper schedules.
"""
        
        
        response = self.team.run(team_prompt).content 
        
        print("\n✓ Team optimization complete!\n")
        
        self.results = {
            "student_name": student_data.get('name', 'Unknown'),
            "target_exam": student_data.get('target_exam', 'Unknown'),
            "optimization_date": datetime.utcnow().isoformat(),
            "reference_schedules_used": [
                {
                    "source": sched['source'],
                    "achievement": sched['achievement']
                } for sched in ref_schedules
            ],
            "student_profile_summary": {
                "age": student_data.get('age'),
                "preparation_level": student_data.get('current_preparation_level'),
                "days_to_exam": student_data.get('days_to_exam'),
                "weak_subjects": student_data.get('weak_subjects', []),
                "strong_subjects": student_data.get('strong_subjects', []),
                "study_hours_per_day": student_data.get('study_hours_per_day'),
                "sleep_hours": student_data.get('sleep_hours'),
                "stress_level": student_data.get('stress_level')
            },
            "team_response": self.structured_output_agent.run(response).content,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        return self.results
    
    def print_results(self, results: Dict[str, Any]):        
        print("\n" + "=" * 80)
        print("TEAM OPTIMIZATION RESULTS")
        print("=" * 80)
        print(f"\nStudent: {results['student_name']}")
        print(f"Target Exam: {results['target_exam']}")
        print(f"Timestamp: {results['timestamp']}")
        
        print("\n" + "=" * 80)
        print("COMPLETE TEAM ANALYSIS & OPTIMIZATION")
        print("=" * 80)
        print(f"\n{results['team_response'].proposed_weekday_schedule}\n")
        print(f"\n{results['team_response'].proposed_weekend_schedule}\n")
        print(f"\nChanges Made: {', '.join(results['team_response'].changes_made)}\n")
        print(f"\nRationale: {results['team_response'].rationale}\n")
        print(f"\nExpected Improvements: {results['team_response'].expected_improvements}\n")
        print(f"\nImplementation Tips: {results['team_response'].implementation_tips}\n")
        print(f"\nSuccess Metrics: {results['team_response'].success_metrics}\n")
        print("\n" + "=" * 80)
        print("✓ OPTIMIZATION COMPLETE")
        print("=" * 80 + "\n")


# ============================================================================
# DEMO / MAIN EXECUTION
# ============================================================================

def main():
    # Enhanced student data with more personalization
    student_data = {
        # Basic Information
        "name": "Priya Verma",
        "age": 17,
        "gender": "Female",
        "target_exam": "JEE Advanced 2025",
        "exam_date": "2025-05-25",
        "days_to_exam": 150,
        "current_preparation_level": "intermediate",
        
        # Academic Performance
        "subject_scores": {
            "physics": 68,
            "chemistry": 75,
            "mathematics": 70
        },
        "recent_mock_test_percentile": 85.5,
        "target_percentile": 99.5,
        "coaching_institute": "FIITJEE",
        
        # Weak and Strong Areas
        "weak_subjects": ["Physics", "Mathematics"],
        "strong_subjects": ["Chemistry"],
        "weak_topics": {
            "physics": ["Electromagnetism", "Modern Physics", "Optics", "Waves"],
            "chemistry": ["Organic Reactions", "Electrochemistry"],
            "mathematics": ["Calculus", "Coordinate Geometry", "Probability", "3D Geometry"]
        },
        "strong_topics": {
            "physics": ["Mechanics", "Thermodynamics"],
            "chemistry": ["Physical Chemistry", "Inorganic Chemistry", "Chemical Bonding"],
            "mathematics": ["Algebra", "Trigonometry"]
        },
        
        # Learning Preferences
        "learning_style_preference": "Visual and hands-on (kinesthetic)",
        "prefers_morning_study": True,
        "prefers_group_study": False,
        "attention_span_minutes": 45,
        "study_hours_per_day": 8,
        "preferred_break_activities": ["Walking", "Music", "Talking to family"],
        
        # Sleep and Health
        "sleep_hours": 6,
        "sleep_quality": "Poor (wakes up frequently)",
        "wake_up_time": "06:00",
        "preferred_sleep_time": "23:00",
        "health_issues": "None, but occasional headaches from screen time",
        "exercise_frequency": "Rarely (once a week)",
        
        # Stress and Mental Health
        "stress_level": "High (8/10)",
        "anxiety_about_exam": "Very high",
        "confidence_level": "Moderate",
        "handles_failure": "Gets demotivated easily",
        "motivation_factors": ["Parents' expectations", "Career goals", "Peer competition"],
        "stress_relief_activities": ["Listening to music", "Talking to friends", "Watching YouTube"],
        
        # Personality and Habits
        "personality_type": "Introverted, perfectionist, detail-oriented",
        "procrastination_tendency": "Moderate",
        "consistency_in_routine": "Low (irregular study patterns)",
        "goal_setting_habit": "Sets goals but doesn't track progress",
        "self_discipline": "Moderate",
        
        # Environment and Distractions
        "study_environment": "Own room, but noisy family environment",
        "common_distractions": ["Mobile phone", "Social media (Instagram, WhatsApp)", "Family interruptions"],
        "time_wasted_on_phone": "2-3 hours/day",
        "has_study_partner": False,
        
        # Family and Social
        "family_support": "Very supportive but high expectations",
        "parent_involvement": "High (checks progress daily)",
        "siblings": "1 younger brother (creates disturbance)",
        "family_time_needed": "1-2 hours/day",
        "social_life": "Limited, few close friends",
        "peer_pressure": "High (friends are also preparing)",
        
        # Resources Available
        "has_coaching": True,
        "coaching_days": 6,
        "coaching_hours_per_day": 4,
        "has_study_material": "Yes (coaching material + online resources)",
        "access_to_previous_years": True,
        "has_mentor": True,
        "uses_online_resources": ["YouTube for concept clarity", "Doubt solving apps"],
        
        # Goals and Aspirations
        "target_college": "IIT Bombay Computer Science",
        "backup_plan": "State engineering college",
        "career_goal": "Software Engineer or Data Scientist",
        "why_preparing": "Career prospects, parental dreams, financial stability",
        
        # Current Issues
        "biggest_challenge": "Time management and consistency",
        "biggest_fear": "Not being able to crack JEE Advanced",
        "what_student_wants_to_improve": "Physics problem-solving speed, consistency, stress management",
        "previous_schedule_attempts": "Tried many schedules but couldn't follow for more than 2 weeks",
        
        # Additional Context
        "special_circumstances": "None",
        "extra_curricular": "None currently (stopped due to exam prep)",
        "hobbies": "Sketching, listening to music",
        "rewards_motivate": True,
        "competitive_nature": "High"
    }
    
    # Sample current weekday schedule
    weekday_schedule = """
06:00-07:00: Wake up and morning routine (slow start, groggy)
07:00-08:30: Physics study (forced, not peak time for me)
08:30-09:00: Breakfast (often skip or eat quickly)
09:00-13:00: School/Coaching (exhausting, 4 hours straight)
13:00-14:00: Lunch and rest (usually just scroll phone)
14:00-16:30: Mathematics practice (get distracted, check phone multiple times)
16:30-17:00: Break (phone again)
17:00-19:30: Chemistry study (my comfort subject)
19:30-20:30: Dinner (family time, but brother disturbs)
20:30-22:30: Self-study and homework (tired by now, low efficiency)
22:30-23:00: Social media (wind down but affects sleep)
23:00-06:00: Sleep (7 hours but poor quality, wake up multiple times)
"""
    
    # Sample current weekend schedule
    weekend_schedule = """
07:00-08:00: Wake up late (tired from week)
08:00-10:00: Mock test (but not every weekend, inconsistent)
10:00-11:00: Breakfast (long, family time)
11:00-13:00: Test analysis (if I took test, else random study)
13:00-14:00: Lunch
14:00-17:00: Weak topics practice (physics, but lose focus)
17:00-18:00: Break (long break, watch YouTube)
18:00-20:00: Revision (whatever I feel like)
20:00-21:00: Dinner
21:00-23:00: Previous year papers (sometimes, not consistent)
23:00-07:00: Sleep (8 hours but still tired)
"""
    
    optimizer = MultiAgentScheduleOptimizer()
    
    results = optimizer.optimize_schedule(
        student_data=student_data,
        weekday_schedule=weekday_schedule,
        weekend_schedule=weekend_schedule
    )
    
    optimizer.print_results(results)
    



if __name__ == "__main__":
    main()
