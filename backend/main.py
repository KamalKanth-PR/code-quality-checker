from fastapi import FastAPI
from pydantic import BaseModel, Field
from crewai import Crew
from agents import code_reviewer, bug_finder
from tasks import review_task, bug_task
from fastapi.middleware.cors import CORSMiddleware
from fastapi.concurrency import run_in_threadpool

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows your Svelte app to talk to FastAPI
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeInput(BaseModel):
    # This ensures Pydantic doesn't cap the string length
    code: str = Field(..., min_length=1,
                      description="The source code to analyze")


@app.post("/analyze")
async def analyze_code(item: CodeInput):
    # Define a helper function for the heavy work
    def run_crew():
        reviewer = code_reviewer()
        debugger = bug_finder()
        task1 = review_task(reviewer, item.code)
        task2 = bug_task(debugger, item.code)
        crew = Crew(
            agents=[reviewer, debugger],
            tasks=[task1, task2],
            verbose=True
        )

        return crew.kickoff()

    # Capture the returned value
    result = await run_in_threadpool(run_crew)

    if result is None:
        return {"result": "Error: Crew returned no output."}

    # Use .raw to get the string, with a fallback to str()
    final_output = getattr(result, 'raw', str(result))
    return {"result": final_output}
