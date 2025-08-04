from crewai import Agent, Task, Crew

import os
os.environ["GEMINI_API_KEY"] = "AIzaSyC5Ma4ZpM8T5qRDlpxT1_4zEqYcttSvpqM"
os.environ["SERPER_API_KEY"] = "d088074df6805fb96df0b500418050917f375947"
from crewai import LLM


gemini_api_key = os.getenv("GEMINI_API_KEY")

    # Initialize Gemini LLM
gemini_llm = LLM(
        model='gemini/gemini-2.5-flash',
        api_key=gemini_api_key,
        temperature=0.2
)

from crewai_tools import SerperDevTool
search_tool = SerperDevTool()

planner_agent = Agent(
	role = "Content Planner",
	goal = "Plan engagign and factually accurate content on {topic} ",
		backstory="You're working on planning a blog article "
		"about the topic: {topic}. "
		"You collect information that helps the "
		"audience learn something"
		"and make informed decisions. "
		"the Content Writer to write an article on the topic.",
     llm = gemini_llm,
    tools= [search_tool]


)
writer_agent = Agent(
		role = "Content Writer",
		goal = "Write insightful and factually accurate "
		"opinion piece about the topic :{topic} ",
		backstory="You're working on writing "
		"a new opinion piece about the topic: {topic}."
		"You base your writing on the work of "
		"the Content Planner, who provides an outline "
		"You follow the main objectives and "
		"direction o the outline, "
		"as provide by the Content Planner."
		"You also provide objective and impartial insights "
		"and back them up with information "
		"provide by the Content Planner. "
		"You acknowledge in your opinion piece "
		"when your statements are opinions "
		"as opposed to objective statements.",
     llm = gemini_llm,
  
)

editor_agent = Agent(
	role = "Editor",
	goal = "Edit a given blog post to align with "
			"the writing style of the organization. ",
			backstory = "You are an editor who receives a blog post "
						"from the Content Writer. "
						"Your goal is to review the blog post "
						"to ensure that it follows journalistic best practices, "
						"provides balanced viewpoints "
						"when providing opinions or assertions, "
						"and also avoids major controversial topics "
						"or opinionos when possible. ",
      llm = gemini_llm
)



planner_task = Task(
	description=(
		"1. Use the content plan to craft a compelling blog post on {topic}.\n"
		"2. Incorporate SEO keywords naturally.\n"
		"3.Sections/Subtitles are properly named in an engaging manner .\n"
		"4. Ensure the ost is structured with an engaging introduction, insightful body, and a summarizing conclusion. \n"
		"5. Proofread for grammatical errors and alignment with the brand's voice. \n" ),
		expected_output="A  well written blog post "
		"in markdown format, ready for publication, "
		"each section should have 2 or 3 paragraph.",
		agent=planner_agent
)
writer_task = Task(
	description=(
		"1. Use the content plan to craft a compelling blog post on {topic}.\n"
		"2. Incorporate SEO keywords naturally.\n"
		"3.Sections/Subtitles are properly named in an engaging manner .\n"
		"4. Ensure the ost is structured with an engaging introduction, insightful body, and a summarizing conclusion. \n"
		"5. Proofread for grammatical errors and alignment with the brand's voice. \n" ),
		expected_output="A  well written blog post "
		"in markdown format, ready for publication, "
		"each section should have 2 or 3 paragraph.",
		agent=writer_agent
)
edit_task = Task(
	description=("Proof read the given blog post for "
				"grammatical errors and alignment with the brands voice."),
			expected_output="A well written blog post in markdown format, ready for publication, each section should have 2 or 3 paragraphs.",
		agent=editor_agent
)
crew = Crew (
agents = [planner_agent, writer_agent, editor_agent],
tasks = [planner_task, writer_task, edit_task],
verbose=True
)




result = crew.kickoff(inputs={"topic" :"Artificial Intellegence in Automobile in 2025"})