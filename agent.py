# agent.py
from dotenv import load_dotenv
import os
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import google  # Google Realtime TTS + STT

load_dotenv()

# Load your LiveKit credentials
LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# --- Define your Assistant ---
class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""
You are Jarvis, a helpful AI assistant. 
Listen carefully and respond in natural human-like voice.
""",
            llm=google.beta.realtime.RealtimeModel(
                voice="Aoede",          # You can change voice
                temperature=0.8,        # Creativity
                api_key=GOOGLE_API_KEY  # Google API key
            ),
            tools=[],  # Add tools if you want (search, weather, etc.)
        )

# --- Agent entrypoint ---
async def entrypoint(ctx: agents.JobContext):
    session = AgentSession()
    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            video_enabled=False,   # Only audio needed
            # Google Realtime automatically handles speech recognition & TTS
        ),
    )
    await ctx.connect()

# --- Run agent ---
if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
