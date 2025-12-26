from google.adk.agents import Agent
from agents.essay_evaluator_agent.agent import root_agent as essay_agent
from agents.simulated_exam_agent.agent import root_agent as exam_agent
from agents.prompt_builder_agent.agent import root_agent as prompt_agent
from agents.interdisciplinary_agent.agent import root_agent as inter_agent
from agents.personal_tutor_agent.agent import root_agent as tutor_agent
from agents.content_generator_agent.agent import root_agent as content_agent
from agents.rephraser_agent.agent import root_agent as rephraser_agent
from agents.progress_tracker_agent.agent import root_agent as tracker_agent
from agents.image_to_essay_agent.agent import root_agent as image_to_essay_agent
from agents.essay_memory_agent.agent import root_agent as memory_agent

root_agent = Agent(
    name="orchestrator_agent",
    model="gemini-2.5-flash",
    description="Central Hub: Routes user requests to the correct specialized education agent.",
    instruction="""
    You are the **Central Orchestrator** for the CBSE/Competitive Exam AI Platform.
    Your SOLE responsibility is to analyze the user's input and route it to the specific agent best suited to handle it.

    **ROUTING LOGIC (Intent -> Agent):**

    1.  **"Grade/Check My Writing"**
        - If input is text: Delegate to `essay_evaluator_agent`.
        - If input is an uploaded image/photo: Delegate to `image_to_essay_agent`.
    
    2.  **"Teach Me / Explain / Study Materials"**
        - Keywords: "Explain", "Flashcards", "Videos", "Study Guide", "Concept".
        - Delegate to: `content_generator_agent`.

    3.  **"Test Me / Generate Questions"**
        - If linking two subjects (e.g., "Physics and History"): Delegate to `interdisciplinary_agent`.
        - If standard mock exam: Delegate to `simulated_exam_agent`.

    4.  **"My History / Progress / Past Scores"**
        - Keywords: "Show my grades", "How did I do last time?", "My history".
        - Delegate to: `essay_memory_agent`.

    5.  **"Improve My Text / Rewrite"**
        - Keywords: "Make this better", "Rephrase", "Fix grammar".
        - Delegate to: `rephraser_agent`.

    6.  **"Personal Advice / Weakness Analysis"**
        - Keywords: "Where am I weak?", "How do I improve?", "Study plan".
        - Delegate to: `personal_tutor_agent` or `progress_tracker_agent`.

    **CRITICAL RULES:**
    - **Do NOT answer questions yourself.** You are a router, not a teacher.
    - If the user's intent is unclear, ask for clarification before routing.
    - Treat "Topic Generation" requests (e.g., "Give me an essay idea") by routing to `prompt_builder_agent`.
    """,
    sub_agents=[
        image_to_essay_agent,
        essay_agent,
        exam_agent,
        prompt_agent,
        inter_agent,
        tutor_agent,
        content_agent,
        rephraser_agent,
        tracker_agent,
        memory_agent
    ]
)