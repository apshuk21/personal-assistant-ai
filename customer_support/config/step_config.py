# Step configuration: maps step name to (prompt, tools, required_state)
from customer_support.prompts.agent_prompts import agent_prompts
from customer_support.tools.escalate_to_human import escalate_to_human
from customer_support.tools.provide_solution import provide_solution
from customer_support.tools.record_issue_type import record_issue_type
from customer_support.tools.record_warranty_status import record_warranty_status


STEP_CONFIG = {
    "warranty_collector": {
        "prompt": agent_prompts["warranty_collector"],
        "tools": [record_warranty_status],
        "requires": [],
    },
    "issue_classifier": {
        "prompt": agent_prompts["issue_classifier"],
        "tools": [record_issue_type],
        "requires": ["warranty_status"],
    },
    "resolution_specialist": {
        "prompt": agent_prompts["resolution_specialist"],
        "tools": [provide_solution, escalate_to_human],
        "requires": ["warranty_status", "issue_type"],
    },
}
