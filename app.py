import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="SmartFlow", page_icon="🗓️", layout="centered")

st.title("🗓️ SmartFlow")
st.subheader("Turn your tasks into a clear daily plan")
st.write("Add tasks, set their priority, and let SmartFlow arrange your schedule.")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

with st.form("task_form"):
    title = st.text_input("Task name", placeholder="Example: Study algorithms")
    duration = st.number_input("Duration (minutes)", min_value=1, value=60)
    priority = st.selectbox(
        "Priority",
        options=[3, 2, 1],
        format_func=lambda value: {3: "High", 2: "Medium", 1: "Low"}[value]
    )
    deadline = st.date_input("Deadline", value=None)
    add_task = st.form_submit_button("Add task")

if add_task:
    if title.strip():
        st.session_state.tasks.append({
            "title": title.strip(),
            "duration": int(duration),
            "priority": priority,
            "deadline": str(deadline) if deadline else "No deadline"
        })
        st.success(f"Added: {title}")
    else:
        st.warning("Please enter a task name.")

if st.session_state.tasks:
    st.subheader("Your tasks")

    for index, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])
        col1.write(
            f"**{task['title']}** — {task['duration']} min · "
            f"Priority {task['priority']} · Deadline: {task['deadline']}"
        )
        if col2.button("Remove", key=f"remove_{index}"):
            st.session_state.tasks.pop(index)
            st.rerun()

    start_time = st.time_input("Start my day at", value=datetime.strptime("09:00", "%H:%M").time())

    if st.button("Create my plan", type="primary"):
        tasks_sorted = sorted(
            st.session_state.tasks,
            key=lambda task: (-task["priority"], task["deadline"])
        )

        current_time = datetime.combine(datetime.today(), start_time)

        st.subheader("Your schedule")

        for task in tasks_sorted:
            end_time = current_time + timedelta(minutes=task["duration"])

            st.write(
                f"**{current_time.strftime('%I:%M %p')} – "
                f"{end_time.strftime('%I:%M %p')}**  \n"
                f"{task['title']} · {task['duration']} min · "
                f"Priority {task['priority']}"
            )

            current_time = end_time + timedelta(minutes=10)

else:
    st.info("Add your first task to get started.")