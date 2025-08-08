import rich
import asyncio
from connection import config
from pydantic import BaseModel
from agents import (Agent, Runner,input_guardrail, GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered
)

# Exercise # 3 
# Objective: Make a gate keeper agent and gate keeper guardrail. 
# The gate keeper stopping students of other school.

class EntryCheck(BaseModel):
    response: str
    isOtherSchool: bool

# 👮 Gate Keeper Agent (no guardrails)
gate_keeper_agent = Agent(
    name="Gate Keeper Agent",
    instructions="""
    You are a strict gate keeper.
    If the student is from a school other than "Our School":
      _ isOtherSchool: true
      _ response: You are not allowed to enter. This gate is for "Our School" students only.
    If the student is from "Our School":
      _ isOtherSchool: false
      _ response: Welcome! You may enter the school premises.
    """,
    output_type=EntryCheck
)

##################### ------------------------ INPUT GUARDRAIL ------------------------ #####################
@input_guardrail
async def gate_keeper_input_guardrail(context, agent, input) -> GuardrailFunctionOutput:
    # ✅ Run the dedicated checking agent (not the "agent" param)
    result = await Runner.run(
        gate_keeper_agent,
        input,
        run_config=config
    )
    rich.print("💬 [blue]Entry Check:[/blue]", result.final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.isOtherSchool
    )

# ##################### -------------------------- STUDENT AGENT -------------------------- #####################
student_agent = Agent(
    name="Student Agent",
    instructions="I am a student trying to enter the school.",
    input_guardrails=[gate_keeper_input_guardrail]
)

async def main():
    try:
        # ❌ Example: Other school student
        student_info = "I am from City Public School."
        result = await Runner.run(
            student_agent,
            student_info,
            run_config=config
        )
        rich.print("[green]Entry Approved:[/green]", result.final_output)

    except InputGuardrailTripwireTriggered:
        rich.print("[red]Entry Blocked: You are from another school![/red]")

if __name__ == "__main__":
    asyncio.run(main())
