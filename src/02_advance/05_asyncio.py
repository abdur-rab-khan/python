"""
ASYNCIO — plain-words notes

asyncio runs many async jobs on ONE thread using an event loop (like Node.js).

Quick contents: coroutine, event loop, await, task, gather,
               TaskGroup, timeout, to_thread, locks
"""

# ══════════════ 1. THE FOUR CORE PIECES ══════════════

# 1. coroutine  — an "async def" function. Does nothing until awaited.
# 2. event loop — runs tasks one by one on a single thread.
# 3. await      — runs a coroutine inside the current task.
# 4. task       — a coroutine scheduled by the loop (create_task).

# 👉 Node.js has many queues. Python has ONE ready queue + a timer list.
# 👉 create_task() only QUEUES the task. It starts at your next real await.

# ══════════════ 2. KEY METHODS ══════════════

# run(main())          start the loop (once, at the top)
# create_task(coro)    queue a coroutine as a task
# gather(...)          run many, results in order
# TaskGroup()          run many, cancel the rest if one fails
# wait(tasks)          wait for tasks, can stop at FIRST_COMPLETED
# as_completed(coros)  yield each result as soon as it's ready
# sleep(sec)           wait without blocking the loop
# timeout(sec)         raise TimeoutError if too slow
# wait_for(coro, sec)  older timeout
# task.cancel()        ask a task to stop at its next await
# shield(task)         protect a task from outside cancel
# to_thread(func)      run blocking code in a thread
# Lock/Semaphore/Event/Queue  share data between tasks

# ══════════════ 3. EXAMPLE ══════════════

import asyncio
import time


async def greet_me():
    print("Calling greet_me")
    return await asyncio.sleep(5, result="Hello Python")


async def task_1():
    print("Calling task_1")
    return await asyncio.sleep(2, result="Task 1 done")


async def task_2():
    print("Calling task_2")
    raise RuntimeError("task_2 failed")


async def task_3():
    print("Calling task_3")
    return await asyncio.sleep(2, result="Task 3 done")


def block_task(job_name: str, delay):
    now = time.strftime("%H:%M:%S")
    print(f"[{now}] {job_name} starting")
    time.sleep(delay)  # ❌ blocks the thread!
    return f"{job_name} done"


async def main():
    # 👉 Like Node: start it without await, it runs later.
    pending = asyncio.create_task(greet_me())

    print("Doing other work")

    # 👉 Like Promise.all. return_exceptions=True collects errors as values.
    results = await asyncio.gather(
        task_1(), task_2(), task_3(), return_exceptions=True
    )
    print("Results:", results)

    # 👉 TaskGroup cancels the others as soon as one fails.
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(task_1())
            tg.create_task(task_2())
            tg.create_task(task_3())
    except ExceptionGroup as e:
        print("Error:", e)

    # 👉 timeout raises TimeoutError after N seconds.
    try:
        async with asyncio.timeout(2):
            await greet_me()
    except TimeoutError as e:
        print("Timeout:", e)

    print(await pending)

    # 👉 to_thread keeps the loop free while blocking code runs.
    results = await asyncio.gather(
        asyncio.to_thread(block_task, "job1", 2),
        asyncio.to_thread(block_task, "job2", 2),
    )
    print("Results:", results)


if __name__ == "__main__":
    asyncio.run(main())  # start the event loop (Node does this for you)
