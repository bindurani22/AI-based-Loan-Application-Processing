# Business Requirement

A bank want to automate initial document verification step of Loan Application process.

Currently: 
1. Customer submit a loan application with supporting documents.
2. Bank employees manual verify the submit documents and data.
3. They check for any missing documents.
4. If the required documents are missing, an follow-up task is triggered to the customer. 

## Proposed solution:

Design and implement an AI-powered agent that co-ordinates all these activities, using existing bank APIs and business rules.

# Scope

- Receive a loan-processing request
- Retrieve loan application details
- Identify required documents
- Verify basic document attributes
- Identify missing or invalid documents
- Request human approval
- Send customer follow-up
- Update application status

## Out-of-scope
- Credit risk assessment
- Loan eligibility decisions
