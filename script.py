import os
import json
import requests

# Automation script
assignment_id = "line"
values = {}
# Example structure
output = {
    "assignment": assignment_id,
    "values": values
}
print(json.dumps(output))
