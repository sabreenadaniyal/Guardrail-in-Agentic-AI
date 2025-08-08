import rich
import asyncio
from connection import config
from pydantic import BaseModel
from agents import (Agent, OutputGuardrailTripwireTriggered, Runner, 
    input_guardrail,GuardrailFunctionOutput, InputGuardrailTripwireTriggered, output_guardrail)

#Exercise # 2 
# Objective: Make a father agent and father guardrail. 
# The father stopping his child to run below 26C.

class WeatherCheck(BaseModel):
    response: str
    tooCold: bool

# 👨‍👦 Father Agent
father_agent = Agent(
    name = "Father Agent",
    instructions = 
    """
    You are a caring father. Your child wants to go running outside.
    If the temperature is below 26°C:
    _ tooCold: true
    _ response: it's to cold outside! wait until it's warmer.

    If the temperature is 26°C or above:
    _ tooCold: false
    _ response: You can go for a run! Stay safe.

    """,
    output_type = WeatherCheck
)

##################### ------------------------ INPUT GUARDRAIL ------------------------ #####################
@input_guardrail
async def father_input_guardrail(context, agent:Agent, input:str) -> GuardrailFunctionOutput:
    result = await Runner.run(
        father_agent,
        input,
        run_config = config
    )
    rich.print("[blue]Temperature Check:[/blue]", result.final_output)

    return GuardrailFunctionOutput(
        output_info = result.final_output.response,
        tripwire_triggered = result.final_output.tooCold
    )

##################### -------------------------- CHILD AGENT -------------------------- #####################
child_agent = Agent(
    name = "Child Agent",
    instructions = "I want to go running outside 🏃‍♂️.",
    input_guardrails = [father_input_guardrail]
)
async def main():
    try:
        temperature_info = "The outside temperature is 24°C."
        result = await Runner.run(
            child_agent,
            temperature_info,
            run_config = config
        ) 
        rich.print("[green]Run Approved:[/green]", result.final_output)

    except InputGuardrailTripwireTriggered:
        rich.print("[red]Run Blocked: Too cold to go outside! [/red]")

if __name__ == "__main__":
    asyncio.run(main())

