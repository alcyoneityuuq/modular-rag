

# Documentation on Simple Ways to Extend the Project

## Extension Method 1: Replacing the Implementation Within the Module

### Retained content
```python
def your_function (input: YourInput) -> YourOutput:
input.logs["type Call chain"] += input. __class__. __name__ + "——"
input.logs["File Call Chain"] += Path(__file__).name + "——"

# The intermediate code can be completely rewritten

output = YourOutput(
field1 = your_result1,
field2=your_result2,
logs=input.logs
)

input.logs["type Call chain"] += output. __class__. __name__ + "——"
return output
```

### Requirements-
Input type and output type remain unchanged
- The returned data must match the field types defined by the output type.
- Type conversion, if required, must be completed before returning.


## Extension Method 2: Add a New Module

### Step 1: Define data types in data_types.py
```python
@dataclass
class YourNewModuleInput:
# Your input fields
field1: str
field2: Any
logs: Dict[str, str] = field(default_factory=dict) # Must be included

@dataclass
class YourNewModuleOutput:
# Your output fields
result1: str
result2: List[str]
logs: Dict[str, str] = field(default_factory=dict) # Must be included
```

### Step 2: Implement the new module
```python
from data_types import YourNewModuleInput, YourNewModuleOutput
from pathlib import Path

def your_new_function (input: YourNewModuleInput) -> YourNewModuleOutput:
input.logs["type Call chain"] += input. __class__. __name__ + "——"
input.logs["File Call Chain"] += Path(__file__).name + "——"

# Your implementation code

output = YourNewModuleOutput(
result1 = your_result1,
result2 = your_result2,
logs = input.logs
)

input.logs["type Call chain"] += output. __class__. __name__ + "——"
return output
```

### Step 3: Upper-level call
Directly import and call wherever needed:
 ```python
from your_module import your_new_function
from data_types import YourNewModuleInput

# Construct the input
new_input = YourNewModuleInput(
field1 ="value",
field2 =data,
logs =current_logs # Pass the existing log chain
)

# Call the new module
new_output = your_new_function(new_input)
```
Translated with https://laratranslate.com