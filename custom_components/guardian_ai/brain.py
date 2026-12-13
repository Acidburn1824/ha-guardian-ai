"""Optional manual AI analysis using an existing HA conversation agent."""
import json
from homeassistant.components import conversation
from .diagnostics import anonymize

async def analyze(hass, agent_id, incidents, language):
    # No entity IDs, states, credentials or arbitrary attributes sent to the agent.
    # Conversation agents may have their own permissions; use an agent without control access.
    payload = json.dumps(anonymize(incidents))
    prompt = ("You are reviewing anonymized Home Assistant monitoring findings. "
              "Provide brief diagnostic suggestions only. Do not call tools, control devices, "
              "or claim a confirmed root cause. Reply in " + language + ". Findings: " + payload)
    result = await conversation.async_converse(hass, text=prompt, conversation_id=None,
        context=None, language=language, agent_id=agent_id)
    speech = result.response.as_dict().get("speech", {}).get("plain", {}).get("speech", "")
    if not speech:
        raise ValueError("No textual response from conversation agent")
    return speech[:4000]
