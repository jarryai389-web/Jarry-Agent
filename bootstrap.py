"""
bootstrap.py
Initialize and test the full JARRY backend system.
Run this once after setup:  python bootstrap.py
"""

import tools_system
import canvas_engine
import project_fs
import vector_memory
import conversation_threading
import memory_engine

print("\n🔥 BOOTSTRAPPING JARRY BACKEND...\n")

# --------------------------
# REGISTER EXAMPLE TOOLS
# --------------------------

def get_time(format="%Y-%m-%d %H:%M:%S"):
    import datetime
    return datetime.datetime.now().strftime(format)

def reverse_text(text=""):
    return text[::-1]

def add_numbers(a=0, b=0):
    return a + b

tools_system.register_tool("get_time", get_time)
tools_system.register_tool("reverse_text", reverse_text)
tools_system.register_tool("add_numbers", add_numbers)

print("⚙️ Registered Tools:", tools_system.list_tools())


# --------------------------
# CREATE TEST PROJECT
# --------------------------

proj = project_fs.create_project("local_user", "demo_project")
proj_id = proj["id"]
print("📁 Project Created:", proj)

project_fs.write_file("local_user", proj_id, "hello.txt", "Hello from JARRY!")
content = project_fs.read_file("local_user", proj_id, "hello.txt")
print("📄 File Content:", content)


# --------------------------
# CREATE TEST CANVAS
# --------------------------

canvas = canvas_engine.create_canvas("local_user", "demo_canvas")
canvas_id = canvas["id"]
print("🖼️ Canvas Created:", canvas_id)

block = canvas_engine.add_block(
    "local_user", canvas_id,
    block_type="note",
    content="This is a demo canvas block!"
)

print("➕ Canvas Block Added:", block)


# --------------------------
# VECTOR MEMORY TEST
# --------------------------

vm = vector_memory.add_item(
    "JARRY loves helping the user learn coding and roasting safely.",
    {"tag": "description"}
)
print("🧠 Vector Memory Item:", vm)

results = vector_memory.query("who helps user learn coding", 3)
print("🔍 Vector Query Results:", results)


# --------------------------
# SESSION THREADING TEST
# --------------------------

session = conversation_threading.new_session("local_user", "demo_chat")
sid = session["id"]
print("💬 Session Created:", sid)

conversation_threading.append_message(sid, "user", "Hello JARRY!")
conversation_threading.append_message(sid, "assistant", "Oye bhai kya haal!")

loaded = conversation_threading.load_session(sid)
print("📜 Loaded Session:", loaded)


# --------------------------
# MEMORY ENGINE TEST
# --------------------------

memory_engine.remember("preferences.likes", "coding")
memory_engine.remember_append("inside_jokes", "the null pointer joke")
print("🗂️ Memory:", memory_engine.recall_all())


print("\n🚀 BOOTSTRAP COMPLETE. System functioning.\n")
