import json
import re

def parse_llm_response(result):
    try:
        content = result.get("response") or result
        # Bersihkan jika AI menambahkan tanda ```json ... ```
        content = re.sub(r"```json\n|\n```|```", "", content).strip()
        
        parsed = json.loads(content)
        return parsed # Langsung kembalikan JSON utuh (short_version & long_version)
    except Exception as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")