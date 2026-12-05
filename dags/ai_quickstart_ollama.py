from airflow.sdk import dag, task

RELEASE_NOTES = """
Changes since the last release:
- Tasks can now carry a retry policy that decides whether a failure is worth retrying.
- Heartbeat writes are batched, which cut metadata database load by about a third in testing.
- Fixed a crash when two tasks in one Dag file shared a task id.
- Dropped support for Python 3.9.
"""


@dag(schedule=None, tags=["example"])
def quickstart_llm():
    @task.llm(llm_conn_id="pydanticai_default", model_id="ollama:gemma4:latest",system_prompt="You write release announcements. Be concise.")
    def summarize(notes: str):
        return f"Summarize these release notes in two sentences for a team status update:\n{notes}"

    @task
    def publish(summary: str) -> dict[str, str | int]:
        print(f"Release summary: {summary}")
        return {"summary": summary, "characters": len(summary)}

    publish(summarize(RELEASE_NOTES))


quickstart_llm()