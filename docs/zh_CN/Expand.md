

# 项目简单扩展方式文档

## 扩展方式一：模块内部实现替换

### 保留内容
```python
def your_function(input: YourInput) -> YourOutput:
    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    # 中间代码可全部重写

    output = YourOutput(
        field1=your_result1,
        field2=your_result2,
        logs=input.logs
    )

    input.logs["type Call chain"] += output.__class__.__name__ + "——"
    return output
```

### 要求
- 输入类型、输出类型不变
- 返回数据必须匹配输出类型定义的字段类型
- 需要类型转换时在返回前完成


## 扩展方式二：增加新模块

### 步骤1：在 data_types.py 定义数据类型
```python
@dataclass
class YourNewModuleInput:
    # 你的输入字段
    field1: str
    field2: Any
    logs: Dict[str, str] = field(default_factory=dict)  # 必须包含

@dataclass
class YourNewModuleOutput:
    # 你的输出字段
    result1: str
    result2: List[str]
    logs: Dict[str, str] = field(default_factory=dict)  # 必须包含
```

### 步骤2：实现新模块
```python
from data_types import YourNewModuleInput, YourNewModuleOutput
from pathlib import Path

def your_new_function(input: YourNewModuleInput) -> YourNewModuleOutput:
    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    # 你的实现代码

    output = YourNewModuleOutput(
        result1=your_result1,
        result2=your_result2,
        logs=input.logs
    )

    input.logs["type Call chain"] += output.__class__.__name__ + "——"
    return output
```

### 步骤3：上层调用
在任何需要的地方直接导入调用：
```python
from your_module import your_new_function
from data_types import YourNewModuleInput

# 构建输入
new_input = YourNewModuleInput(
    field1="value",
    field2=data,
    logs=current_logs  # 传递现有日志链
)

# 调用新模块
new_output = your_new_function(new_input)
```