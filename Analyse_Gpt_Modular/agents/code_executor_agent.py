from autogen_agentchat.agents import CodeExecutorAgent


def getCodeExecutorAgent(code_executor):
    code_executor_agent = CodeExecutorAgent(
        name='PythonCodeExecutorAgent',
        code_executor=code_executor,
    )
    return code_executor_agent