"""Four versions of the ticket prompt. Each new version changes one thing."""

# Your Day 4 prompt, unchanged. It scored 70% on the 100 test tickets
DAY4 = """
You are a support ticket classifier.

Classify the ticket into exactly one of these categories:

- account: Login, registration, or profile-related issues.
- billing: Payment, invoice, or subscription-related issues.
- bug: Errors, crashes, or unexpected application behaviour.
- feature: Requests for new functionality or improvements.

Return only the category name. Do not explain your answer.

Ticket: {ticket}
"""

# TODO 1: write clearer instructions. Keep the role and the four categories, then add
# rules for the hard cases. Example: which label does a polite request to change a plan get?
INSTRUCTIONS = """
You are a support ticket classifier.

Classify the ticket into exactly one of these categories:

- account: sign-in, password, registration, profile, settings, members,
  roles, permissions and ownership.
- billing: payments, payment methods, prices, plans, credits, charges,
  invoices and refunds.
- bug: something gives an error, crashes, or shows a wrong or unexpected result.
- feature: asks us to build or add something new.

Decide in this order:
1. Is something broken or giving a wrong result? Then bug. A wrong charge on
   a bill is billing.
2. Is it about money, a price, a plan or an invoice? Then billing.
3. Is it about a person's sign-in, profile, access or role? Then account.
4. Otherwise, if it asks for something new, it is feature.

Assume the product can already do what a customer asks how to do. Questions
and requests to change something for them are not feature requests.
A clear request to add a new option is feature, even about money or accounts.
"""

# TODO 2: write 4 to 8 examples. Take the tickets from `uv run data.py`, and choose
# hard ones. Mix the order of the labels
EXAMPLES = """
<examples>
<example>
<ticket>Is the price per person or per team?</ticket>
<answer>billing</answer>
</example>
<example>
<ticket>It should warn me before I delete something.</ticket>
<answer>feature</answer>
</example>
<example>
<ticket>How can I add a new team member?</ticket>
<answer>account</answer>
</example>
<example>
<ticket>Sorting by name puts Z before A whichever way I click.</ticket>
<answer>bug</answer>
</example>
<example>
<ticket>My colleague left. Please move their projects to me.</ticket>
<answer>account</answer>
</example>
<example>
<ticket>Please update the billing address to our new office.</ticket>
<answer>billing</answer>
</example>
<example>
<ticket>Uploads over 10 MB fail without any message.</ticket>
<answer>bug</answer>
</example>
<example>
<ticket>Please make it possible to attach more than one file.</ticket>
<answer>feature</answer>
</example>
</examples>
"""

# TODO 3: ask the model to reason briefly first, and then give the label in <answer> tags.
# Example: what does the customer want, and does it exist in the product today?
STEPS = """
First, in one or two short sentences, say what the customer needs. Check in
this order: is something broken, is it about money, a price or a plan, is it
about someone's account or access, or is it asking us to build something new?

Then give the category name inside <answer> tags, for example <answer>bug</answer>.
"""

ANSWER_ONLY = """
Reply with only the category name inside <answer> tags, for example <answer>bug</answer>.
"""

TICKET = """
<ticket>
{ticket}
</ticket>
"""

PROMPTS = {
    "day4": DAY4,
    "zero-shot": INSTRUCTIONS + ANSWER_ONLY + TICKET,
    "few-shot": INSTRUCTIONS + EXAMPLES + ANSWER_ONLY + TICKET,
    "step-by-step": INSTRUCTIONS + STEPS + TICKET,
}
