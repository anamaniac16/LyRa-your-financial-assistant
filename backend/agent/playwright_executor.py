from browser_actions.open_site import open_site
from browser_actions.login import login
from browser_actions.fetch_bill import fetch_bill
from browser_actions.pay_bill import pay_bill
from browser_actions.verify import verify_payment

def execute_step(step, agent_context):
    page = agent_context["page"]

    if step == "open_website":
        open_site(page, agent_context["provider"])

    elif step == "login":
        login(page)

    elif step == "fetch_bill_details":
        return fetch_bill(page)

    elif step == "execute_payment":
        pay_bill(page)

    elif step == "verify_payment":
        return verify_payment(page)
