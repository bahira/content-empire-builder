from crewai import Agent, Task, Crew
from content_generator import generate_content
from optimizer import optimize_content
from distributor import distribute_content
from monetizer import monetize_content
from github_tasks import create_task, update_task
import config

# Define agents
content_creator = Agent(
    role="Content Creator",
    goal="Generate viral content including articles, images, and posts.",
    backstory="An AI expert in creating engaging, shareable content.",
    allow_delegation=False
)

optimizer = Agent(
    role="Optimizer",
    goal="Optimize content for specific platforms like X, Reddit, and blogs.",
    backstory="Specializes in platform-specific formatting and SEO.",
    allow_delegation=False
)

distributor = Agent(
    role="Distributor",
    goal="Distribute optimized content to platforms.",
    backstory="Handles API integrations for posting content.",
    allow_delegation=False
)

monetizer = Agent(
    role="Monetizer",
    goal="Integrate ads and affiliate links into content.",
    backstory="Focuses on maximizing revenue through monetization.",
    allow_delegation=False
)

# Define tasks
task_generate = Task(
    description="Generate a piece of viral content on a trending topic.",
    agent=content_creator,
    expected_output="Article text, image description, and post text."
)

task_optimize = Task(
    description="Optimize the generated content for X, Reddit, and blog.",
    agent=optimizer,
    expected_output="Optimized versions for each platform."
)

task_distribute = Task(
    description="Post the optimized content to the platforms.",
    agent=distributor,
    expected_output="Confirmation of successful posts."
)

task_monetize = Task(
    description="Add monetization elements to the content.",
    agent=monetizer,
    expected_output="Monetized content ready for distribution."
)

# Create crew
crew = Crew(
    agents=[content_creator, optimizer, distributor, monetizer],
    tasks=[task_generate, task_optimize, task_monetize, task_distribute],
    verbose=True
)

if __name__ == "__main__":
    # Create GitHub task for the cycle
    task_id = create_task("Run Content Empire Cycle", "Generate, optimize, monetize, and distribute content.")
    
    # Run the crew
    result = crew.kickoff()
    
    # Update task as completed
    update_task(task_id, "Completed", result)
    
    print("Content Empire cycle completed.")