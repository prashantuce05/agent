from crewai import Crew, Task

from agents.cashflow_agent import cashflow_agent
from agents.debt_agent import debt_agent
from agents.risk_agent import risk_agent
from agents.execution_agent import execution_agent

from tools.banking_tools import (
    get_account_summary,
    transfer_money,
    pay_bill
)

from services.cashflow_optimizer import parse_guardrails, generate_plan



def run_financial_workflow(user_prompt):

    customer_data = get_account_summary()

    # parse guardrails from the user's prompt and generate a deterministic plan
    guardrails = parse_guardrails(user_prompt)
    plan = generate_plan(customer_data, guardrails)

    cashflow_task = Task(
        description=f"""
        Analyze customer cash flow.

        Customer request:
        {user_prompt}

        Customer data:
        {customer_data}
        """,
        expected_output="Liquidity optimization strategy",
        agent=cashflow_agent
    )

    debt_task = Task(
        description="Optimize debt repayment plan",
        expected_output="Debt optimization strategy",
        agent=debt_agent
    )

    risk_task = Task(
        description="Validate risks and approvals",
        expected_output="Risk analysis",
        agent=risk_agent
    )

    execution_task = Task(
        description="Execute approved actions",
        expected_output="Transaction execution summary",
        agent=execution_agent
    )

    crew = Crew(
        agents=[
            cashflow_agent,
            debt_agent,
            risk_agent,
            execution_agent
        ],
        tasks=[
            cashflow_task,
            debt_task,
            risk_task,
            execution_task
        ],
        verbose=True
    )

    result = crew.kickoff()

    # Do not auto-execute actions unless the user's prompt explicitly allows it
    executed = []
    if guardrails.get('allow_execute'):
        for a in plan.get('actions', []):
            if a['action'] == 'transfer':
                r = transfer_money(a['amount'], a.get('target', 'savings'))
                executed.append({'action': a, 'result': r})
            elif a['action'] == 'pay_bill':
                r = pay_bill(a.get('name', 'unknown'), a.get('amount', 0))
                executed.append({'action': a, 'result': r})
    else:
        executed = [{'status': 'SKIPPED', 'reason': 'User did not allow automatic execution.'}]

    return {
        "ai_recommendation": plan,
        "crew_result": str(result),
        "executed_actions": executed
    }