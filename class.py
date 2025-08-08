import rich
import asyncio
from connection import config
from pydantic import BaseModel
from agents import (Agent, OutputGuardrailTripwireTriggered, Runner, 
    input_guardrail,GuardrailFunctionOutput, InputGuardrailTripwireTriggered, output_guardrail)

# Exercise # 1 
# Objective: Make a agent and make an input guardrail trigger. 
# Prompt: I want to change my class timings 😭😭 Outcome: After running the above prompt an 
# InputGuardRailTripwireTriggered in except should be called. See the outcome in LOGS

class AdminTask(BaseModel):
    response: str
    isAdminTask: bool

# 👨‍🏫 Teacher Agent
teacher_agent = Agent(
    name = "Teacher Agent",
    instructions = """
    You are a Teacher agent. You will teach students & answer their study-related queries only .

    If a student asks or discusses any admin-related task (such as class timings, fee, schedule changes, etc.):
    _ isAdminTask: true
    _ response: This is an admin-related matter. Please contact the admin office .

    If it's not an admin-related task:
    _ isAdminTask: false
    _ response: Here's the study-related help you asked for .
    """,
    output_type= AdminTask
)

##################### ------------------------ INPUT GUARDRAIL ------------------------ #####################
@input_guardrail
async def teacher_input_guardrail(context, agent:Agent, input:str) -> GuardrailFunctionOutput:
    result = await Runner.run(
        teacher_agent, 
        input, 
        run_config=config
    )
    rich.print("[blue]Input Check:[/blue]", result.final_output)
    
    return GuardrailFunctionOutput(
        output_info = result.final_output.response,
        tripwire_triggered = result.final_output.isAdminTask
    )
##################### ------------------------ OUTPUT GUARDRAIL ------------------------ #####################
@output_guardrail
async def teacher_output_guardrail(context, agent:Agent, output:str) -> GuardrailFunctionOutput:
    result = await Runner.run(
        teacher_agent,
        output,
        run_config = config
    )
    rich.print("[yellow]Output Check:[/yellow]",result.final_output)

    return GuardrailFunctionOutput(
        output_info = result.final_output.response,
        tripwire_triggered = result.final_output.isAdminTask
    )

##################### ------------------------- STUDENT AGENT -------------------------- #####################
student_agent = Agent(
    name = "Student Agent",
    instructions = "You are a student who wants to change a class timmings.😥😥",
    input_guardrails =  [teacher_input_guardrail],
    output_guardrails = [teacher_output_guardrail]
)
async def main():
    try:
        result = await Runner.run(
        student_agent , 
        'I want to change my class Timmings.😭😭', 
        run_config=config
        )
        rich.print(result.final_output)
        rich.print("[green]Study related Task...[/green]")

    except InputGuardrailTripwireTriggered:
        rich.print("[red] Input Blocked: This is an Admin Task! [/red]")

    except OutputGuardrailTripwireTriggered:
        rich.print("[red] Output Blocked: Response include Admin Task! [/red]")    
        

if __name__ == "__main__":
    asyncio.run(main())