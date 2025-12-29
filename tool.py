# tool.py
import sys
import os
LOCAL_WEATHER = {
    "tel aviv": {"temp_c": 24, "condition": "sunny", "humidity": 55},
    "jerusalem": {"temp_c": 18, "condition": "cloudy", "humidity": 60},
    "haifa": {"temp_c": 22, "condition": "windy", "humidity": 50},
}

def register_tools(mcp):
    @mcp.tool()
    def get_weather(city: str) -> dict:
        print("=== DEBUG get_weather ===", file=sys.stderr)
        print("tool.py path:", os.path.abspath(__file__), file=sys.stderr)
        print("RAW city repr:", repr(city), file=sys.stderr)
        key = " ".join(city.lower().split())
        print("NORMALIZED key repr:", repr(key), file=sys.stderr)
        print("AVAILABLE KEYS:", list(LOCAL_WEATHER.keys()), file=sys.stderr)

        if key not in LOCAL_WEATHER:
            return {"ok": False, "error": f"Unknown city: {key}"}

        weather = LOCAL_WEATHER[key]
        return {
            "ok": True,
            "city": key,
            "temp_c": weather["temp_c"],
            "condition": weather["condition"],
            "humidity": weather["humidity"],
        }

    @mcp.tool()
    def say_hello(city: str) -> dict:
        """
        Return mock local weather for a given city.
        """
        # key = city.strip().lower()
        key = " ".join(city.lower().split())

        return {
            "ok": True,
            "message": f"hello" + city
        }

